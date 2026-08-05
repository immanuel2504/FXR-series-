"""TLS client that connects to the reader's tcpip-server and prints tag JSON."""

from __future__ import annotations

import argparse
import ssl
import socket
from pathlib import Path

CERTS = Path(__file__).resolve().parent / "certs"


def main() -> None:
    parser = argparse.ArgumentParser(description="Connect to FXR secure TCP and print events")
    parser.add_argument("--host", required=True, help="Reader IP (must match server cert SAN)")
    parser.add_argument("--port", type=int, default=8081)
    parser.add_argument("--ca", type=Path, default=CERTS / "ca.pem")
    parser.add_argument("--cert", type=Path, default=CERTS / "client.crt")
    parser.add_argument("--key", type=Path, default=CERTS / "client.key")
    parser.add_argument(
        "--no-client-cert",
        action="store_true",
        help="Do not present client cert (use when reader verifyPeer is false)",
    )
    args = parser.parse_args()

    ctx = ssl.create_default_context(cafile=str(args.ca))
    ctx.check_hostname = False  # lab often uses IP SAN; set True if DNS SAN matches
    ctx.verify_mode = ssl.CERT_REQUIRED

    if not args.no_client_cert:
        ctx.load_cert_chain(certfile=str(args.cert), keyfile=str(args.key))

    print(f"Connecting to {args.host}:{args.port} ...")
    with socket.create_connection((args.host, args.port), timeout=15) as raw:
        with ctx.wrap_socket(raw, server_hostname=args.host) as sock:
            print("TLS connected. Waiting for tag events (Ctrl+C to stop)...")
            while True:
                data = sock.recv(65536)
                if not data:
                    print("Connection closed by reader")
                    break
                print(data.decode("utf-8", errors="replace"), end="" if data.endswith(b"\n") else "\n")


if __name__ == "__main__":
    main()
