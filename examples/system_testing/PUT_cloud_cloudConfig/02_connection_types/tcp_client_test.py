#!/usr/bin/env python3
"""
TCP client for testing FXR90 data.event type = tcpip-server.

Flow:
  1. PUT 03_data_tcpip_server.json  ->  PUT /cloud/cloudConfig
  2. Run this script (connects to reader IP:port)
  3. PUT /cloud/start
  4. Present a tag — events print here

Example:
  py -3 tcp_client_test.py --host 192.168.1.40 --port 8081
"""

from __future__ import annotations

import argparse
import socket
import sys
import time


def connect(host: str, port: int, timeout: float) -> socket.socket:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    sock.connect((host, port))
    sock.settimeout(None)  # block while waiting for tag events
    return sock


def recv_loop(sock: socket.socket) -> None:
    print("Connected. Waiting for tag events... (Ctrl+C to stop)\n")
    buffer = b""
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            print("\nConnection closed by reader.")
            return
        buffer += chunk
        # Print complete lines; keep leftover partial data
        while b"\n" in buffer:
            line, buffer = buffer.split(b"\n", 1)
            text = line.decode("utf-8", errors="replace").strip()
            if text:
                print(text)
        # If no newlines, still show raw chunk so you see activity
        if buffer and b"\n" not in buffer and len(buffer) > 0:
            # Wait for more data; if buffer grows large, flush it
            if len(buffer) >= 2048:
                print(buffer.decode("utf-8", errors="replace"))
                buffer = b""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="TCP client to receive FXR90 tag events (tcpip-server)."
    )
    parser.add_argument(
        "--host",
        required=True,
        help="Reader IP or hostname (example: 192.168.1.40)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8081,
        help="tcpipport from 03_data_tcpip_server.json (default: 8081)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Connect timeout in seconds (default: 10)",
    )
    parser.add_argument(
        "--reconnect",
        action="store_true",
        help="Keep retrying if the connection drops",
    )
    parser.add_argument(
        "--retry-delay",
        type=float,
        default=2.0,
        help="Seconds between reconnect attempts (default: 2)",
    )
    args = parser.parse_args()

    print(f"Connecting to {args.host}:{args.port} ...")

    while True:
        sock = None
        try:
            sock = connect(args.host, args.port, args.timeout)
            recv_loop(sock)
        except KeyboardInterrupt:
            print("\nStopped by user.")
            return 0
        except ConnectionRefusedError:
            print(
                f"Connection refused at {args.host}:{args.port}.\n"
                "Check: cloudConfig applied, tcpip-server active, correct IP/port, same network."
            )
        except socket.timeout:
            print(
                f"Timed out connecting to {args.host}:{args.port}.\n"
                "Check reader IP, port, and firewall."
            )
        except OSError as exc:
            print(f"Network error: {exc}")
        finally:
            if sock is not None:
                try:
                    sock.close()
                except OSError:
                    pass

        if not args.reconnect:
            return 1

        print(f"Retrying in {args.retry_delay}s ...")
        try:
            time.sleep(args.retry_delay)
        except KeyboardInterrupt:
            print("\nStopped by user.")
            return 0


if __name__ == "__main__":
    sys.exit(main())
