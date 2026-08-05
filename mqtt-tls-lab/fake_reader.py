import json
import ssl
import time
from pathlib import Path

import paho.mqtt.client as mqtt

HERE = Path(__file__).resolve().parent
CERTS = HERE / "certs"
TOPIC = "site/dock01/tevents"
HOST = "127.0.0.1"
PORT = 8883


def main():
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id="fxr90-fake-reader",
    )
    client.tls_set(
        ca_certs=str(CERTS / "ca.pem"),
        certfile=str(CERTS / "client.crt"),
        keyfile=str(CERTS / "client.key"),
        tls_version=ssl.PROTOCOL_TLS_CLIENT,
    )
    client.tls_insecure_set(False)

    print(f"Connecting to {HOST}:{PORT} ...", flush=True)
    client.connect(HOST, PORT, keepalive=60)
    client.loop_start()
    time.sleep(0.5)

    for i in range(1, 6):
        event = {
            "reader": "fxr90-fake-reader",
            "epc": f"E2801191A0{i:06d}",
            "antenna": 1,
            "rssi": -55 - i,
            "seq": i,
        }
        payload = json.dumps(event)
        result = client.publish(TOPIC, payload, qos=1)
        result.wait_for_publish(timeout=5)
        print(f"Published: {payload}", flush=True)
        time.sleep(1)

    client.loop_stop()
    client.disconnect()
    print("Done", flush=True)


if __name__ == "__main__":
    main()
