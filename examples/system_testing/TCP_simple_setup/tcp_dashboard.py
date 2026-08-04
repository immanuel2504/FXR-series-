#!/usr/bin/env python3
"""
Live web viewer for FXR tag events (data.event type = tcpip-server).

Same TCP client as tcp_client_test.py, but instead of printing to the terminal
it serves a web page showing each event as formatted JSON.

  READER --TCP--> this script --HTTP/SSE--> your browser

Flow (see SIMPLE_TCP_SETUP.md):
  1. PUT config/01_data_tcpip_server.json  ->  /cloud/cloudConfig
  2. Run this script
  3. PUT /cloud/start
  4. Present a tag -- JSON events appear in the browser

Examples:
  py -3 tcp_dashboard.py --host 192.168.1.40 --port 8081
  py -3 tcp_dashboard.py --demo          (fake events, no reader needed)

Standard library only. Nothing to pip install.
"""

from __future__ import annotations

import argparse
import json
import queue
import random
import socket
import sys
import threading
import time
import webbrowser
from collections import deque
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Events kept for a browser that connects or refreshes after the fact.
HISTORY = 500


class EventLog:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._subscribers: list[queue.Queue] = []
        self.events: deque[dict] = deque(maxlen=HISTORY)
        self.total = 0
        self.connected = False
        self.message = "Starting..."

    def subscribe(self) -> queue.Queue:
        q: queue.Queue = queue.Queue(maxsize=2000)
        with self._lock:
            self._subscribers.append(q)
        return q

    def unsubscribe(self, q: queue.Queue) -> None:
        with self._lock:
            if q in self._subscribers:
                self._subscribers.remove(q)

    def _publish(self, message: dict) -> None:
        with self._lock:
            subscribers = list(self._subscribers)
        for q in subscribers:
            try:
                q.put_nowait(message)
            except queue.Full:
                pass

    def add(self, text: str) -> None:
        with self._lock:
            self.total += 1
            event = {
                "seq": self.total,
                "at": time.time(),
                "text": text,
                "valid": _is_json(text),
            }
            self.events.append(event)
            payload = {"kind": "event", "event": event, "total": self.total}
        self._publish(payload)

    def set_status(self, connected: bool, message: str) -> None:
        with self._lock:
            self.connected = connected
            self.message = message
        print(f"[{'ok ' if connected else '...'}] {message}")
        self._publish({"kind": "status", "connected": connected, "message": message})

    def clear(self) -> None:
        with self._lock:
            self.events.clear()
            self.total = 0
        self._publish({"kind": "clear"})

    def snapshot(self) -> dict:
        with self._lock:
            return {
                "events": list(self.events),
                "total": self.total,
                "connected": self.connected,
                "message": self.message,
            }


def _is_json(text: str) -> bool:
    try:
        json.loads(text)
    except json.JSONDecodeError:
        return False
    return True


def handle_line(log: EventLog, raw: bytes) -> None:
    text = raw.decode("utf-8", errors="replace").strip()
    if text:
        log.add(text)


def reader_worker(
    log: EventLog,
    host: str,
    port: int,
    timeout: float,
    retry_delay: float,
    stop: threading.Event,
) -> None:
    while not stop.is_set():
        sock = None
        try:
            log.set_status(False, f"Connecting to {host}:{port} ...")
            sock = socket.create_connection((host, port), timeout=timeout)
            sock.settimeout(1.0)
            log.set_status(True, f"Connected to {host}:{port}")
            buffer = b""
            while not stop.is_set():
                try:
                    chunk = sock.recv(4096)
                except socket.timeout:
                    continue
                if not chunk:
                    log.set_status(False, "Reader closed the connection")
                    break
                buffer += chunk
                while b"\n" in buffer:
                    line, buffer = buffer.split(b"\n", 1)
                    handle_line(log, line)
        except ConnectionRefusedError:
            log.set_status(
                False,
                f"Connection refused at {host}:{port} - is cloudConfig applied on that port?",
            )
        except socket.timeout:
            log.set_status(False, f"Timed out connecting to {host}:{port} - check IP and firewall")
        except OSError as exc:
            log.set_status(False, f"Network error: {exc}")
        finally:
            if sock is not None:
                try:
                    sock.close()
                except OSError:
                    pass
        if stop.wait(retry_delay):
            return


