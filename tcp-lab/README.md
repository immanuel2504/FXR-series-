# TCP TLS Lab — steps (same style as mqtt-tls-lab)

Lab folder: `FXR-Series/tcp-lab`  
Certs folder: `FXR-Series/tcp-lab/certs`  
CA company: **Zebra**

---

## How this differs from MQTT TLS

| | MQTT (`mqtt-tls-lab`) | TCP (`tcp-lab`) |
|---|---|---|
| TLS **server** | Broker (Python) | **Reader** (`tcpip-server`) |
| TLS **client** | Fake reader / listener | **Your PC** (`tls_client.py`) |
| Who presents `server.crt` | Broker | Reader |
| Who presents `client.crt` | Fake reader | Your PC |
| SAN address | Broker IP / `127.0.0.1` | **Reader IP** |
| Port | `8883` | `tcpipport` (lab: `8081`) |

```text
PC (TLS client)  ──→  Reader:8081 (TLS server)  ──→  tag JSON
```

**Zebra rule:** for Secure TCP, the **Root CA of the tcpip client** must be imported into the reader when `verifyPeer: true`.

---

## Terminal tips (Windows)

| Shell | How to enter certs folder |
|---|---|
| **Git Bash** | `cd tcp-lab/certs` |
| **PowerShell** | `cd .\tcp-lab\certs` |

Do not mix path styles.

Before OpenSSL `-subj "/C=..."` in Git Bash, run once:

```bash
export MSYS_NO_PATHCONV=1
```

That command stops Git Bash from rewriting `/C=IN/...` into a wrong Windows path.

---

## What we will do

```text
Phase A — Create Zebra CA
Phase B — Create reader SERVER certificate (SAN = reader IP)
Phase C — Create PC CLIENT certificate
Phase D — Copy files onto reader + PUT cloudConfig
Phase E — Run TLS client on PC + start inventory
```

---

## Phase A — Create CA

### 1. Go to the certs folder

```bash
cd tcp-lab/certs
```

That command moves you into the folder where certificate files are created.

---

### 2. Create CA private key

```bash
openssl genrsa -out ca.key 2048
```

That command creates the **CA private key** (secret) and saves it as `ca.key`.

| Part | What it does |
|---|---|
| `openssl` | the OpenSSL tool |
| `genrsa` | generate an RSA private key |
| `-out ca.key` | write the key into file `ca.key` |
| `2048` | key size in bits |

| Before | After |
|---|---|
| (no CA key) | `ca.key` exists |

**Remember:** `ca.key` is only the secret. It is not the CA certificate yet.

---

### 3. Create CA certificate

```bash
export MSYS_NO_PATHCONV=1

openssl req -x509 -new -nodes -key ca.key -sha256 -days 3650 -out ca.crt -subj "/C=IN/O=Zebra/CN=ZebraRootCA"
```

That command creates your **Zebra CA certificate** from the key you already have.

| Part | What it does |
|---|---|
| `openssl req` | certificate command |
| `-x509` | make a real certificate (self-signed CA) |
| `-new` | create a new one |
| `-nodes` | no password on the key |
| `-key ca.key` | use the CA secret from step 2 |
| `-sha256` | hashing / signing algorithm |
| `-days 3650` | valid for about 10 years |
| `-out ca.crt` | save the certificate as `ca.crt` |
| `-subj "..."` | write identity inside the certificate |

Inside `-subj`:

| Part | Meaning | Can I change it? |
|---|---|---|
| `C=IN` | Country = India | Yes |
| `O=Zebra` | Organization / company = Zebra | Yes |
| `CN=ZebraRootCA` | Name of this CA | Yes |

| Before | After |
|---|---|
| only `ca.key` | `ca.key` + `ca.crt` |

---

### 4. Copy as `ca.pem` (and client Root CA name for the reader)

```bash
cp ca.crt ca.pem
cp ca.crt client-root-ca.pem
```

| Point | Meaning |
|---|---|
| Same content | `ca.pem` and `client-root-ca.pem` match `ca.crt` |
| Why `ca.pem`? | PC TLS client trusts the reader with this name |
| Why `client-root-ca.pem`? | Reader config path uses this name (`02` JSON) — Zebra: import **client** Root CA |

Because one Zebra CA signed both server and client, the same CA file is both:

- CA the **PC** uses to trust the reader, and  
- Root CA of the **tcpip client** that the **reader** must import

