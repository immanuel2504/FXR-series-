import asyncio
from pathlib import Path

from amqtt.broker import Broker

HERE = Path(__file__).resolve().parent
CERTS = HERE / "certs"

config = {
    "listeners": {
        "default": {
            "type": "tcp",
            "bind": "127.0.0.1:8883",
            "ssl": True,
            "certfile": str(CERTS / "server.crt"),
            "keyfile": str(CERTS / "server.key"),
            "cafile": str(CERTS / "ca.crt"),
        }
    },
    "topic-check": {"enabled": False},
}


async def main():
    broker = Broker(config)
    print("Starting TLS MQTT broker on 127.0.0.1:8883 ...", flush=True)
    await broker.start()
    print("TLS MQTT broker is running", flush=True)
    print("Press Ctrl+C to stop", flush=True)
    # Keep process alive (amqtt may return from start() or keep serving)
    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nBroker stopped")
