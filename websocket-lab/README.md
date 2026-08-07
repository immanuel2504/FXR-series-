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
| Custom lab CA? | Yes for secure TCP | Usually **no** for `wss` — uses reader HTTPS cert |
| Pick cert by name in cloudConfig? | Yes (`installedCertificateName`) | **No** — WEBSOCKET has only `verifyPeer` |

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

### What “wss uses reader HTTPS cert” means

The reader already has a certificate for its web UI / REST API:

```text
https://READER_IP/     ← web UI / REST (port 443)
wss://READER_IP/ws     ← tag events over the SAME TLS (port 443)
```

You do **not** create a new server certificate for WebSocket.  
You do **not** set `installedCertificateName` in the WEBSOCKET JSON.

---

## Two security layers (do not mix them up)

```text
Layer 1 — Encryption (wss)
  Reader presents its HTTPS server cert
  Traffic is encrypted

Layer 2 — Client check (optional)
  Only if verifyPeer = true
  Reader checks YOUR client certificate
```

| Mode | Layer 1 (`wss`) | Layer 2 (`verifyPeer`) | Client cert needed? |
|---|---|---|---|
| Lab default | Optional (`wss` or `ws`) | `false` | **No** |
| Mutual TLS | Must use `wss` | `true` | **Yes** (client only) |

With `verifyPeer: true` you create a **client** cert (+ key).  
You do **not** create a WebSocket **server** cert.

---

## Config files and Python scripts

| Reader config | `verifyPeer` | Python client |
|---|---|---|
| `config/01_data_websocket.json` | `false` | `ws_client_verify_peer_false.py` (or `ws_client.py`) |
| `config/02_data_websocket_verify_peer.json` | `true` | `ws_client_verify_peer_true.py` |

HTML dashboard works with **`01` / false** only. Browsers rarely send a client cert.

---

## What we will do

```text
Path 1 (recommended lab) — verifyPeer false
  Phase A — Clear old TCP/WebSocket (if needed)
  Phase B — PUT 01_data_websocket.json
  Phase C — Open HTML dashboard (ws or wss)
  Phase D — PUT /cloud/start → present tag
  Phase E — Optional Python (false script)

Path 2 (advanced) — verifyPeer true
  Phase F — Create CA + client cert (teach step by step)
  Phase G — Put client CA on reader
  Phase H — PUT 02 + run true Python script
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

## Phase B — Enable WebSocket on the reader (`verifyPeer: false`)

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
      │         └── verifyPeer     ← only security field for WEBSOCKET
      └── additionalOptions
           └── retention / batching
```

YAML example uses the same shape (`set_config_data_websocket` in `FXR90-rest-api.yaml`).

MQTT/HTTP fields like `installedCertificateName` or `authenticationType` appear in the shared schema — **ignore them for WEBSOCKET**.

---

## Phase C — HTML dashboard (recommended for false)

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

## Phase E — Python client (`verifyPeer: false`)

### E1. Install package

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\websocket-lab
py -3 -m pip install -r requirements.txt
```

### E2. Secure link (`wss`)

```powershell
py -3 ws_client_verify_peer_false.py --host 192.168.1.50
```

(`ws_client.py` is the same behaviour — no client cert.)

### E3. Plain link (`ws`)

```powershell
py -3 ws_client_verify_peer_false.py --host 192.168.1.50 --insecure
```

Then `PUT /cloud/start` and present a tag — events print in the terminal.

---

## Path 2 — `verifyPeer: true` (mutual TLS)

Use this only when you want the reader to demand a **client certificate**.

```text
YOUR PC                                      READER
───────                                      ──────
connect wss://READER/ws  ─────────────────►  presents HTTPS server cert
presents client.crt + key                    verifyPeer=true → checks your cert
                                             (must trust the CA that signed it)
