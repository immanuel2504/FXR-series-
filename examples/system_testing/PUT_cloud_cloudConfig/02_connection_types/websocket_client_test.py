#!/usr/bin/env python3
"""
WebSocket client for testing FXR90 data.event type = WEBSOCKET.

Zebra IoT Connector pattern:
  Reader acts as WebSocket server.
  Client connects to:  wss://<READER_IP>/ws   (HTTPS/443)
                   or:  ws://<READER_IP>/ws    (HTTP/80)

Flow:
  1. PUT 04_data_websocket.json  ->  PUT /cloud/cloudConfig
  2. pip install websocket-client
  3. Run this script
  4. PUT /cloud/start
  5. Present a tag — events print here

Example:
  py -3 websocket_client_test.py --host 192.168.1.40
  py -3 websocket_client_test.py --host 192.168.1.40 --insecure
"""

from __future__ import annotations

import argparse
import ssl
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="WebSocket client to receive FXR90 tag events (WEBSOCKET)."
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
        "--insecure",
        action="store_true",
        help="Use ws:// on port 80 instead of wss:// on 443",
    )
    parser.add_argument(
        "--trace",
        action="store_true",
        help="Enable websocket-client debug trace",
    )
    args = parser.parse_args()

    try:
        import websocket
    except ImportError:
        print(
            "Missing package: websocket-client\n"
            "Install with:\n"
            "  py -3 -m pip install websocket-client"
        )
        return 1

    scheme = "ws" if args.insecure else "wss"
    path = args.path if args.path.startswith("/") else f"/{args.path}"
    url = f"{scheme}://{args.host}{path}"

    def on_message(_ws, message):
        print(message)

    def on_error(_ws, error):
        print(f"Error: {error}")

    def on_close(_ws, close_status_code, close_msg):
        print(f"Closed. code={close_status_code} msg={close_msg}")

    def on_open(_ws):
        print("Opened connection. Waiting for tag events... (Ctrl+C to stop)\n")

    if args.trace:
        websocket.enableTrace(True)

    print(f"Connecting to {url} ...")
    print("After connect: PUT /cloud/start on the reader, then present a tag.\n")

    ws_app = websocket.WebSocketApp(
        url,
        on_open=on_open,
        on_message=on_message,
        on_error=on_error,
        on_close=on_close,
    )

    try:
        if args.insecure:
            ws_app.run_forever()
        else:
            # TLS1_2 required for Python 3.10+ with many readers (Zebra note)
            ws_app.run_forever(
                sslopt={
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
