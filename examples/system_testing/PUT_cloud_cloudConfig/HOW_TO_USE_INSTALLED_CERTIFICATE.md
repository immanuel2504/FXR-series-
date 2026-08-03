# How to use an already-installed certificate (secure MQTT)

Standalone guide for `PUT /cloud/cloudConfig` when the client certificate is **already on the reader**.

Reference the cert by **name**, not by key/crt file paths.

---

## Two ways to do TLS

| Way | When | security fields |
|---|---|---|
| **A. Files on disk** | PEM/KEY on reader paths | `privateKeyFileLocation`, `publicKeyFileLocation` |
| **B. Already installed** | Listed in `GET /cloud/certificates` | `installedCertificateName`, `installedCertificateType` |

This file is **B** only.

### Example JSON files (`01_channels/`)

| File | Plane |
|---|---|
| `01_channels/11_data_event_mqtt_tls_installed_cert.json` | data.event |
| `01_channels/12_control_commandResponse_mqtt_tls_installed_cert.json` | control |
| `01_channels/13_management_event_mqtt_tls_installed_cert.json` | management.event |
| `01_channels/14_management_commandResponse_mqtt_tls_installed_cert.json` | management.commandResponse |

File-path TLS (way A): `01_channels/07`–`10`.

---

## Step 1 — Install the certificate (once)

If not installed yet:

1. Host your device `.pfx` where the **reader** can download it.
2. `PUT /cloud/certificates`:

```json
{
  "name": "DOCK01_CLIENT",
  "type": "client",
  "url": "https://files.example.com/certs/dock01-client.pfx",
  "authenticationType": "NONE",
  "pfxPassword": "YOUR_PFX_PASSWORD"
}
```

More install bodies: `../PUT_cloud_certificates/01_install/`

Install broker CA if needed:

`PUT /cloud/caCertificates/{caname}`  
→ `../PUT_cloud_certificates/04_ca_install/`

---

## Step 2 — Confirm it is installed

`GET /cloud/certificates`

| Field | Example | Put in cloudConfig as |
|---|---|---|
| `name` | `DOCK01_CLIENT` | `installedCertificateName` |
| `type` | `client` | `installedCertificateType` |
| `validityEnd` | future date | must not be expired |

Also: `GET /cloud/caCertificates`

---

## Step 3 — Edit a channel example

Open one of `01_channels/11`–`14`. Change:

1. Broker — `endpoint.hostName` (`8883` / `ssl`)
2. Topics / `clientId`
3. `installedCertificateName` / `installedCertificateType` — exact match from Step 2
4. `CACertificateFileLocation` — CA trust path

```json
"security": {
  "CACertificateFileLocation": "/data/certs/ca.pem",
  "installedCertificateName": "DOCK01_CLIENT",
  "installedCertificateType": "client",
  "keyAlgorithm": "RS256",
  "keyFormat": "PEM",
  "verifyHostName": true,
  "verifyPeer": true
}
```

Do **not** set `privateKeyFileLocation` / `publicKeyFileLocation` for this path.

---

## Step 4 — Apply

`PUT /cloud/cloudConfig` with the edited JSON.

Expect 200 / empty success. Other planes stay unchanged.

---

## Step 5 — Verify

1. Connection status (reader / cloud tools)
2. Data: `PUT /cloud/start` → tag → broker topic
3. Control: command on subscribe topic → response on publish topic

---

## Full order (Dock 1)

```text
1. PUT /cloud/certificates          → install client PFX (name DOCK01_CLIENT)
2. PUT /cloud/caCertificates/...    → install broker CA (if needed)
3. GET /cloud/certificates          → confirm name + type
4. Edit 01_channels/11–14          → host, topics, installedCertificateName
5. PUT /cloud/cloudConfig           → one plane at a time
6. PUT /cloud/start                 → test
```

---

## Common mistakes

| Mistake | Fix |
|---|---|
| Wrong cert name | Copy exact `name` from `GET /cloud/certificates` |
| Wrong `type` | Must match installed `client` / `server` / `app` |
| Still using key/crt paths | For installed certs, use name/type only |
| Expired cert | Refresh/re-install, then retry |
| Still `tcp` / `1883` | Use `ssl` + `8883` |
| CA not trusted | Install CA / fix `CACertificateFileLocation` |

---

## When to use file paths instead

Use `01_channels/07`–`10` when certs are loose PEM files under `/data/certs/` and **not** in the installed store.

---

## Related

| Path | Purpose |
|---|---|
| `01_channels/SCENARIOS.md` | Channel stories |
| `../PUT_cloud_certificates/` | Install / CA APIs |
| `../PUT_cloud_certificates/HOW_TO_AWS_AZURE.md` | AWS / Azure |
| `02_connection_types/07_data_mqtt_tls.json` | Data TLS with file paths |
