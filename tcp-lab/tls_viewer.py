"""TLS client + local HTML page that shows live tag events from the reader."""

from __future__ import annotations

import argparse
import json
import queue
import socket
import ssl
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

CERTS = Path(__file__).resolve().parent / "certs"

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>FXR TCP TLS Viewer</title>
  <style>
    :root {
      --bg: #0f1419;
      --panel: #1a222c;
      --line: #2c3845;
      --text: #e8eef4;
      --muted: #8b9aab;
      --ok: #3ecf8e;
      --warn: #e6b84d;
      --accent: #4aa3ff;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", system-ui, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
    }
    header {
      padding: 1.25rem 1.5rem;
      border-bottom: 1px solid var(--line);
      background: linear-gradient(180deg, #18202a, var(--bg));
    }
    h1 {
      margin: 0;
      font-size: 1.25rem;
      font-weight: 600;
      letter-spacing: 0.02em;
    }
    .meta {
      margin-top: 0.4rem;
      color: var(--muted);
      font-size: 0.9rem;
    }
    .status {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      margin-top: 0.75rem;
      padding: 0.35rem 0.7rem;
      border: 1px solid var(--line);
      border-radius: 999px;
      font-size: 0.85rem;
      color: var(--muted);
    }
    .dot {
      width: 0.55rem;
      height: 0.55rem;
      border-radius: 50%;
      background: var(--warn);
    }
    .status.live .dot { background: var(--ok); }
    .status.err .dot { background: #e35d6a; }
    main {
      padding: 1rem 1.5rem 2rem;
      max-width: 960px;
    }
    .toolbar {
      display: flex;
      gap: 0.75rem;
      align-items: center;
      margin-bottom: 1rem;
      flex-wrap: wrap;
    }
    button {
      background: var(--panel);
      color: var(--text);
      border: 1px solid var(--line);
      border-radius: 0.4rem;
      padding: 0.45rem 0.85rem;
      cursor: pointer;
    }
    button:hover { border-color: var(--accent); }
    #count { color: var(--muted); font-size: 0.9rem; }
    #log {
      display: flex;
      flex-direction: column;
      gap: 0.65rem;
    }
    .card {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 0.5rem;
      padding: 0.85rem 1rem;
      animation: fadein 0.25s ease;
    }
    .card .t {
      color: var(--muted);
      font-size: 0.75rem;
      margin-bottom: 0.45rem;
    }
    pre {
      margin: 0;
      white-space: pre-wrap;
      word-break: break-word;
      font-family: Consolas, "Cascadia Mono", monospace;
      font-size: 0.85rem;
      line-height: 1.4;
    }
    .empty {
      color: var(--muted);
      padding: 2rem 0;
    }
    @keyframes fadein {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: none; }
    }
  </style>
</head>
<body>
  <header>
    <h1>FXR TCP TLS Viewer</h1>
    <div class="meta">Reader <span id="target">—</span></div>
    <div id="status" class="status"><span class="dot"></span><span id="statusText">Connecting…</span></div>
  </header>
  <main>
    <div class="toolbar">
      <button type="button" id="clearBtn">Clear</button>
      <span id="count">0 events</span>
    </div>
    <div id="log"><p class="empty">Waiting for tag events…</p></div>
  </main>
  <script>
    const log = document.getElementById("log");
    const countEl = document.getElementById("count");
    const status = document.getElementById("status");
    const statusText = document.getElementById("statusText");
    let n = 0;

    document.getElementById("clearBtn").onclick = () => {
      log.innerHTML = '<p class="empty">Waiting for tag events…</p>';
      n = 0;
      countEl.textContent = "0 events";
    };

    function setStatus(kind, text) {
      status.className = "status " + kind;
      statusText.textContent = text;
    }

    function addEvent(text) {
      const empty = log.querySelector(".empty");
      if (empty) empty.remove();
      const card = document.createElement("div");
      card.className = "card";
      const t = document.createElement("div");
      t.className = "t";
      t.textContent = new Date().toLocaleTimeString();
      const pre = document.createElement("pre");
      try {
        pre.textContent = JSON.stringify(JSON.parse(text), null, 2);
      } catch {
        pre.textContent = text;
      }
      card.appendChild(t);
      card.appendChild(pre);
      log.prepend(card);
      n += 1;
      countEl.textContent = n + (n === 1 ? " event" : " events");
    }

    const es = new EventSource("/events");
    es.addEventListener("meta", (e) => {
      const m = JSON.parse(e.data);
      document.getElementById("target").textContent = m.host + ":" + m.port;
    });
    es.addEventListener("status", (e) => {
      const s = JSON.parse(e.data);
      setStatus(s.kind || "", s.text || "");
    });
    es.addEventListener("tag", (e) => addEvent(e.data));
    es.onerror = () => setStatus("err", "HTML stream disconnected — is tls_viewer.py still running?");
  </script>