def demo_worker(log: EventLog, stop: threading.Event) -> None:
    pool = [f"E28011700000020{i:02X}9A1B4C{i:02X}" for i in range(12)]
    log.set_status(True, "Demo mode - generating fake tag events")
    while not stop.is_set():
        event = {
            "data": {
                "format": "epc",
                "idHex": random.choice(pool),
                "peakRssi": random.randint(-72, -38),
                "antenna": random.randint(1, 4),
                "channel": round(random.uniform(902.75, 927.25), 2),
            },
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
            "type": "SIMPLE",
        }
        log.add(json.dumps(event))
        if stop.wait(random.uniform(0.2, 1.1)):
            return


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FXR tag events</title>
<style>
  :root {
    --bg: #0f1115; --panel: #171a21; --line: #262b36;
    --text: #e6e9ef; --muted: #8b93a5; --accent: #4ade80; --warn: #f87171;
    --key: #7dd3fc; --str: #a5e6a5; --num: #fbbf24; --bool: #c4b5fd;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--bg); color: var(--text);
    font: 15px/1.5 "Segoe UI", system-ui, sans-serif;
  }
  header {
    display: flex; align-items: center; justify-content: space-between;
    gap: 16px; padding: 18px 28px; border-bottom: 1px solid var(--line);
  }
  h1 { margin: 0; font-size: 18px; font-weight: 600; letter-spacing: .2px; }
  .pill {
    display: inline-flex; align-items: center; gap: 8px;
    padding: 6px 14px; border-radius: 999px; font-size: 13px;
    background: var(--panel); border: 1px solid var(--line); color: var(--muted);
  }
  .pill::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--warn); }
  .pill.online { color: var(--accent); }
  .pill.online::before { background: var(--accent); box-shadow: 0 0 8px var(--accent); }
  .bar { display: flex; align-items: center; gap: 22px; padding: 16px 28px; flex-wrap: wrap; }
  .stat span { display: block; font-size: 26px; font-weight: 600; line-height: 1.1; }
  .stat label { font-size: 12px; text-transform: uppercase; letter-spacing: .8px; color: var(--muted); }
  .actions { margin-left: auto; display: flex; gap: 10px; }
  button {
    padding: 8px 16px; border-radius: 8px; cursor: pointer;
    background: var(--panel); color: var(--text); border: 1px solid var(--line); font-size: 14px;
  }
  button:hover { border-color: var(--muted); }
  button.on { border-color: var(--accent); color: var(--accent); }
  #msg { padding: 0 28px 12px; color: var(--muted); font-size: 13px; }
  #feed { padding: 0 28px 40px; }
  .ev { border: 1px solid var(--line); border-radius: 10px; margin-bottom: 12px; overflow: hidden; }
  .ev-head {
    display: flex; gap: 14px; padding: 7px 14px; background: var(--panel);
    font-size: 12px; color: var(--muted); font-variant-numeric: tabular-nums;
  }
  .ev-head .bad { color: var(--warn); }
  pre {
    margin: 0; padding: 14px; overflow-x: auto;
    font: 13px/1.55 Consolas, "Courier New", monospace; white-space: pre-wrap; word-break: break-word;
  }
  .key { color: var(--key); } .str { color: var(--str); }
  .num { color: var(--num); } .bool { color: var(--bool); } .nul { color: var(--muted); }
  #empty { color: var(--muted); padding: 40px 28px; }
</style>
</head>
<body>
<header>
  <h1>FXR tag events</h1>
  <div id="status" class="pill">Connecting...</div>
</header>
<div class="bar">
  <div class="stat"><span id="total">0</span><label>Events received</label></div>
  <div class="actions">
    <button id="pause">Pause</button>
    <button id="clear">Clear</button>
  </div>
</div>
<div id="msg"></div>
<div id="feed"></div>
<p id="empty">Waiting for tag events...</p>
<script>
const MAX_SHOWN = 200;
const feed = document.getElementById('feed');
const el = {
  total: document.getElementById('total'),
  status: document.getElementById('status'),
  msg: document.getElementById('msg'),
  empty: document.getElementById('empty'),
  pause: document.getElementById('pause'),
};
let paused = false;

const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

function highlight(text) {
  return esc(text).replace(
    /("(?:\\\\u[\\da-fA-F]{4}|\\\\[^u]|[^\\\\"])*"\\s*:?|\\b(?:true|false)\\b|\\bnull\\b|-?\\d+(?:\\.\\d+)?(?:[eE][+-]?\\d+)?)/g,
    m => {
      let cls = 'num';
      if (m[0] === '"') cls = m.trim().endsWith(':') ? 'key' : 'str';
      else if (m === 'null') cls = 'nul';
      else if (m === 'true' || m === 'false') cls = 'bool';
      return `<span class="${cls}">${m}</span>`;
    }
  );
}

