# Full steps — how to use WebSocket testing

Use the browser app only. **No Python script needed.**

Unlike `tcpip-server`, a browser can speak WebSocket natively, so it connects straight to the reader:

```text
TCP path:        READER → python bridge → browser
WebSocket path:  READER → browser
```

Events are shown as formatted, colour-coded JSON, one card per event.

---

## What you need

| Item | Example |
|---|---|
| Reader IP | `192.168.1.40` |
| Same network as the PC running the browser | yes |
| REST access (Swagger / Postman) | bearer token after login |
| Browser | Chrome or Edge |
| Files | `04_data_websocket.json`, `websocket_dashboard.html` |

Nothing to install. No Python, no pip, no server.

---

## Step 1 — Clear old TCP/WebSocket data link (if any)

Only **one** of `WEBSOCKET` or `tcpip-server` is allowed.

If you previously used TCP, clear data connections first:

- Body: `../01_channels/06_clear_data_connections.json`
- Method: `PUT`
- URL: `https://<READER_IP>/cloud/cloudConfig`

Expect success (empty string / 200).

---

## Step 2 — Enable WebSocket on the reader

- Body: `04_data_websocket.json`
- Method: `PUT`
- URL: `https://<READER_IP>/cloud/cloudConfig`
- Header: `Content-Type: application/json` + bearer auth

Expect success (empty string / 200).

---

## Step 3 — (For wss) Trust the reader certificate in Chrome

1. Open Chrome.
2. Go to: `https://<READER_IP>/`
3. If warning appears → **Advanced** → **Proceed** (accept certificate).

---

## Step 4 — Open the dashboard

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\examples\system_testing\PUT_cloud_cloudConfig\02_connection_types
start websocket_dashboard.html
```

Or double-click `websocket_dashboard.html`.

It is one self-contained file. No server, no install, no Python — just open it.

**Running on a different PC?** The browser must be on the reader's network. Copy the single file `websocket_dashboard.html` to that machine and double-click it there. Nothing else needs to go with it.

---

## Step 5 — Connect

1. Enter reader IP (e.g. `192.168.1.40`)
2. Scheme: `wss (443)` first
3. Path: `/ws`
4. Click **Connect**
5. Status pill should turn green: **Connected**

If connect fails → switch scheme to `ws (80)` → **Connect** again.

The IP and scheme are remembered, so next time you only press **Connect**.

---

## Step 6 — Start reading tags

- Method: `PUT`
- URL: `https://<READER_IP>/cloud/start`

---

## Step 7 — Present a tag

Hold a tag in front of the antenna.

Each event appears as a JSON card, newest at the top:

```json
{
  "data": {
    "format": "epc",
    "idHex": "E28011700000020069A1B4C06",
    "peakRssi": -61,
    "antenna": 2
  },
  "timestamp": "2026-08-04T05:04:25.561+00:00",
  "type": "SIMPLE"
}
```

| Control | Purpose |
|---|---|
| **Pause** | Freeze the view; events keep counting in the background |
| **Clear** | Empty the feed and reset the counter |
| **Events received** | Running total since connect or last clear |
| `#12` in card header | Sequence number, so you can spot gaps |
| `not JSON` marker | Line would not parse — shown raw rather than dropped |

Payloads are shown exactly as the reader sent them, nothing summarised, so you can verify field names and report formats directly.

---

## Step 8 — Stop when done

1. Click **Disconnect** in the dashboard.
2. Optional: `PUT /cloud/stop`

---

## Quick checklist

- [ ] Browser PC is on the reader's network  
- [ ] Cleared old TCP if needed  
- [ ] `PUT /cloud/cloudConfig` with `04_data_websocket.json` → OK  
- [ ] Accepted `https://READER_IP/` cert (for wss)  
- [ ] Opened `websocket_dashboard.html`  
- [ ] Connected (`wss` or `ws` + `/ws`)  
- [ ] `PUT /cloud/start` → OK  
- [ ] Tag events show as JSON cards  

