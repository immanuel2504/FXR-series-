# How to install a certificate and configure the endpoint

End-to-end: put a cert on the reader → point `cloudConfig` at your secure broker → verify.

```text
Install cert  →  Verify store  →  Update endpoint (cloudConfig)  →  Start / test
```

---

## What you need

| Item | Example |
|---|---|
| Reader IP | `192.168.1.40` |
| Bearer token | from `GET /cloud/localRestLogin` |
| Device `.pfx` URL | `https://files.example.com/certs/dock01-client.pfx` (reader must reach it) |
| PFX password | if the PFX is protected |
| Broker host | `mqtt.example.com` |
| Broker port / protocol | `8883` / `ssl` |
| CA PEM | broker/root CA (install or path on reader) |

---

## Part A — Install the certificate

### A1. Install client certificate (PFX)

- Method: `PUT`
- URL: `https://<READER_IP>/cloud/certificates`
- Body example (`../PUT_cloud_certificates/01_install/01_install_client_https_none.json`):

```json
{
  "name": "DOCK01_CLIENT",
  "type": "client",
  "url": "https://files.example.com/certs/dock01-client.pfx",
  "authenticationType": "NONE",
  "pfxPassword": "YOUR_PFX_PASSWORD"
}
```

If the download server needs login, use BASIC (`02_install_client_https_basic.json`).

Expect: **200** / empty success.

### A2. Install CA (trust the broker)

- Method: `PUT`
- URL: `https://<READER_IP>/cloud/caCertificates/MyRootCA`  
  (path `{caname}` = the name you choose, e.g. `AmazonRootCA1`)
- Body: PEM in `content` — see `../PUT_cloud_certificates/04_ca_install/`

```json
{
  "content": "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----\n"
}
```

Expect: **200** / empty success.

### A3. Confirm both are on the reader

| Call | Check |
|---|---|
| `GET /cloud/certificates` | `name` = `DOCK01_CLIENT`, `type` = `client`, `validityEnd` OK |
| `GET /cloud/caCertificates` | your CA name is listed |

**Write down** exact `name` and `type` — you need them in Part B.

---

## Part B — Update the endpoint configure (`cloudConfig`)

This is `PUT /cloud/cloudConfig`. You update **one plane** (control / data / management).

### B1. Pick the plane

| Goal | Example file |
|---|---|
| Secure control commands | `01_channels/12_control_commandResponse_mqtt_tls_installed_cert.json` |
| Secure tag events | `01_channels/11_data_event_mqtt_tls_installed_cert.json` |
| Secure management events | `01_channels/13_management_event_mqtt_tls_installed_cert.json` |
| Secure management cmd/rsp | `01_channels/14_management_commandResponse_mqtt_tls_installed_cert.json` |

Or use file-path TLS (`07`–`10`) if certs are loose PEM files under `/data/certs/` instead of installed names.

### B2. Edit the JSON (endpoint + cert)

Minimum changes:

1. **Endpoint** — where the reader connects  

```json
"endpoint": {
  "hostName": "mqtt.example.com",
  "port": 8883,
  "protocol": "ssl"
}
```

2. **Security** — use the installed cert from Part A  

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

3. **Topics / clientId** — your site values  
4. Keep `"enableSecurity": true`

Do **not** use `privateKeyFileLocation` / `publicKeyFileLocation` when using `installedCertificateName`.

### B3. Send the config

- Method: `PUT`
- URL: `https://<READER_IP>/cloud/cloudConfig`
- Body: your edited JSON from B2

Expect: **200** / empty success.

Only the plane you sent is updated; other planes stay as they were.

---

## Part C — End-to-end test

1. `PUT /cloud/start` (for data / tag test)
2. Present a tag (data plane) **or** send a control MQTT command (control plane)
3. Confirm messages on the broker topic
4. If connect fails: check cert name/type, CA, host/port/`ssl`, and that the reader can reach the broker

---

## One picture

```text
[Your PC / Swagger]
        |
        | 1) PUT /cloud/certificates     (install DOCK01_CLIENT)
        | 2) PUT /cloud/caCertificates   (install CA)
        | 3) GET /cloud/certificates     (confirm)
        | 4) PUT /cloud/cloudConfig      (endpoint + installedCertificateName)
        | 5) PUT /cloud/start
        v
[FXR90 reader] ---- TLS mqtt ssl:8883 ----> [mqtt.example.com]
```

---

## Quick checklist

- [ ] PFX URL reachable from **reader** (not only from your PC)  
- [ ] `PUT /cloud/certificates` → OK  
- [ ] `PUT /cloud/caCertificates/{caname}` → OK (if needed)  
- [ ] `GET /cloud/certificates` shows correct `name` / `type`  
- [ ] Edited cloudConfig: host, `8883`, `ssl`, `installedCertificateName`  
- [ ] `PUT /cloud/cloudConfig` → OK  
- [ ] `PUT /cloud/start` / command test → events or responses seen  

---

## Related guides

| File | Focus |
|---|---|
| `HOW_TO_USE_INSTALLED_CERTIFICATE.md` | Installed-name TLS details only |
| `../PUT_cloud_certificates/README.md` | Certificate API pack |
| `../PUT_cloud_certificates/HOW_TO_AWS_AZURE.md` | AWS / Azure specifics |
| `01_channels/SCENARIOS.md` | Channel stories |