```

| Create yourself? | Needed? |
|---|---|
| Client cert + key | **Yes** |
| New WebSocket server cert | **No** (reader HTTPS already exists) |
| CA that signed the client | **Yes** — copy onto reader |

Do **not** use the HTML dashboard for this path.

---

## Phase F — Create CA + client cert (teach step by step)

Use **Git Bash** (MINGW64). OpenSSL comes with Git for Windows.

### Important: Git Bash paths

Do **not** use Windows backslashes in `cd`:

| Wrong (Git Bash) | Right (Git Bash) |
|---|---|
| `cd C:\Users\Admin\Desktop\FXR-Series\websocket-lab` | `cd ~/Desktop/FXR-Series/websocket-lab` |
| | or `cd /c/Users/Admin/Desktop/FXR-Series/websocket-lab` |

Run **one command at a time**. Do not paste `cd ...\` and the next line together.

---

### F0. Go to the lab folder

```bash
cd ~/Desktop/FXR-Series/websocket-lab
```

Your prompt should show `.../websocket-lab`.

---

### F1. Make a `certs` folder

```bash
mkdir -p certs
cd certs
```

| Command | Meaning |
|---|---|
| `mkdir -p certs` | Create folder `certs` (OK if it already exists) |
| `cd certs` | Enter that folder |

**Why:** Keep all generated files under `websocket-lab/certs/`.

Prompt should show `.../websocket-lab/certs`.

---

### F2. Create the CA private key

```bash
openssl genrsa -out ca.key 2048
```

| Part | Meaning |
|---|---|
| `openssl genrsa` | Generate an RSA private key |
| `-out ca.key` | Save as `ca.key` |
| `2048` | Key size in bits |

| Before | After |
|---|---|
| (empty or partial folder) | `ca.key` exists |

**Remember:** `ca.key` is secret. Keep it on the PC. Do not put it on the reader.

---

### F3. Create the CA certificate

```bash
export MSYS_NO_PATHCONV=1

openssl req -x509 -new -nodes -key ca.key -sha256 -days 3650 -out ca.crt -subj "/C=IN/O=Zebra/CN=WebSocketClientCA"
```

| Part | Meaning |
|---|---|
| `openssl req -x509` | Make a real (self-signed) CA certificate |
| `-key ca.key` | Use the key from F2 |
| `-days 3650` | Valid ~10 years |
| `-out ca.crt` | Save as `ca.crt` |
| `-subj "..."` | Identity inside the cert |
| `export MSYS_NO_PATHCONV=1` | Stops Git Bash from rewriting `/C=IN/...` as a Windows path |

| Before | After |
|---|---|
| `ca.key` | `ca.key` + `ca.crt` |

This CA will **sign** your client certificate. The reader will trust clients signed by this CA.

---

### F4. Copy CA for the reader name

```bash
cp ca.crt client-root-ca.pem
```

| File | Role |
|---|---|
| `ca.crt` | CA certificate (same content) |
| `client-root-ca.pem` | Same CA — convenient name to copy onto the reader |

| Before | After |
|---|---|
| `ca.key`, `ca.crt` | also `client-root-ca.pem` |

---

### F5. Create the client private key (PC secret)

```bash
openssl genrsa -out client.key 2048
```

| Part | Meaning |
|---|---|
| `-out client.key` | PC private key for the WebSocket client |

**Remember:** This stays on the PC. Pass it as `--key` to the true script.

| Before | After |
|---|---|
| CA files | also `client.key` |

---

### F6. Create the client certificate request (CSR)

```bash
export MSYS_NO_PATHCONV=1

openssl req -new -key client.key -out client.csr -subj "/C=IN/O=Zebra/CN=websocket-client"
```

| Part | Meaning |
|---|---|
| `-key client.key` | Use client secret from F5 |
| `-out client.csr` | Certificate request (application form) |
| `CN=websocket-client` | Name of this PC client |

This is **not** the final certificate yet — only a request for the CA to sign.

| Before | After |
|---|---|
| `client.key` | `client.key` + `client.csr` |

---

### F7. CA signs the client certificate

```bash
openssl x509 -req -in client.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out client.crt -days 365 -sha256
```

| Part | Meaning |
|---|---|
| `-in client.csr` | Client request from F6 |
| `-CA ca.crt` / `-CAkey ca.key` | Stamp with your lab CA |
| `-out client.crt` | Final client certificate (ID card) |
| `-days 365` | Valid one year |

| Before | After |
|---|---|
| request only | `client.crt` |

No server certificate step here — WebSocket does not need one.

---

### F8. Check files

```bash
ls
openssl x509 -in client.crt -noout -subject
openssl x509 -in ca.crt -noout -subject
```

Expected files:

```text
websocket-lab/certs/
  ca.key                 ← CA secret (PC only)
  ca.crt                 ← CA certificate
  client-root-ca.pem     ← same as ca.crt (copy to reader)
  client.key             ← PC private key  → --key
  client.crt             ← PC certificate  → --cert
  client.csr             ← request (can keep)
  ca.srl                 ← serial file OpenSSL may create