---

## If it does not work

| Problem | Try |
|---|---|
| Connect fails on `wss` | Accept cert at `https://READER_IP/`, or use scheme `ws` |
| Connect refused | Confirm Step 2 succeeded; same network |
| Connected but no tags | `PUT /cloud/start`? Antenna/mode OK? Tag in range? |
| Conflict / 422 | Clear data connections, then apply WebSocket again |
| Status went red on its own | Reader closed the link — check the `code=` in the message line |
| Cards marked `not JSON` | Reader sent a non-JSON line; check the report format |
| Nothing at all happens on Connect | Browser cannot reach the reader — this PC must be on the reader's network |

The message line under the buttons always shows the last thing that happened, including the exact WebSocket URL used and any close code.

---

## Why this needs no Python

A browser cannot open a raw TCP socket, which is why `tcpip-server` needs
[`../../TCP_simple_setup/tcp_dashboard.py`](../../TCP_simple_setup/tcp_dashboard.py) as a bridge.

WebSocket is different — browsers speak it natively, so the page connects to the reader directly. Nothing to install, nothing to run, and it works the same on any machine that can reach the reader.

The one requirement remains: **the PC running the browser must be on the reader's network.**

---

## Other clients

`websocket_dashboard.html` is the easiest, but anything that speaks WebSocket works.

### Browser DevTools console

Press F12 on any page, paste into Console:

```javascript
const ws = new WebSocket('wss://192.168.1.40/ws');
ws.onmessage = e => console.log(JSON.parse(e.data));
```

Also useful: **DevTools → Network → WS → Messages** shows every frame with direction and timing. Best view available when you need to see what is actually on the wire.

### Postman

**New → WebSocket Request** → `wss://<READER_IP>/ws` → Connect.

Handy because you already use Postman for `/cloud/cloudConfig` and `/cloud/start`.

### PowerShell, nothing to install

```powershell
$ws = [System.Net.WebSockets.ClientWebSocket]::new()
$ws.ConnectAsync([Uri]'ws://192.168.1.40/ws', [Threading.CancellationToken]::None).Wait()
$buf = [byte[]]::new(8192)
while ($ws.State -eq 'Open') {
  $seg = [ArraySegment[byte]]::new($buf)
  $r = $ws.ReceiveAsync($seg, [Threading.CancellationToken]::None).Result
  [Text.Encoding]::UTF8.GetString($buf, 0, $r.Count)
}
```

Uses `ws://` on purpose — certificate bypass for `wss://` differs between PowerShell 5.1 and 7.

### Python

[`websocket_client_test.py`](./websocket_client_test.py) in this folder. Needs `pip install websocket-client` (see [`requirements.txt`](./requirements.txt)).

### Command line

`websocat wss://<READER_IP>/ws --insecure`, or `wscat -c wss://<READER_IP>/ws --no-check` if you have Node.

---

## What will NOT work

WebSocket is not raw TCP. A connection starts as an HTTP request with an `Upgrade: websocket` header, then messages travel in binary frames. A tool that only opens a socket cannot do the handshake or decode the frames.

| Tool | Raw TCP (`tcpip-server`) | WebSocket |
|---|---|---|
| Browser | no | **yes, natively** |
| Postman | no | **yes** |
| PuTTY raw, telnet, ncat | yes | **no** |
| websocat, wscat | no | yes |
| PowerShell | `TcpClient` | `ClientWebSocket` |
| Python | stdlib `socket` | needs `websocket-client` |
| `Test-NetConnection` | port check only | port check only |

`Test-NetConnection <READER_IP> -Port 443` still confirms the port is reachable, but it cannot upgrade, so it will never show a tag.

One bonus of WebSocket: framing is part of the protocol, so one message sent is one message received. None of the newline-splitting care needed on the TCP path applies here.
