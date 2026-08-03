# Details to collect and keep — `PUT /cloud/cloudConfig`

Fill this before testing. Wrong host/topic/cert = no cloud link.

---

## 1. Decide which planes you need

| Plane | Path | Collect if… |
|---|---|---|
| Control cmd/rsp | `control.commandResponse` | Cloud will send start/stop/mode-style commands |
| Data events | `data.event` | Tag reads must go to cloud/app |
| Management events | `management.event` | Heartbeat / errors / warnings to NOC |
| Management cmd/rsp | `management.commandResponse` | Cloud management commands |

Only send planes you are provisioning (others stay unchanged).

---

## 2. Per connection — always keep

| Field | Keep / example | Notes |
|---|---|---|
| `name` | unique, e.g. `SITE_TAGS` | Must be unique; duplicates rejected |
| `description` | human label | Optional but useful |
| `type` | `mqtt` / `mqtt-AWS` / `mqtt-Azure` / `httpPost` / `WEBSOCKET` / `tcpip-server` | One WEBSOCKET or tcpip-server at a time for data |

---

## 3. MQTT / AWS / Azure — collect these

| Detail | Example | Keep for |
|---|---|---|
| Broker / IoT host | `10.0.0.50` or `xxxx.iot.region.amazonaws.com` | `endpoint.hostName` |
| Port | `1883` (tcp) / `8883` (ssl) | `endpoint.port` |
| Protocol | `tcp` / `ssl` / `ws` / `wss` | `endpoint.protocol` |
| Client ID | `fxr90-dock01-data` | `additional.clientId` (unique per connection) |
| Publish topics | `site/dock01/tags` | `publishTopic` |
| Subscribe topics | `site/dock01/cmd` | `subscribeTopic` (needed for control/mgmt cmd) |
| QoS | `0` or `1` | `additional.qos` |
| Keep-alive (sec) | `60` | `additional.keepAlive` |
| Clean session | `true` / `false` | `additional.cleanSession` |
| Reconnect delays | `1` … `30` | `reconnectDelay` / `reconnectDelayMax` |

### If TLS / AWS / Azure — also collect

| Detail | Example | Keep for |
|---|---|---|
| CA cert path on reader | `/data/AmazonRootCA1.pem` | `security.CACertificateFileLocation` |
| Client private key path | `/data/aws-pvt.key` | `security.privateKeyFileLocation` |
| Client cert / public key path | `/data/aws-pub.crt` | `security.publicKeyFileLocation` |
| Or installed cert name/type | `Server` / `server` | `installedCertificateName` / `Type` |
| Key algorithm / format | `RS256` / `PEM` | `keyAlgorithm` / `keyFormat` |
| Verify host / peer | `true`/`false` | `verifyHostName` / `verifyPeer` |
| Azure username | `{hub}.azure-devices.net/{device}/?api-version=…` | `basicAuthentication.username` |
| Azure password / SAS | (secret — store safely) | `basicAuthentication.password` |

---

## 4. httpPost — collect these

| Detail | Example |
|---|---|
| Full URL | `https://wms.example.com/api/rfid/tags` |
| Auth type | `NONE` / `BASIC` / `BEARER` |
| Auth secret | token or basic creds (keep secure, not in git) |
| verifyHost / verifyPeer | usually `true` in production |

---

## 5. tcpip-server / WEBSOCKET — collect these

| Detail | Example |
|---|---|
| TCP listen port | `8081` (`tcpipport`) |
| Who connects | app IP/hostname (ops note) |
| WEBSOCKET security | `verifyPeer` |

---

## 6. Data plane extras (optional but important)

| Detail | Why keep |
|---|---|
| `retention.maxNumEvents` | Offline buffer size |
| `retention.maxEventRetentionTimeInMin` | How long to keep offline |
| `retention.throttle` | Replay rate after reconnect |
| `batching` / `reportingInterval` | High tag-rate sites |

---

## 7. Control / management flags

| Detail | Keep |
|---|---|
| `enableLocalRest` | `true` = allow local REST + cloud; `false` = cloud-only style |

---

## 8. Site worksheet (copy per reader)

```text
Reader serial / hostname: _______________
Broker / cloud host:      _______________
Port / protocol:          _______________

Planes enabled:
[ ] control.commandResponse   enableLocalRest: ___
[ ] data.event
[ ] management.event
[ ] management.commandResponse

Topics:
  control  sub cmd: ________  pub rsp: ________
  data     pub tags: ________
  mgmt     pub events: ________  sub mcmd: ________  pub mrsp: ________

Client IDs (must be unique):
  ctrl: ________  data: ________  mevents: ________  mcmd: ________

Certs on reader (paths or installed names):
  CA: ________
  key: ________
  cert: ________

Retention (data): maxEvents ____  maxMin ____  throttle ____
```

---

## Do not commit secrets

Keep passwords, SAS tokens, private keys out of git. Store paths/names in examples; keep secrets in a local secure note or vault.