| Before | After |
|---|---|
| `ca.key`, `ca.crt` | also `ca.pem`, `client-root-ca.pem` |

---

## Files after Phase A

```text
certs/
  ca.key              ← CA private key (secret)
  ca.crt              ← Zebra CA certificate (public)
  ca.pem              ← same as ca.crt (PC trust)
  client-root-ca.pem  ← same as ca.crt (copy onto reader)
```

Check:

```bash
ls
openssl x509 -in ca.crt -noout -subject
```

Expected:

```text
subject=C=IN, O=Zebra, CN=ZebraRootCA
```

---

## Phase B — Reader server certificate

On TCP, the **reader** is the TLS server. So `server.crt` / `server.key` go **on the reader**.

### B1. Create server private key

```bash
openssl genrsa -out server.key 2048
```

That command creates the **reader server private key** and saves it as `server.key`.

| Part | What it does |
|---|---|
| `genrsa` | generate an RSA private key |
| `-out server.key` | save as `server.key` |
| `2048` | key size |

| Before | After |
|---|---|
| CA files only | also `server.key` |

**Remember:** this secret stays with the reader. It is not the server certificate yet.

---

### B2. Create server certificate request (CSR)

```bash
export MSYS_NO_PATHCONV=1

openssl req -new -key server.key -out server.csr -subj "/C=IN/O=Zebra/CN=fxr-tcp-server"
```

That command creates a **certificate request** for the reader. It is an application form, not the final certificate yet.

| Part | What it does |
|---|---|
| `-new` | create a new request |
| `-key server.key` | use the server secret from B1 |
| `-out server.csr` | save request as `server.csr` |
| `CN=fxr-tcp-server` | name claimed for the reader TLS server |

| Before | After |
|---|---|
| `server.key` | `server.key` + `server.csr` |

---

### B3. Write reader address into SAN

SAN = **reader address** (the IP your PC uses to reach the reader). Not the PC.

#### Example reader IP

Replace `192.168.1.50` with your real reader IP:

```bash
cat > san.ext << 'EOF'
subjectAltName=IP:192.168.1.50
EOF
```

| Value | Meaning |
|---|---|
| `IP:192.168.1.50` | reader at that address |

PC connects to: `192.168.1.50:8081`

If you also want a DNS name:

```bash
cat > san.ext << 'EOF'
subjectAltName=IP:192.168.1.50,DNS:fxr90.local
EOF
```

| Before | After |
|---|---|
| no `san.ext` | `san.ext` exists |

---

### B4. CA signs server certificate

```bash
export MSYS_NO_PATHCONV=1

openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out server.crt -days 365 -sha256 -extfile san.ext
```

That command uses the Zebra CA to stamp the reader request and create `server.crt` (reader ID card), including the reader address from `san.ext`.

| Part | What it does |
|---|---|
| `-in server.csr` | server request |
| `-CA ca.crt` / `-CAkey ca.key` | stamp with Zebra CA |
| `-extfile san.ext` | put reader address into the cert |
| `-out server.crt` | create server certificate |
| `-CAcreateserial` | also creates `ca.srl` (serial number tracking) |

| Before | After |
|---|---|
| request only | `server.crt` (+ `ca.srl`) |

### Phase B result

```text
server.key  ← reader private key (secret)
server.crt  ← reader certificate (ID card, signed by Zebra)
server.csr  ← request form (can keep; not needed to run)
san.ext     ← SAN input used when signing
```

Check:

```bash
openssl x509 -in server.crt -noout -subject -ext subjectAltName
```

---

## Phase C — PC / tcpip-client certificate

On TCP, your **PC** is the TLS client. So `client.crt` / `client.key` stay on the PC (for `tls_client.py`).

### C1. Create client private key

```bash
openssl genrsa -out client.key 2048
```

That command creates the **PC client private key** and saves it as `client.key`.

| Part | What it does |
|---|---|
| `genrsa` | generate an RSA private key |
| `-out client.key` | save as `client.key` |
| `2048` | key size |

| Before | After |
|---|---|
| server + CA files | also `client.key` |

**Remember:** this is the tcpip-client secret. Not the reader server key.

---

### C2. Create client certificate request (CSR)

```bash
export MSYS_NO_PATHCONV=1

openssl req -new -key client.key -out client.csr -subj "/C=IN/O=Zebra/CN=tcpip-client"
```

