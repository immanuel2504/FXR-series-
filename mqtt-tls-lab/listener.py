import ssl
from pathlib import Path

import paho.mqtt.client as mqtt

HERE = Path(__file__).resolve().parent
CERTS = HERE / "certs"
TOPIC = "site/dock01/tevents"
HOST = "127.0.0.1"
PORT = 8883


def on_connect(client, userdata, flags, reason_code, properties=None):
    print(f"Connected: {reason_code}", flush=True)
    client.subscribe(TOPIC)
    print(f"Subscribed to {TOPIC}", flush=True)


def on_message(client, userdata, msg):
    print(
        f"[{msg.topic}] {msg.payload.decode('utf-8', errors='replace')}",
        flush=True,
    )


def main():
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id="lab-listener",
    )
    client.tls_set(
        ca_certs=str(CERTS / "ca.pem"),
        certfile=str(CERTS / "client.crt"),
        keyfile=str(CERTS / "client.key"),
        tls_version=ssl.PROTOCOL_TLS_CLIENT,
    )
    client.tls_insecure_set(False)

    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Connecting to {HOST}:{PORT} ...", flush=True)
    client.connect(HOST, PORT, keepalive=60)
    client.loop_forever()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nListener stopped", flush=True)
