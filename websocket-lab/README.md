# WebSocket Lab — steps (same style as tcp-lab / mqtt-tls-lab)

Lab folder: `FXR-Series/websocket-lab`  
Schema source: `FXR90-rest-api.yaml` → `PUT /cloud/cloudConfig` → `type: "WEBSOCKET"`

---

## How this differs from TCP

| | TCP (`tcp-lab`) | WebSocket (`websocket-lab`) |
|---|---|---|
| Connection type | `tcpip-server` | `WEBSOCKET` |
| Reader role | TCP/TLS server | WebSocket server |
| Who connects | Your PC (`tcp_viewer` / `tls_viewer`) | **Browser** (native) or Python |
| Port / URL | `tcpipport` e.g. `8081` | `ws://IP/ws` or `wss://IP/ws` |
| Need Python bridge? | Yes for HTML (TCP) | **No** — browser speaks WebSocket |
| Custom lab CA? | Yes for secure TCP | Usually **no** — `wss` uses reader HTTPS cert |

```text
Browser / PC  ──→  wss://READER_IP/ws  (or ws://)  ──→  tag JSON
```

Only **one** of `WEBSOCKET` or `tcpip-server` is allowed on data at a time.

---

## Plain vs secure (browser link)

This is **not** the same as TCP `enableSecurity` + custom PEMs.

| Browser scheme | Meaning | Port |
|---|---|---|
| `ws` | Plain WebSocket (no TLS) | **80** |
| `wss` | WebSocket over TLS | **443** (reader HTTPS cert) |

cloudConfig for both is the same lab file (`01`). You choose `ws` or `wss` in the HTML dashboard.

---

## What we will do

```text
Phase A — Clear old TCP/WebSocket (if needed)
Phase B — PUT WEBSOCKET cloudConfig
Phase C — Open HTML dashboard (ws or wss)
Phase D — PUT /cloud/start → present tag
Phase E — Optional Python console client
```

---

## Phase A — Clear old TCP / WebSocket

If you already ran `tcp-lab`, clear data connections first (only one of TCP or WebSocket).

Example clear body (from system tests):

```json
{
  "endpointConfig": {
    "data": {
      "event": {
        "connections": []
      }
    }
  }
}
```

```text
PUT https://<READER_IP>/cloud/cloudConfig
```

Expect success (200).

---

## Phase B — Enable WebSocket on the reader

### B1. Apply lab config

```text
PUT https://<READER_IP>/cloud/cloudConfig
Body = config/01_data_websocket.json
```

That JSON sets:

| Field | Value |
|---|---|
| `type` | `WEBSOCKET` |
| `options.security.verifyPeer` | `false` (lab default) |

### B2. Schema tree (data WebSocket)

```text
endpointConfig
 └── data.event.connections[]
      ├── name, description
      ├── type: "WEBSOCKET"
      ├── options
      │    └── security
      │         └── verifyPeer
      └── additionalOptions
           └── retention / batching
```

YAML example uses the same shape (`set_config_data_websocket` in `FXR90-rest-api.yaml`).

### Config files

| File | Use |
|---|---|
| `config/01_data_websocket.json` | Lab default (`verifyPeer: false`) |
| `config/02_data_websocket_verify_peer.json` | `verifyPeer: true` (advanced; browsers rarely send client certs) |

---

## Phase C — HTML dashboard (recommended)

### C1. Open the page

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\websocket-lab
start websocket_dashboard.html
```

Or double-click `websocket_dashboard.html`.

No Python, no pip, no local server — the browser connects **directly** to the reader.

**Different PC?** Copy only `websocket_dashboard.html` to that machine (same network as the reader).

### C2. For `wss` — trust the reader cert once

1. Open Chrome / Edge  
2. Go to `https://<READER_IP>/`  
3. If warning → **Advanced** → **Proceed** (accept certificate)

That teaches the browser to trust the reader for `wss://<READER_IP>/ws`.

### C3. Connect in the dashboard

1. Enter reader IP (e.g. `192.168.1.50`)  
2. Scheme: try **`wss (443)`** first  
3. Path: `/ws`  
4. Click **Connect**  
5. Status should turn green: **Connected**

If `wss` fails → switch scheme to **`ws (80)`** → Connect again.

| Mode | Scheme | Needs cert accept? |
|---|---|---|
| Secure browser link | `wss` | Yes (`https://READER_IP/` once) |
| Plain (no TLS) | `ws` | No |

IP and scheme are remembered in the browser for next time.

---

## Phase D — Start inventory + see tags

```text
PUT https://<READER_IP>/cloud/start
```

Present a tag → JSON cards appear on the HTML page (newest on top).

| Control | Purpose |
|---|---|
| **Pause** | Freeze the view; counter still updates |
| **Clear** | Empty feed + reset counter |
| **Disconnect** | Close WebSocket |

Stop when done: **Disconnect**, optional `PUT /cloud/stop`.

---

## Phase E — Optional Python console client

HTML is enough for most labs. Use Python if you want terminal output.

### E1. Install package

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\websocket-lab
py -3 -m pip install -r requirements.txt
```

### E2. Secure link (`wss`)

```powershell
py -3 ws_client.py --host 192.168.1.50
```

Script skips TLS hostname/cert verify for lab convenience (reader self-signed).

### E3. Plain link (`ws`)

```powershell
py -3 ws_client.py --host 192.168.1.50 --insecure
```

Then `PUT /cloud/start` and present a tag — events print in the terminal.

---

## Compared to mqtt-tls-lab / tcp-lab

| Lab | TLS server | You create lab CA? | See events in |
|---|---|---|---|
| `mqtt-tls-lab` | Python broker | Yes | listener / fake reader |
| `tcp-lab` | Reader TCP | Yes (secure path) | `tcp_viewer` / `tls_viewer` |
| `websocket-lab` | Reader WS | No (uses reader HTTPS for `wss`) | `websocket_dashboard.html` |

---

## Troubleshooting

| Problem | Check |
|---|---|
| Connect fails on `wss` | Accept cert at `https://READER_IP/`, or use `ws` |
| Connection refused | Phase B applied? Same network? |
| Connected but no tags | `PUT /cloud/start`? Antenna / tag in range? |
| Conflict / 422 | Clear data connections; only one WEBSOCKET or tcpip-server |
| Status went red | Reader closed link — note `code=` in message line |
| Raw TCP tools fail | Telnet / ncat cannot do WebSocket handshake — use browser or `ws_client.py` |

---

## Worksheet

```text
Cleared old TCP (if any): yes / no
PUT 01_data_websocket.json OK: yes / no
Dashboard opened: yes / no
Scheme used: ws / wss
Connected: yes / no
PUT /cloud/start OK: yes / no
Tag events in HTML: yes / no
```

---

## Related

| Resource | Path |
|---|---|
| TCP lab | [`../tcp-lab/README.md`](../tcp-lab/README.md) |
| MQTT TLS lab | [`../mqtt-tls-lab/README.md`](../mqtt-tls-lab/README.md) |
| Earlier system-test how-to | [`../examples/system_testing/PUT_cloud_cloudConfig/02_connection_types/WEBSOCKET_HOW_TO_USE.md`](../examples/system_testing/PUT_cloud_cloudConfig/02_connection_types/WEBSOCKET_HOW_TO_USE.md) |
| OpenAPI schema | [`../FXR90-rest-api.yaml`](../FXR90-rest-api.yaml) |