</body>
</html>
"""


def build_ssl_context(args: argparse.Namespace) -> ssl.SSLContext:
    ctx = ssl.create_default_context(cafile=str(args.ca))
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_REQUIRED
    if not args.no_client_cert:
        ctx.load_cert_chain(certfile=str(args.cert), keyfile=str(args.key))
    return ctx


def tls_reader_loop(
    host: str,
    port: int,
    ctx: ssl.SSLContext,
    out: queue.Queue[tuple[str, str]],
) -> None:
    out.put(("status", json.dumps({"kind": "", "text": f"Connecting to {host}:{port}…"})))
    try:
        with socket.create_connection((host, port), timeout=15) as raw:
            with ctx.wrap_socket(raw, server_hostname=host) as sock:
                out.put(("status", json.dumps({"kind": "live", "text": f"TLS connected — {host}:{port}"})))
                buf = b""
                while True:
                    chunk = sock.recv(65536)
                    if not chunk:
                        out.put(("status", json.dumps({"kind": "err", "text": "Connection closed by reader"})))
                        break
                    buf += chunk
                    # Emit complete lines; also flush leftover as one event
                    while b"\n" in buf:
                        line, buf = buf.split(b"\n", 1)
                        text = line.decode("utf-8", errors="replace").strip()
                        if text:
                            out.put(("tag", text))
                    if buf and not buf.endswith(b"{") and len(buf) > 2:
                        # Some firmware sends JSON without trailing newline
                        try:
                            json.loads(buf.decode("utf-8", errors="replace"))
                            out.put(("tag", buf.decode("utf-8", errors="replace").strip()))
                            buf = b""
                        except json.JSONDecodeError:
                            pass
    except Exception as exc:  # noqa: BLE001 — surface any connect/TLS error in UI
        out.put(("status", json.dumps({"kind": "err", "text": f"TLS error: {exc}"})))


def make_handler(event_q: queue.Queue[tuple[str, str]], host: str, port: int):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args) -> None:  # quieter console
            if self.path.startswith("/events"):
                return
            super().log_message(fmt, *args)

        def do_GET(self) -> None:  # noqa: N802
            path = urlparse(self.path).path
            if path in ("/", "/index.html"):
                body = HTML_PAGE.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            if path == "/events":
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "keep-alive")
                self.end_headers()
                meta = json.dumps({"host": host, "port": port})
                self.wfile.write(f"event: meta\ndata: {meta}\n\n".encode("utf-8"))
                self.wfile.flush()
                try:
                    while True:
                        try:
                            kind, data = event_q.get(timeout=0.5)
                            # SSE data must be single-line; escape newlines
                            safe = data.replace("\r", "").replace("\n", "\\n")
                            self.wfile.write(f"event: {kind}\ndata: {safe}\n\n".encode("utf-8"))
                            self.wfile.flush()
                        except queue.Empty:
                            self.wfile.write(b": ping\n\n")
                            self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                    return

            self.send_error(404)

    return Handler


def main() -> None:
    parser = argparse.ArgumentParser(description="TLS TCP viewer with live HTML page")
    parser.add_argument("--host", required=True, help="Reader IP (must match server cert SAN)")
    parser.add_argument("--port", type=int, default=8081)
    parser.add_argument("--http-port", type=int, default=8090, help="Local HTML page port")
    parser.add_argument("--ca", type=Path, default=CERTS / "ca.pem")
    parser.add_argument("--cert", type=Path, default=CERTS / "client.crt")
    parser.add_argument("--key", type=Path, default=CERTS / "client.key")
    parser.add_argument(
        "--no-client-cert",
        action="store_true",
        help="Do not present client cert (use when reader verifyPeer is false)",
    )
    parser.add_argument("--no-browser", action="store_true", help="Do not open the browser")
    args = parser.parse_args()

    event_q: queue.Queue[tuple[str, str]] = queue.Queue()
    ctx = build_ssl_context(args)

    worker = threading.Thread(
        target=tls_reader_loop,
        args=(args.host, args.port, ctx, event_q),
        daemon=True,
    )
    worker.start()

    httpd = ThreadingHTTPServer(("127.0.0.1", args.http_port), make_handler(event_q, args.host, args.port))
    url = f"http://127.0.0.1:{args.http_port}/"
    print(f"HTML viewer: {url}")
    print(f"TLS target:  {args.host}:{args.port}")
    print("Press Ctrl+C to stop.")

    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
