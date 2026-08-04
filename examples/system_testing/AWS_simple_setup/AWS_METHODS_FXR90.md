# AWS IoT methods — from `FXR90-rest-api.yaml`

Source of truth: [`FXR90-rest-api.yaml`](../../../FXR90-rest-api.yaml)  
API: `PUT /cloud/cloudConfig` (`SetImportcloudconfigRequest`)  
Connection type: **`mqtt-AWS`** (not Zebra RM `type: "AWS"`).

Official YAML example name: `set_config_data_aws` (around the `mqtt-AWS` sample in that file).

---

## Wrong vs right shape

| Wrong (old Zebra RM / Postman) | Right (FXR90 REST) |
|---|---|
| `"type": "AWS"` | `"type": "mqtt-AWS"` |
| `deviceEndpoint` | `options.endpoint.hostName` |
| `certificatePath` / `privateKeyPath` / `CACertificatePath` | `publicKeyFileLocation` / `privateKeyFileLocation` / `CACertificateFileLocation` |
| top-level RM endpoint object | `endpointConfig.data.event.connections[]` |
| `useLocalCerts` / `certificateContent` in AWS endpoint | **not** in cloudConfig security schema — use file paths or `installedCertificate*` |

---

## Method-1 — Files on reader (SCP / copy)

Matches YAML example `set_config_data_aws`:

1. Copy AWS files onto the reader (YAML sample uses **`/data/`**):
   - `/data/AmazonRootCA1.pem`
   - `/data/aws-pub.crt`
   - `/data/aws-pvt.key`
2. `PUT /cloud/cloudConfig` with file-path security.

Sample: [`config/01_mqtt_aws_method1_file_paths.json`](./config/01_mqtt_aws_method1_file_paths.json)

```json
"type": "mqtt-AWS",
"options": {
  "enableSecurity": true,
  "endpoint": {
    "hostName": "test-ats.iot.us-east-1.amazonaws.com",
    "port": 8883,
    "protocol": "ssl"
  },
  "additional": {
    "clientId": "FXR90F009C9aws",
    "keepAlive": 20,
    "qos": 0
  },
  "publishTopic": ["datacollection_aws/FXR90F009C9"],
  "security": {
    "CACertificateFileLocation": "/data/AmazonRootCA1.pem",
    "publicKeyFileLocation": "/data/aws-pub.crt",
    "privateKeyFileLocation": "/data/aws-pvt.key",
    "keyAlgorithm": "RS256",
    "keyFormat": "PEM",
    "verifyHostName": true,
    "verifyPeer": true
  }
}
```

Edit: `hostName`, `clientId`, `publishTopic`, and paths if you use `/data/apps/` instead of `/data/`.

---

## Method-2 — Installed certificate

From YAML security properties: `installedCertificateName` + `installedCertificateType`.

1. Install client cert (Web UI PFX or `PUT /cloud/certificates`)
2. Keep CA file on reader (or install CA via `PUT /cloud/caCertificates/{caname}`)
3. `PUT /cloud/cloudConfig` referencing the installed name

Sample: [`config/02_mqtt_aws_method2_installed_cert.json`](./config/02_mqtt_aws_method2_installed_cert.json)

```json
"security": {
  "CACertificateFileLocation": "/data/AmazonRootCA1.pem",
  "installedCertificateName": "AWS_IOT_CLIENT",
  "installedCertificateType": "client",
  "keyAlgorithm": "RS256",
  "keyFormat": "PEM",
  "verifyHostName": true,
  "verifyPeer": true
}
```

`installedCertificateName` / `Type` must match `GET /cloud/certificates`.

Also see: [`../PUT_cloud_cloudConfig/01_channels/25_data_event_mqtt_aws_installed_cert.json`](../PUT_cloud_cloudConfig/01_channels/25_data_event_mqtt_aws_installed_cert.json)

---

## Method-3 — Inline PEM content

**Not** the old RM `certificateContent` fields on an `type: AWS` object.

On FXR90:

| Piece | REST API from YAML |
|---|---|
| CA PEM inline | `PUT /cloud/caCertificates/{caname}` with `{ "content": "-----BEGIN CERTIFICATE-----..." }` (`installCACertificate.v1`) |
| Device cert | Prefer PFX install (`PUT /cloud/certificates`) — download/install schema also has `*FileContent` for **download-server** mutual TLS, not as AWS endpoint identity fields |
| Then connect | Method-2 style `mqtt-AWS` with `installedCertificateName`, or Method-1 file paths after files exist |

So “pass content with config” in Zebra RM ≠ a separate `mqtt-AWS` content schema in `FXR90-rest-api.yaml`. Use CA install + cert install APIs, then Method-1 or Method-2 cloudConfig.

---

## Field map (YAML security object)

From `FXR90-rest-api.yaml` cloudConfig connection `security`:

| Field | Use |
|---|---|
| `CACertificateFileLocation` | Path to Amazon Root CA on reader |
| `publicKeyFileLocation` | Path to device cert (`.crt`) |
| `privateKeyFileLocation` | Path to device private key |
| `installedCertificateName` | Pre-installed cert name |
| `installedCertificateType` | e.g. `client` |
| `keyAlgorithm` | e.g. `RS256` |
| `keyFormat` | e.g. `PEM` |
| `verifyHostName` / `verifyPeer` | TLS checks |

---

## After config

1. `PUT /cloud/cloudConfig`  
2. Start / connect (`PUT /cloud/start` or your enroll flow)  
3. Verify in AWS MQTT test client  

Simple walkthrough: [`SIMPLE_AWS_SETUP.md`](./SIMPLE_AWS_SETUP.md) (Method-1 style).

---

## Do not use for FXR90 REST

These belong to older Zebra RM Postman collections only:

- `"type": "AWS"`
- `deviceEndpoint`, `certificatePath`, `privateKeyPath`, `CACertificatePath`
- `useLocalCerts` + `certificateContent` inside an AWS RM endpoint object
