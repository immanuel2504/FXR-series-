#!/usr/bin/env python3
"""
WebSocket client for FXR90 when cloudConfig has verifyPeer: true.

Use with: config/02_data_websocket_verify_peer.json

Presents a client certificate over wss (mutual TLS).
Plain ws:// is not used — the reader must see your client cert on TLS.

Reader side (required for handshake to succeed):
  Install the CA that signed your client cert so the reader trusts it.

Client side (this script):
  Provide --cert and --key (PEM files).

Example:
  py -3 ws_client_verify_peer_true.py --host 192.168.1.40 --cert client.crt --key client.key
  py -3 ws_client_verify_peer_true.py --host 192.168.1.40 --cert certs/client.crt --key certs/client.key
"""

from __future__ import annotations

import argparse
import ssl
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="WebSocket client for WEBSOCKET with verifyPeer=true (client cert required)."
    )
    parser.add_argument(
        "--host",
        required=True,
        help="Reader IP or hostname (example: 192.168.1.40)",
    )
    parser.add_argument(
        "--path",
        default="/ws",
        help="WebSocket path (default: /ws)",
    )
    parser.add_argument(
        "--cert",
        type=Path,
        required=True,
        help="Client certificate PEM file (presented to the reader)",
    )
    parser.add_argument(
        "--key",
        type=Path,
        required=True,
        help="Client private key PEM file",
    )
    parser.add_argument(
        "--trace",
        action="store_true",
        help="Enable websocket-client debug trace",
    )
    args = parser.parse_args()

    if not args.cert.is_file():
        print(f"Client cert not found: {args.cert}")
        return 1
    if not args.key.is_file():
        print(f"Client key not found: {args.key}")
        return 1

    try:
        import websocket
    except ImportError:
        print(
            "Missing package: websocket-client\n"
            "Install with:\n"
            "  py -3 -m pip install -r requirements.txt"
        )
        return 1

    path = args.path if args.path.startswith("/") else f"/{args.path}"
    url = f"wss://{args.host}{path}"

    def on_message(_ws, message):
        print(message)

    def on_error(_ws, error):
        print(f"Error: {error}")

    def on_close(_ws, close_status_code, close_msg):
        print(f"Closed. code={close_status_code} msg={close_msg}")

    def on_open(_ws):
        print("Opened (verifyPeer=true + client cert). Waiting for tag events... (Ctrl+C to stop)\n")

    if args.trace:
        websocket.enableTrace(True)

    print(f"Connecting to {url} ...")
    print(f"Client cert: {args.cert}")
    print(f"Client key:  {args.key}")
    print("Reader config: PUT config/02_data_websocket_verify_peer.json (verifyPeer: true)")
    print("After connect: PUT /cloud/start, then present a tag.\n")

    ws_app = websocket.WebSocketApp(
        url,
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close,
    )

    try:
        ws_app.run_forever(
            sslopt={
                "certfile": str(args.cert),
                "keyfile": str(args.key),
                "cert_reqs": ssl.CERT_NONE,
                "check_hostname": False,
                "ssl_version": ssl.PROTOCOL_TLS_CLIENT,
            }
        )
    except KeyboardInterrupt:
        print("\nStopped by user.")
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
