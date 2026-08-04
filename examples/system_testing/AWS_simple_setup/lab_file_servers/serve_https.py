"""Serve certs/ over HTTPS for reader PFX download (lab only)."""

from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import argparse
import ssl
import os


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab HTTPS file server for PFX download")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8443)
    parser.add_argument(
        "--dir",
        default=str(Path(__file__).resolve().parent.parent / "certs"),
        help="Folder to serve (default: ../certs)",
    )
    parser.add_argument(
        "--cert",
        default=str(Path(__file__).resolve().parent / "tls" / "server.crt"),
    )
    parser.add_argument(
        "--key",
        default=str(Path(__file__).resolve().parent / "tls" / "server.key"),
    )
    args = parser.parse_args()

    root = Path(args.dir).resolve()
    if not root.is_dir():
        raise SystemExit(f"Directory not found: {root}")

    cert = Path(args.cert)
    key = Path(args.key)
    if not cert.is_file() or not key.is_file():
        raise SystemExit(
            f"Missing TLS files.\n  cert: {cert}\n  key:  {key}\n"
            "Run: .\\generate_server_tls.ps1"
        )

    os.chdir(root)
    httpd = HTTPServer((args.host, args.port), SimpleHTTPRequestHandler)
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(certfile=str(cert), keyfile=str(key))
    httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)

    print(f"Serving {root}")
    print(f"HTTPS URL example: https://<THIS_PC_LAN_IP>:{args.port}/aws-iot-device.pfx")
    print("Lab tip: use verifyPeer=false and verifyHost=false on the reader.")
    print("Ctrl+C to stop.")
    httpd.serve_forever()


if __name__ == "__main__":
    main()