That command creates a **certificate request** for the PC client. It is an application form, not the final certificate yet.

| Part | What it does |
|---|---|
| `-key client.key` | use client secret from C1 |
| `-out client.csr` | save request as `client.csr` |
| `CN=tcpip-client` | name of this PC client |

No SAN file here — SAN was for the **reader address**. Client cert does not need that.

| Before | After |
|---|---|
| `client.key` | `client.key` + `client.csr` |

---

### C3. CA signs client certificate

```bash
openssl x509 -req -in client.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out client.crt -days 365 -sha256
```

That command uses the Zebra CA to stamp the PC-client request and create `client.crt` (client ID card).

| Part | What it does |
|---|---|
| `-in client.csr` | client request |
| `-CA ca.crt` / `-CAkey ca.key` | stamp with Zebra CA |
| `-out client.crt` | create client certificate |

No `-extfile san.ext` here — SAN was only for the reader address.

| Before | After |
|---|---|
| request only | `client.crt` |

### Phase C result

```text
client.key  ← PC private key (secret)
client.crt  ← PC certificate (ID card, signed by Zebra)
client.csr  ← request form (can keep)
```

### All important cert files now

```text
CA:      ca.key  ca.crt  ca.pem  client-root-ca.pem
Reader:  server.key  server.crt
PC:      client.key  client.crt
```

---

## Phase D — Put certs on reader + cloudConfig

### D1. Copy these three files onto the reader

| Local file | Path on reader (matches `02` JSON) |
|---|---|
| `server.crt` | `/data/certs/server.crt` |
| `server.key` | `/data/certs/server.key` |
| `client-root-ca.pem` | `/data/certs/client-root-ca.pem` |

How you copy (SCP, Web UI, USB, etc.) depends on your lab setup. Paths must match the JSON.

### D2. Edit SAN / paths if needed

- If reader IP changed → recreate Phase B with new `san.ext`
- If you use other paths → edit `config/02_data_tcpip_server_secure_files.json`

### D3. Apply secure cloudConfig (file paths — option 02)

```text
PUT https://<READER_IP>/cloud/cloudConfig
Body = config/02_data_tcpip_server_secure_files.json
```

That JSON uses:

| Field | File meaning |
|---|---|
| `publicKeyFileLocation` | reader **server** cert (`server.crt`) |
| `privateKeyFileLocation` | reader **server** key (`server.key`) |
| `CACertificateFileLocation` | **client** Root CA (`client-root-ca.pem`) |
| `verifyPeer` | `true` → reader checks PC client cert |

### D4. Optional: installed-cert form (option 03)

If you install a server PFX via `PUT /cloud/certificates` instead of file paths:

```text
GET  https://<READER_IP>/cloud/certificates
PUT  https://<READER_IP>/cloud/cloudConfig
Body = config/03_data_tcpip_server_secure_installed.json
```

`03` uses `installedCertificateName` / `installedCertificateType` and has `verifyPeer: false` (PC need not present a client cert). For mutual TLS with installed server cert, still import client Root CA and set `verifyPeer: true`.

### D5. Plain TCP first (optional warmup)

If secure fails, prove non-TLS first:

```text
PUT Body = config/01_data_tcpip_server.json
```

Then connect a plain TCP client to `READER_IP:8081`.

---

## Phase E — See tag output (HTML or console)

Use **plain** viewers with `01` (`enableSecurity: false`).  
Use **TLS** viewers with `02` / `03` (`enableSecurity: true`).

| Mode | Config | HTML | Console |
|---|---|---|---|
| Plain (no TLS) | `01_data_tcpip_server.json` | `tcp_viewer.py` | `tcp_client.py` |
| Secure TLS | `02` or `03` | `tls_viewer.py` | `tls_client.py` |

Replace `192.168.1.50` with your reader IP below.

---

### E1. Plain TCP — HTML viewer (no certs)

First apply plain config:

```text
PUT https://<READER_IP>/cloud/cloudConfig
Body = config/01_data_tcpip_server.json
```

Then:

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\tcp-lab
py -3 tcp_viewer.py --host 192.168.1.50 --port 8081
```

Opens `http://127.0.0.1:8089/` and shows live tag JSON (no TLS, no cert files).

Console only:

