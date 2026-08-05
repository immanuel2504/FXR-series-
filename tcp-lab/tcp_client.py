"""Plain TCP client that connects to the reader's tcpip-server and prints tag JSON (no TLS)."""

from __future__ import annotations

import argparse
import socket


def main() -> None:
    parser = argparse.ArgumentParser(description="Connect to FXR plain TCP and print events")
    parser.add_argument("--host", required=True, help="Reader IP")
    parser.add_argument("--port", type=int, default=8081)
    args = parser.parse_args()

    print(f"Connecting to {args.host}:{args.port} (plain TCP) ...")
    with socket.create_connection((args.host, args.port), timeout=15) as sock:
        print("Connected. Waiting for tag events (Ctrl+C to stop)...")
        while True:
            data = sock.recv(65536)
            if not data:
                print("Connection closed by reader")
                break
            print(data.decode("utf-8", errors="replace"), end="" if data.endswith(b"\n") else "\n")


if __name__ == "__main__":
    main()
