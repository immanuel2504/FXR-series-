# How to install certificates for AWS IoT and Azure IoT Hub

Two different installs are usually needed:

1. **CA root** (trust the cloud) → `PUT /cloud/caCertificates/{caname}`
2. **Device client cert** (prove reader identity) → `PUT /cloud/certificates` (PFX)

Then configure `mqtt-AWS` / `mqtt-Azure` in `PUT /cloud/cloudConfig` (or `/cloud/config`).

---

## What each cloud needs

| Piece | AWS IoT | Azure IoT Hub |
|---|---|---|
| CA trust | Amazon Root CA 1 (PEM) | Azure / DigiCert CA used by hub (PEM) |
| Device identity | Device cert + private key | Device cert + private key (or SAS — password path) |
| Typical paths in examples | `/data/AmazonRootCA1.pem`, `/data/aws-pub.crt`, `/data/aws-pvt.key` | `/data/apps/cacertazure.pem`, `/data/apps/csr.pem`, `/data/apps/key.pem` |

---

## A) Install CA (both AWS and Azure)

### 1. Get the CA PEM file

- **AWS:** Amazon Root CA 1 PEM from AWS docs  
- **Azure:** CA PEM that signs your IoT Hub TLS cert (site/PKI provided)

### 2. Install on reader

- Method: `PUT`
- URL: `https://<READER_IP>/cloud/caCertificates/AmazonRootCA1`  
  (Azure example name: `AzureRootCA` or `cacertazure`)
- Body: use `04_ca_install/02_install_ca_amazon_root_ca1.json` (AWS) or `05_…` / `07_…` (Azure); paste full PEM in `content`

```json
{
  "content": "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----\n"
}
```

### 3. Verify

`GET /cloud/caCertificates` → name appears in the list.

---

## B) Install device client certificate (PFX method)

Clouds often give you `.crt` + `.key`. Convert to **one `.pfx`** on your PC first, then let the reader download it.

### 1. Create PFX (on your PC, example with OpenSSL)

```bash
openssl pkcs12 -export -out device.pfx -inkey device.key -in device.crt -certfile AmazonRootCA1.pem
```

Host `device.pfx` on HTTPS/FTPS/SFTP where the **reader** can download it.

### 2. Install on reader

**AWS** — body like `01_install/15_install_client_aws_iot_named.json`:

```json
{
  "name": "AWS_IOT_CLIENT",
  "type": "client",
  "url": "https://files.example.com/certs/aws-iot-device.pfx",
  "authenticationType": "NONE",
  "pfxPassword": "CHANGE_ME_PFX_PASSWORD"
}
```

`PUT /cloud/certificates`

**Azure** — body like `01_install/16_install_client_azure_iot_named.json`:

```json
{
  "name": "AZURE_IOT_CLIENT",
  "type": "client",
  "url": "https://files.example.com/certs/azure-iot-device.pfx",
  "authenticationType": "NONE",
  "pfxPassword": "CHANGE_ME_PFX_PASSWORD"
}
```

`PUT /cloud/certificates`

### 3. Verify

`GET /cloud/certificates` → check `name`, `type: client`, `validityEnd`.

---

## C) Wire cloud connection (after certs exist)

Swagger AWS/Azure samples often use **file paths** under `/data/...`.  
If your site copies PEM/KEY files onto the reader (USB/SCP/admin tool), point `security` at those paths:

### AWS data example (`mqtt-AWS`)

See: `../PUT_cloud_cloudConfig/02_connection_types/05_data_mqtt_aws.json`

- `CACertificateFileLocation`: `/data/AmazonRootCA1.pem`
- `publicKeyFileLocation`: `/data/aws-pub.crt`
- `privateKeyFileLocation`: `/data/aws-pvt.key`
- host: `xxxx-ats.iot.region.amazonaws.com`, port `8883`, protocol `ssl`

### Azure data example (`mqtt-Azure`)

See: `../PUT_cloud_cloudConfig/02_connection_types/06_data_mqtt_azure.json`

- `CACertificateFileLocation`: `/data/apps/cacertazure.pem`
- `publicKeyFileLocation`: `/data/apps/csr.pem`
- `privateKeyFileLocation`: `/data/apps/key.pem`
- plus Azure `basicAuthentication.username` (and SAS password if used)

Then: `PUT /cloud/cloudConfig` → `PUT /cloud/start` → check cloud console for connects/messages.

---

## End-to-end order (Dock 1)

```text
1. Create/register device in AWS IoT or Azure IoT Hub
2. Download device cert + key (+ CA)
3. Install CA      → PUT /cloud/caCertificates/{caname}
4. Install client  → PUT /cloud/certificates  (PFX URL)
   OR copy PEM/KEY files to /data/... on reader
5. PUT cloudConfig with mqtt-AWS or mqtt-Azure security paths/names
6. GET /cloud/certificates  (and caCertificates) to confirm
7. Start reader / watch cloud connection
```

---

## Collect before you start

| Item | AWS | Azure |
|---|---|---|
| IoT endpoint / hub hostname | `xxxxx-ats.iot.region.amazonaws.com` | `hub.azure-devices.net` |
| Device / client ID | thing name | device ID |
| CA PEM | Amazon Root CA 1 | hub CA |
| Device cert + key (or PFX) | from AWS console | from Azure DPS/Hub |
| PFX download URL (if using install API) | https/ftps/sftp | https/ftps/sftp |
| Topics | your AWS topics | `devices/{id}/messages/...` |

Do not commit real keys, PFX passwords, or SAS tokens to git.
