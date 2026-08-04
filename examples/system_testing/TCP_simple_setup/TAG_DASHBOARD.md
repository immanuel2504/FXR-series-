# Live tag events in a browser (JSON view)

Shows each tag event as formatted, colour-coded JSON in your browser instead of raw lines in a console.

Script: [`tcp_dashboard.py`](./tcp_dashboard.py) — replaces **step 4** of [`SIMPLE_TCP_SETUP.md`](./SIMPLE_TCP_SETUP.md).

---

## Quick start

**1. Start it** (demo mode needs no reader):

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\examples\system_testing\TCP_simple_setup
py -3 tcp_dashboard.py --demo
```

**2. See the result** — a browser opens automatically. If it does not, open this yourself:

```text
http://localhost:8000/
```

The results are **only** in the browser. The terminal shows connection status lines, not tag events.

**3. Stop it** — press Ctrl+C in that terminal.

Leave the terminal window open while you watch. Closing it stops the viewer.

---

## Why a bridge is needed

A browser **cannot open a raw TCP socket**. It only speaks HTTP and WebSocket.

So one program has to sit in the middle: TCP client to the reader on one side, web server to the browser on the other.

```text
READER              tcp_dashboard.py                BROWSER
──────              ────────────────                ───────
tcpip-server  ──TCP 8081──→  TCP client
                             web server  ──HTTP 8000──→  JSON events
                                         ──SSE push───→  updates as tags arrive
```

`tcp_dashboard.py` is that bridge. It reuses the same socket logic as [`tcp_client_test.py`](./tcp_client_test.py).

**Want to skip the bridge entirely?** Switch the data plane to `WEBSOCKET`. Browsers speak WebSocket natively, so a single HTML file connects to the reader directly — no Python at all. See [`../PUT_cloud_cloudConfig/02_connection_types/WEBSOCKET_HOW_TO_USE.md`](../PUT_cloud_cloudConfig/02_connection_types/WEBSOCKET_HOW_TO_USE.md). Note the reader allows only one of `tcpip-server` or `WEBSOCKET` on data at a time.

---

## Demo mode

`--demo` invents realistic tag events instead of connecting to a reader.

Use it to prove the viewer itself works before blaming the reader or the network. If demo mode shows events but a real run does not, the problem is the TCP connection, not the viewer.

---

## Real use

Prerequisite: `PUT /cloud/cloudConfig` with [`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json) returned OK.

```powershell
py -3 tcp_dashboard.py --host <READER_IP> --port 8081
```

Then:

```text
PUT https://<READER_IP>/cloud/start
```

Present a tag. Events appear in the browser.

**No pip install needed.** Standard library only, same as the terminal client — so it copies to a lab PC as a single file (see [`RUN_CLIENT_ON_ANOTHER_PC.md`](./RUN_CLIENT_ON_ANOTHER_PC.md)).

---

## What the page shows

Each event is a card with the raw JSON exactly as the reader sent it, pretty-printed and colour-coded:

```json
{
  "data": {
    "format": "epc",
    "idHex": "E28011700000020069A1B4C06",
    "peakRssi": -61,
    "antenna": 2,
    "channel": 902.8
  },
  "timestamp": "2026-08-04T05:04:25.561+00:00",
  "type": "SIMPLE"
}
```

| Element | Meaning |
|---|---|
| Status pill | Green = TCP connected to the reader. Grey = not connected, with the reason |
| Events received | Running count since start or last clear |
| `#12` in the card header | Sequence number, so you can spot gaps |
| Time in the card header | When this PC received the event |
| `not JSON` marker | Line arrived that would not parse — shown raw rather than dropped |
| Pause | Freeze the view while events keep arriving in the background |
| Clear | Empty the feed and reset the counter |

Newest event appears at the top. The feed keeps the most recent 200 on screen and the last 500 in memory for page refreshes.

Nothing is aggregated or summarised — you see the payload as sent, which is what you want when validating field names, report formats, or filter settings.

The script reconnects automatically, so you can start it before the reader is ready and leave it running.

---

## Options

| Flag | Default | Purpose |
|---|---|---|
| `--host` | required | Reader IP (not needed with `--demo`) |
| `--port` | `8081` | Reader `tcpipport` |
| `--web-port` | `8000` | Viewer port, change if 8000 is taken |
| `--demo` | off | Fake events, no reader |
| `--no-browser` | off | Do not auto-open a browser |
| `--timeout` | `10` | Connect timeout, seconds |
| `--retry-delay` | `2` | Reconnect delay, seconds |

---

## Watching from another machine

The viewer listens on all interfaces, so a phone or second PC on the same LAN can open:

```text
http://<PC_RUNNING_THE_SCRIPT>:8000/
```

Useful when the lab PC is next to the reader and you want to watch from your desk.

Find the address to use with:

```powershell
Get-NetIPAddress -AddressFamily IPv4 | Select-Object IPAddress, InterfaceAlias
```

---

## Stopping the viewer

Normal way — Ctrl+C in the terminal running the script.

If the window is gone and the port is still held:

```powershell
Get-NetTCPConnection -LocalPort 8000 -State Listen | Select-Object OwningProcess
Stop-Process -Id <THAT_PROCESS_ID> -Force
```

Killing it this way reports a nonzero exit code. That is the force-stop, not a failure.

To check whether one is already running before starting another:

```powershell
Test-NetConnection localhost -Port 8000
```

`TcpTestSucceeded : True` means something already holds port 8000. Either use it, or start the new one on a different port with `--web-port 8123`.

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Nothing appears in the terminal | Expected — events only render in the browser | Open `http://localhost:8000/` |
| Browser did not open by itself | Auto-open blocked or no default browser | Paste `http://localhost:8000/` manually |
| Page will not load at all | Script not running, or stopped | Restart it and keep the terminal open |
| Status stays grey, "Connection refused" | Reader not listening on that port | Re-check `PUT /cloud/cloudConfig` and `tcpipport` |
| Status stays grey, "Timed out" | Reader not reachable at all | Check IP, same LAN, firewall |
| Green but no events | Connected, reader not producing | `PUT /cloud/start`, check antenna and power |
| Cards marked `not JSON` | Reader sent something that is not a JSON line | Check the report format on the reader |
| Browser will not open the page | Port 8000 already in use | `--web-port 8123` |

---

## Terminal version

Prefer plain console output? [`tcp_client_test.py`](./tcp_client_test.py) prints the same lines with no web server.

---

## Related

| Resource | Path |
|---|---|
| Main setup guide | [`SIMPLE_TCP_SETUP.md`](./SIMPLE_TCP_SETUP.md) |
| Terminal client | [`tcp_client_test.py`](./tcp_client_test.py) |
| Run on another PC | [`RUN_CLIENT_ON_ANOTHER_PC.md`](./RUN_CLIENT_ON_ANOTHER_PC.md) |
| Nonsecure config | [`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json) |