function format(ev) {
  if (!ev.valid) return esc(ev.text);
  try { return highlight(JSON.stringify(JSON.parse(ev.text), null, 2)); }
  catch { return esc(ev.text); }
}

function node(ev) {
  const div = document.createElement('div');
  div.className = 'ev';
  const time = new Date(ev.at * 1000).toLocaleTimeString();
  const flag = ev.valid ? '' : '<span class="bad">not JSON</span>';
  div.innerHTML = `<div class="ev-head"><span>#${ev.seq}</span><span>${time}</span>${flag}</div>` +
                  `<pre>${format(ev)}</pre>`;
  return div;
}

function push(ev) {
  if (paused) return;
  el.empty.style.display = 'none';
  feed.prepend(node(ev));
  while (feed.childElementCount > MAX_SHOWN) feed.lastElementChild.remove();
}

function setStatus(connected, message) {
  el.status.textContent = connected ? 'Connected' : 'Not connected';
  el.status.classList.toggle('online', connected);
  el.msg.textContent = message || '';
}

fetch('/api/events').then(r => r.json()).then(s => {
  el.total.textContent = s.total;
  setStatus(s.connected, s.message);
  s.events.slice(-MAX_SHOWN).forEach(push);
});

const stream = new EventSource('/events');
stream.onmessage = e => {
  const m = JSON.parse(e.data);
  if (m.kind === 'event') {
    el.total.textContent = m.total;
    push(m.event);
  } else if (m.kind === 'status') {
    setStatus(m.connected, m.message);
  } else if (m.kind === 'clear') {
    feed.innerHTML = '';
    el.total.textContent = '0';
    el.empty.style.display = 'block';
  }
};

el.pause.onclick = () => {
  paused = !paused;
  el.pause.textContent = paused ? 'Resume' : 'Pause';
  el.pause.classList.toggle('on', paused);
};
document.getElementById('clear').onclick = () => fetch('/api/clear', { method: 'POST' });
</script>
</body>
</html>
"""


def make_handler(log: EventLog):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args) -> None:
            pass

        def _send(self, status: int, body: bytes, content_type: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            if self.path in ("/", "/index.html"):
                self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
            elif self.path == "/api/events":
                self._send(200, json.dumps(log.snapshot()).encode("utf-8"), "application/json")
            elif self.path == "/events":
                self._stream()
            else:
                self._send(404, b"not found", "text/plain")

        def do_POST(self) -> None:
            if self.path == "/api/clear":
                log.clear()
                self._send(200, b'{"ok":true}', "application/json")
            else:
                self._send(404, b"not found", "text/plain")

        def _stream(self) -> None:
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.end_headers()
            q = log.subscribe()
            try:
                while True:
                    try:
                        chunk = f"data: {json.dumps(q.get(timeout=15))}\n\n"
                    except queue.Empty:
                        chunk = ": ping\n\n"
                    self.wfile.write(chunk.encode("utf-8"))
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
            finally:
                log.unsubscribe(q)

    return Handler


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Live web viewer for FXR tag events as JSON (tcpip-server)."
    )
    parser.add_argument("--host", help="Reader IP or hostname (example: 192.168.1.40)")
    parser.add_argument("--port", type=int, default=8081, help="Reader tcpipport (default: 8081)")
    parser.add_argument("--web-port", type=int, default=8000, help="Viewer port (default: 8000)")
    parser.add_argument("--timeout", type=float, default=10.0, help="Connect timeout (default: 10)")
    parser.add_argument("--retry-delay", type=float, default=2.0, help="Reconnect delay (default: 2)")
    parser.add_argument("--demo", action="store_true", help="Generate fake events, no reader needed")
    parser.add_argument("--no-browser", action="store_true", help="Do not open a browser window")
    args = parser.parse_args()

    if not args.demo and not args.host:
        parser.error("--host is required (or use --demo to preview without a reader)")

    log = EventLog()
    stop = threading.Event()

    if args.demo:
        worker = threading.Thread(target=demo_worker, args=(log, stop), daemon=True)
    else:
        worker = threading.Thread(
            target=reader_worker,
            args=(log, args.host, args.port, args.timeout, args.retry_delay, stop),
            daemon=True,
        )
    worker.start()

    url = f"http://localhost:{args.web_port}/"
    server = ThreadingHTTPServer(("0.0.0.0", args.web_port), make_handler(log))
    server.daemon_threads = True

    print("\n=== FXR tag events ===")
    print(f"Source: {'demo mode' if args.demo else f'{args.host}:{args.port}'}")
    print(f"Viewer: {url}")
    print("Stop with Ctrl+C\n")

    if not args.no_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped by user.")
    finally:
        stop.set()
        server.shutdown()
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
