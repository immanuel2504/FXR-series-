# TCP secure setup (TLS)

Do this **after** nonsecure TCP works: [`SIMPLE_TCP_SETUP.md`](./SIMPLE_TCP_SETUP.md).

Official Zebra guide: [Import Certificates and Generate Endpoint Configuration for TCPIP secure mode](https://zebradevs.github.io/rfid-ziotc-docs/other_cloud_support/TCPIP/RM.html#import-certificates-and-generate-endpoint-configuration-for-tcpip-secure-mode).

REST schema fields (`tcpipSecurity.v1`): `verifyPeer`, `CACertificateFileLocation`, `installedCertificateName`, `installedCertificateType`, `useLocalCerts`.

---

## What “secure TCP” means here

Same as nonsecure (`tcpip-server`, your PC connects to the reader), but with **TLS**:

```text
YOUR PC (TLS client)                 READER (TLS server)
────────────────────                 ───────────────────
connect to READER_IP:8081  ───────→  tcpip-server + enableSecurity
trust reader via CA                  presents server certificate
may present client cert              may verify client (needs client Root CA)
```

**Zebra:** for Secure TCP, the **Root CA of the tcpip client** must be imported into the reader when the reader verifies the peer (`verifyPeer: true`). That CA is what signed the **PC/client** certificate — not the reader’s own server CA.
---

## Three ways to get certs on the reader (Zebra)

| Method | What you do |
|---|---|
| **1 — File copy (simple)** | Copy CA (and related files) onto reader under `/data/apps/` (Zebra docs also show `/apps/`) |
| **2 — Certificate page / install API** | Build PFX → install via Web UI or `PUT /cloud/certificates` |
| **3 — Inline in endpoint JSON** | Paste PEM contents into endpoint config (RM style; use when your firmware/API supports content fields) |

For this REST pack, use **Method 1 + 2** with `useLocalCerts: true` (see config below).

---

## Steps (recommended lab path)

### 0) Finish nonsecure first

Confirm tags flow with [`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json).  
If plain TCP fails, fix that before TLS.

### 1) Prepare certificates

You need:

| Piece | Role |
|---|---|
| **Server certificate** on reader | What the reader presents over TLS (often type `server`) |
| **Client Root CA** on reader | Root CA that signed the **tcpip client** cert — import when `verifyPeer: true` |
| **Reader CA / server cert** on PC | So the PC client trusts the reader |

**Easiest lab options**

- **A.** Server-only trust (PC verifies reader; reader does not verify client): installed `server` cert; `verifyPeer: false`; PC trusts reader cert/CA
- **B.** Mutual TLS: install server cert on reader **and** put **client Root CA** at e.g. `/data/apps/client-root-ca.pem` with `verifyPeer: true`

Copy client Root CA example (reader side):

```text
/data/apps/client-root-ca.pem
```
### 2) Confirm installed cert name (if using Method 2 / installed cert)

```text
GET https://<READER_IP>/cloud/certificates
```

Note exact `name` and `type` (example: `Server` / `server`).

### 3) Edit secure cloudConfig

Open [`config/02_data_tcpip_server_secure.json`](./config/02_data_tcpip_server_secure.json):

```json
"options": {
  "enableSecurity": true,
  "tcpipport": "8081",
  "security": {
    "verifyPeer": true,
    "CACertificateFileLocation": "/data/apps/tcp-ca.pem",
    "installedCertificateName": "Server",
    "installedCertificateType": "server",
    "useLocalCerts": true
  }
}
```

| Field | Set to |
|---|---|
| `enableSecurity` | `true` |
| `tcpipport` | same port you use (e.g. `8081`) |
| `CACertificateFileLocation` | real path of CA on reader |
| `installedCertificateName` | exact name from `GET /cloud/certificates` (or `Server`) |
| `installedCertificateType` | `server` (usual for tcpip-server) |
| `useLocalCerts` | `true` when cert/CA are on the reader |
| `verifyPeer` | `true` for strict; try `false` only if lab TLS handshake fails |

### 4) Apply config

```text
PUT https://<READER_IP>/cloud/cloudConfig
Body = config/02_data_tcpip_server_secure.json
```

### 5) Connect with a **TLS** client (not plain TCP)

Plain `tcp_client_test.py` / `run_tcp_client.ps1` is **nonsecure only**.

For secure you need a TLS client that:

1. Connects to `READER_IP:8081` with TLS  
2. Trusts the reader’s server cert (via your CA / trust store)  
3. Prints received tag JSON  

Example idea (Python `ssl`): wrap the socket with `ssl.create_default_context()` and load your CA file before connect.

Then:

```text
PUT https://<READER_IP>/cloud/start
```

Present a tag → events should appear on the TLS client.

---

## End-to-end order

```text
1. Nonsecure TCP works
2. Server cert on reader; if verifyPeer: put CLIENT Root CA on reader
3. Know server cert name (Server or installed name)
4. PUT secure cloudConfig
5. Connect TLS client (PC trusts reader; client may present its cert)
6. PUT /cloud/start → present tag
```
---

## Troubleshooting

| Problem | Check |
|---|---|
| Handshake fails | Client Root CA on reader (if `verifyPeer`), server cert name/type, PC trusts reader cert |
| Connection refused | cloudConfig applied, port correct, only one tcpip-server |
| Works nonsecure, fails secure | Client still using plain TCP — must use TLS |
| Wrong cert | `GET /cloud/certificates` name/type must match JSON exactly |

---

## Worksheet

```text
Nonsecure TCP OK: yes / no
Client Root CA on reader (if verifyPeer): /data/apps/____________________
installedCertificateName: ____________________
installedCertificateType: server / client / app
PUT secure cloudConfig OK: yes / no
TLS client connected: yes / no
Tag events over TLS: yes / no
```
---

## Related

| Resource | Path |
|---|---|
| Nonsecure guide | [`SIMPLE_TCP_SETUP.md`](./SIMPLE_TCP_SETUP.md) |
| Secure REST config (Method-1/2) | [`config/02_data_tcpip_server_secure.json`](./config/02_data_tcpip_server_secure.json) |
| Zebra RM JSON explained (Method-1/2/3) | [`ZEBRA_RM_TCPIP_SECURE.md`](./ZEBRA_RM_TCPIP_SECURE.md) |
| Zebra RM Method-1/2 sample | [`config/zebra_rm/01_tcpip_secure_method1_or_2.json`](./config/zebra_rm/01_tcpip_secure_method1_or_2.json) |
| Zebra RM Method-3 sample | [`config/zebra_rm/02_tcpip_secure_method3_inline.json`](./config/zebra_rm/02_tcpip_secure_method3_inline.json) |
| Zebra secure TCP | [RM TCPIP secure](https://zebradevs.github.io/rfid-ziotc-docs/other_cloud_support/TCPIP/RM.html#import-certificates-and-generate-endpoint-configuration-for-tcpip-secure-mode) |