```powershell
py -3 tcp_client.py --host 192.168.1.50 --port 8081
```

---

### E2. Secure TLS — HTML viewer

Needs Phase A–D certs on reader + PC. Apply `02` or `03` first.

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\tcp-lab
py -3 tls_viewer.py --host 192.168.1.50 --port 8081
```

Opens `http://127.0.0.1:8090/`.

| File | Role |
|---|---|
| `certs/ca.pem` | trust Zebra CA (check reader server cert) |
| `certs/client.crt` / `client.key` | PC identity (when `verifyPeer: true`) |

If using option `03` with `verifyPeer: false`:

```powershell
py -3 tls_viewer.py --host 192.168.1.50 --port 8081 --no-client-cert
```

Console only:

```powershell
py -3 tls_client.py --host 192.168.1.50 --port 8081
```

Optional flags (both viewers):

| Flag | Meaning |
|---|---|
| `--http-port …` | local HTML port (`8089` plain / `8090` TLS default) |
| `--no-browser` | do not auto-open browser |

---

### E3. Start the reader cloud / inventory

```text
PUT https://<READER_IP>/cloud/start
```

Present a tag → events appear on the HTML page (or in the console).

Stop with `Ctrl+C` in the PowerShell window.---

## Config files (from YAML schema)

| File | Mode | `enableSecurity` |
|---|---|---|
| `config/01_data_tcpip_server.json` | Plain TCP | `false` |
| `config/02_data_tcpip_server_secure_files.json` | File paths | `true` |
| `config/03_data_tcpip_server_secure_installed.json` | Installed cert | `true` |

### Schema tree (data TCP)

```text
endpointConfig
 └── data.event.connections[]
      ├── name, description
      ├── type: "tcpip-server"
      ├── options
      │    ├── enableSecurity          (boolean)
      │    ├── tcpipport               (string)  required for tcpip-server
      │    └── security                (object, when TLS)
      │         ├── CACertificateFileLocation
      │         ├── privateKeyFileLocation
      │         ├── publicKeyFileLocation
      │         ├── installedCertificateName
      │         ├── installedCertificateType
      │         ├── keyAlgorithm
      │         ├── keyFormat
      │         ├── verifyPeer
      │         └── verifyHostName
      └── additionalOptions
           └── retention / batching
```

`*FileContent` is **not** in cloudConfig `security` in `FXR90-rest-api.yaml` — do not use inline PEM for this lab.

Only one `tcpip-server` or `WEBSOCKET` data connection at a time (per API description).

---

## Trust directions (cheat sheet)

| Direction | Who needs which file |
|---|---|
| PC trusts reader | PC loads `ca.pem` |
| Reader trusts PC | Reader loads `client-root-ca.pem` (= same Zebra CA) + `verifyPeer: true` |
| Reader proves identity | Reader has `server.crt` + `server.key` |
| PC proves identity | PC has `client.crt` + `client.key` |

---

## Troubleshooting

| Problem | Check |
|---|---|
| Handshake fails | Reader IP in SAN matches `--host`; paths on reader exist; `ca.pem` on PC |
| Reader rejects client | `client-root-ca.pem` on reader; client cert signed by that CA; `verifyPeer: true` |
| Connection refused | cloudConfig applied; port `8081`; only one tcpip-server |
| Works plain, fails secure | Client must use TLS (`tls_client.py`), not raw TCP |
| Wrong installed cert | `GET /cloud/certificates` name/type must match JSON |

---

## Worksheet

```text
CA subject (ZebraRootCA): yes / no
SAN reader IP: ____________________
server.crt / server.key on reader: yes / no
client-root-ca.pem on reader: yes / no
PUT 02 (or 03) cloudConfig OK: yes / no
tls_client.py TLS connected: yes / no
Tag events over TLS: yes / no
```

---

## Related

| Resource | Path |
|---|---|
| WebSocket lab (browser, no TCP bridge) | [`../websocket-lab/README.md`](../websocket-lab/README.md) |
| MQTT TLS lab (same OpenSSL style) | [`../mqtt-tls-lab/README.md`](../mqtt-tls-lab/README.md) |
| Plain / secure TCP system tests | [`../examples/system_testing/TCP_simple_setup/`](../examples/system_testing/TCP_simple_setup/) |
| OpenAPI schema | [`../FXR90-rest-api.yaml`](../FXR90-rest-api.yaml) |
