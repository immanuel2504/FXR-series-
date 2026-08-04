# Zebra RM TCPIP secure JSON — what it means

Source: [Configure device using RM Interface — TCP/IP secure](https://zebradevs.github.io/rfid-ziotc-docs/other_cloud_support/TCPIP/RM.html#import-certificates-and-generate-endpoint-configuration-for-tcpip-secure-mode).

Zebra shows **two** secure endpoint JSON shapes. Both are for **Reader Manager / Postman “ADD endpoint (TCPIP)”**, not the same wrapper as `PUT /cloud/cloudConfig`.

---

## Before the JSON — import certs

| Method | Action |
|---|---|
| **Method-1** | SCP certs + CA into a folder on the reader (docs: under `/apps/`) |
| **Method-2** | Make PFX → import on reader certificate page (or `PUT /cloud/certificates`) |
| **Method-3** | No files on disk — paste PEM **content** into the endpoint JSON |

Then build the matching endpoint JSON below.

---

## Method-1 / Method-2 JSON (certs already on reader)

File: [`config/zebra_rm/01_tcpip_secure_method1_or_2.json`](./config/zebra_rm/01_tcpip_secure_method1_or_2.json)

| Field | Meaning |
|---|---|
| `type: TCPIP-SERVER` | Reader listens for TCP/TLS clients |
| `tcpipport` | Listen port (e.g. `8081`) |
| `enableSecurity: true` | Use TLS |
| `CACertificatePath` | Path to CA file already on reader (edit `/apps/mycert.pem`) |
| `installedCertificateName` / `Type` | Installed cert to present (often `Server` / `server`) |
| `useLocalCerts: true` | Use files / installed cert on reader |
| `verifyServerCertificate` | Verify certs during TLS |
| `additional` keepAlive* | TCP keepalive |
| `additionalConfig` batching/retention | Tag buffer / report tuning |

**Edit before use**

1. `tcpipport` if not `8081`
2. `CACertificatePath` → real CA path on your reader  
3. `installedCertificateName` / `installedCertificateType` → match `GET /cloud/certificates`  
4. Keepalive / retention if your site needs different values  

**Use in Zebra RM flow:** paste into Postman **ADD endpoint (TCPIP)**, then **UPDATE endpoint mapping** for data.

**Use in this REST pack:** prefer [`config/02_data_tcpip_server_secure.json`](./config/02_data_tcpip_server_secure.json) with `PUT /cloud/cloudConfig` (same idea, cloudConfig wrapper).

---

## Method-3 JSON (inline PEM — no local cert files)

File: [`config/zebra_rm/02_tcpip_secure_method3_inline.json`](./config/zebra_rm/02_tcpip_secure_method3_inline.json)

| Field | Replace with |
|---|---|
| `{certificateContent}` | Device/server **public certificate** PEM |
| `{privateKeyContent}` | Matching **private key** PEM |
| `{CACertificateContent}` | **Root CA** PEM |
| `useLocalCerts` | `false` (content is in the JSON) |

**Newline rule (Zebra):** in the JSON string, use `\r\n` for line breaks inside PEM (not raw newlines / not only `\n`).

Example idea:

```text
-----BEGIN CERTIFICATE-----\r\nMIIB...\r\n-----END CERTIFICATE-----\r\n
```

**Use in Zebra RM flow:** same ADD endpoint + mapping APIs after you paste real PEM content.

---

## RM JSON vs our REST `cloudConfig`

| Zebra RM field | REST `PUT /cloud/cloudConfig` (this pack) |
|---|---|
| top-level `name` / `type` / `configuration` | inside `endpointConfig.data.event.connections[]` |
| `type: TCPIP-SERVER` | `type: tcpip-server` |
| `configuration.tcpipport` | `options.tcpipport` |
| `configuration.enableSecurity` | `options.enableSecurity` |
| `security.certificates.CACertificatePath` | `options.security.CACertificateFileLocation` |
| `installedCertificateName` / `Type` | same names under `options.security` |
| `useLocalCerts` | `options.security.useLocalCerts` |
| `verifyServerCertificate` | schema uses `verifyPeer` |
| Method-3 `*Content` fields | RM Postman style; use Method-1/2 REST sample unless your firmware accepts content fields on cloudConfig |

---

## What to do (pick one path)

### A) Zebra Postman RM (exactly the docs)

1. Import certs (Method-1, 2, or 3)  
2. Edit `config/zebra_rm/01_...` or `02_...`  
3. Login → **ADD endpoint (TCPIP)** with that JSON  
4. **UPDATE endpoint mapping** (data → this endpoint name)  
5. Enroll / connect / verify (`isConnectedToCloud`)

### B) This repo REST pack (recommended here)

1. Import certs Method-1 or 2 (`/data/apps/...` + installed `Server`)  
2. Edit [`config/02_data_tcpip_server_secure.json`](./config/02_data_tcpip_server_secure.json)  
3. `PUT /cloud/cloudConfig`  
4. TLS client → `PUT /cloud/start` → present tag  

Steps: [`SIMPLE_TCP_SECURE_SETUP.md`](./SIMPLE_TCP_SECURE_SETUP.md)

---

## Quick map

```text
Method-1 SCP files     ─┐
Method-2 PFX install   ─┼─→ useLocalCerts: true  → zebra_rm/01_...  or  config/02_...
Method-3 paste PEM     ───→ useLocalCerts: false → zebra_rm/02_... (fill *Content)
```