```

---

## Phase G — Put the client CA on the reader

The reader must trust the CA that signed `client.crt`.

Copy `client-root-ca.pem` onto the reader, for example:

```text
/data/apps/client-root-ca.pem
```

Or install that CA through the reader certificate / CA install APIs (`PUT /cloud/certificates` or `PUT /cloud/caCertificates/...` — same idea as secure TCP).

**Why:** With `verifyPeer: true`, the reader checks: “Was this client cert signed by a CA I trust?”

How WebSocket picks trust (important):

| Question | Answer for WEBSOCKET |
|---|---|
| Does cloudConfig name which installed cert to use? | **No** — only `verifyPeer` |
| Which server cert does `wss` use? | Reader HTTPS cert on port 443 |
| Which client cert is used? | The one **your PC sends** (`--cert` / `--key`) |
| How does the reader trust that client? | Via the **CA** you installed (Phase G) |

Installing many named certs for MQTT/AWS does **not** select a WebSocket cert. Those names are for other connection types.

---

## Phase H — Apply true config + run Python

### H1. Apply config

```text
PUT https://<READER_IP>/cloud/cloudConfig
Body = config/02_data_websocket_verify_peer.json
```

That sets `"verifyPeer": true`.

### H2. Run the true client (PowerShell is fine here)

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\websocket-lab
py -3 -m pip install -r requirements.txt
py -3 ws_client_verify_peer_true.py --host <READER_IP> --cert certs\client.crt --key certs\client.key
```

Always `wss` — this script does not use plain `ws://`.

### H3. Start inventory

```text
PUT https://<READER_IP>/cloud/start
```

Present a tag → JSON prints in the terminal.

---

## Compared to mqtt-tls-lab / tcp-lab

| Lab | TLS server | You create lab CA? | See events in |
|---|---|---|---|
| `mqtt-tls-lab` | Python broker | Yes | listener / fake reader |
| `tcp-lab` | Reader TCP | Yes (secure path) | `tcp_viewer` / `tls_viewer` |
| `websocket-lab` (`01` false) | Reader WS | No (reader HTTPS for `wss`) | HTML dashboard / false script |
| `websocket-lab` (`02` true) | Reader WS | Yes — **client** CA + client cert | true script only |

---

## Troubleshooting

| Problem | Check |
|---|---|
| `cd C:\Users\...` fails in Git Bash | Use `cd ~/Desktop/FXR-Series/websocket-lab` or `/c/Users/...` |
| `cd: too many arguments` | You joined two lines (e.g. `cd folder\` + next command). Run one command per line |
| Connect fails on `wss` | Accept cert at `https://READER_IP/`, or use `ws` (false path only) |
| Connection refused | Phase B / H applied? Same network? |
| Connected but no tags | `PUT /cloud/start`? Antenna / tag in range? |
| Conflict / 422 | Clear data connections; only one WEBSOCKET or tcpip-server |
| `verifyPeer: true` handshake fails | Client CA on reader? Correct `--cert` / `--key`? Using `wss`? |
| Browser fails with `verifyPeer: true` | Expected — use Python true script instead |
| Raw TCP tools fail | Telnet / ncat cannot do WebSocket handshake — use browser or Python |

---

## Worksheet

```text
Path 1 (false)
  Cleared old TCP (if any): yes / no
  PUT 01_data_websocket.json OK: yes / no
  Dashboard opened: yes / no
  Scheme used: ws / wss
  Connected: yes / no
  PUT /cloud/start OK: yes / no
  Tag events in HTML: yes / no

Path 2 (true)
  Created certs/ (F1–F8): yes / no
  client-root-ca.pem on reader: yes / no
  PUT 02_data_websocket_verify_peer.json OK: yes / no
  true script connected: yes / no
  Tag events in terminal: yes / no
```

---

## Related

| Resource | Path |
|---|---|
| TCP lab (cert teaching style) | [`../tcp-lab/README.md`](../tcp-lab/README.md) |
| MQTT TLS lab | [`../mqtt-tls-lab/README.md`](../mqtt-tls-lab/README.md) |
| Earlier system-test how-to | [`../examples/system_testing/PUT_cloud_cloudConfig/02_connection_types/WEBSOCKET_HOW_TO_USE.md`](../examples/system_testing/PUT_cloud_cloudConfig/02_connection_types/WEBSOCKET_HOW_TO_USE.md) |
| OpenAPI schema | [`../FXR90-rest-api.yaml`](../FXR90-rest-api.yaml) |
