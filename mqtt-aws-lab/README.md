# MQTT AWS Lab — steps done so far

Lab folder: `FXR-Series/mqtt-aws-lab/certs`

Goal: connect a device (later FXR / Python) to **AWS IoT Core** with TLS certificates — same learning style as `mqtt-tls-lab` and `mqtt-azure-lab`.

Repo guide (more detail): `examples/system_testing/AWS_simple_setup/SIMPLE_AWS_SETUP.md`

---

## Compared to other labs

| Piece | mqtt-tls-lab | mqtt-azure-lab | mqtt-aws-lab |
|---|---|---|---|
| Broker | Our Python broker | Azure IoT Hub | AWS IoT Core |
| CA | Zebra CA | DigiCert Global Root G2 | Amazon Root CA 1 |
| Device cert/key | we created with OpenSSL | we created + thumbprint | AWS auto-generates (download) |
| Config type | `mqtt` | `mqtt-Azure` | `mqtt-AWS` |

---

## How AWS differs from Azure

| Azure | AWS |
|---|---|
| You create cert with OpenSSL | AWS **creates** cert + key for you |
| You paste fingerprint | You **download** cert + private key |
| DigiCert G2 as `ca.pem` | **Amazon Root CA 1** |
| Private key stays with you from OpenSSL | Private key downloadable **only once** |

---

## How to know private key vs certificate (AWS files)

| File name pattern | What it is |
|---|---|
| `…-private.pem.key` | **Private key** (secret) |
| `…-certificate.pem` | **Device certificate** (public identity; use as `publicKeyFileLocation`) |
| `AmazonRootCA1.pem` | **CA certificate** (trust AWS) |
| `…-public.pem.key` | Raw public key — **not used** in this simple lab |

Check first line:

```bash
head -n 1 *-private.pem.key
head -n 1 *-certificate.pem
head -n 1 AmazonRootCA1.pem
```

| Starts with | Kind |
|---|---|
| `-----BEGIN RSA PRIVATE KEY-----` or `BEGIN PRIVATE KEY` | private key |
| `-----BEGIN CERTIFICATE-----` | certificate |

---

## Step 1 — Folder ✅ done

```text
mqtt-aws-lab/
 └── certs/
```

---

## Step 2 — Create Thing and download certs (AWS Console)

1. Open AWS Console → search **IoT Core**  
2. **All devices** → **Things** → **Create things**  
3. Create a **single thing**  
4. Thing name: e.g. `fxr90-dock01`  
5. Choose **Auto-generate a new certificate**  
6. Create / attach a policy (see Step 3)  
7. On **Download certificates and keys**, download files  

### Which files to select (keep only these 3)

| File in Downloads | Select? | Role |
|---|---|---|
| `…-certificate.pem` (or `…certificate.pem.crt`) | **Yes** | device certificate |
| `…-private.pem.key` | **Yes** | device private key |
| `AmazonRootCA1.pem` | **Yes** | CA to trust AWS |

### Do not use for this AWS lab

| File | Why skip |
|---|---|
| `DigiCertGlobalRootG2.crt.pem` | That is for **Azure**, not AWS |
| `AmazonRootCA3.pem` | ECC root — not needed for simple path |
| `…-public.pem.key` | Not needed for FXR simple AWS config |

### Keep original names (no rename)

We keep AWS original filenames. Whatever name you keep must match JSON paths later.

| File | JSON field |
|---|---|
| `…-certificate.pem` | `publicKeyFileLocation` |
| `…-private.pem.key` | `privateKeyFileLocation` |
| `AmazonRootCA1.pem` | `CACertificateFileLocation` |

### Copy into lab folder

```text
C:\Users\Admin\Desktop\FXR-Series\mqtt-aws-lab\certs\
```

Check (Git Bash):

```bash
cd /c/Users/Admin/Desktop/FXR-Series/mqtt-aws-lab/certs
ls
```

You should see the 3 files (plus `.gitignore`).

**Important:** the private key cannot be downloaded again after you leave the AWS download page.

---

## Step 3 — Attach policy to the certificate

If not done during Thing create:

1. IoT Core → **Security** → **Policies** → **Create policy**  
2. Name: e.g. `fxr90-lab-policy`  
3. For learning / lab only, allow:

| Action | Resource |
|---|---|
| `iot:Connect` | `*` |
| `iot:Publish` | `*` |
| `iot:Subscribe` | `*` |
| `iot:Receive` | `*` |

(Tighten resources later for production.)

4. IoT Core → **Security** → **Certificates** → open your cert  
5. **Attach policies** → select `fxr90-lab-policy`  
6. Confirm cert is **Attached** to your Thing  

Without a policy, TLS may work but AWS will reject MQTT connect/publish.

---

## Step 4 — Get device data endpoint (`hostName`)

1. IoT Core → **Settings** (left menu)  
   or **Connect** → domain / endpoint info  
2. Copy **Device data endpoint**  

Shape:

```text
xxxxxxxxxxxx-ats.iot.<region>.amazonaws.com
```

Example:

```text
a1b2c3d4e5f6g7-ats.iot.ap-south-1.amazonaws.com
```

This is the broker address for JSON `endpoint.hostName` (port **8883**, protocol **ssl**).

---

## Step 5 — AWS cloudConfig JSON (template)

Replace:

- `YOUR_ENDPOINT` → device data endpoint from Step 4  
- `YOUR_THING` → Thing name (e.g. `fxr90-dock01`)  
- long cert/key filenames → your exact names from `ls`

```json
{
  "endpointConfig": {
    "data": {
      "event": {
        "connections": [
          {
            "name": "DATA_AWS",
            "description": "Tag events to AWS IoT Core over MQTT TLS",
            "type": "mqtt-AWS",
            "options": {
              "enableSecurity": true,
              "endpoint": {
                "hostName": "YOUR_ENDPOINT",
                "port": 8883,
                "protocol": "ssl"
              },
              "additional": {
                "cleanSession": true,
                "clientId": "YOUR_THING",
                "keepAlive": 20,
                "qos": 0,
                "reconnectDelay": 1,
                "reconnectDelayMax": 30
              },
              "publishTopic": ["datacollection_aws/YOUR_THING"],
              "subscribeTopic": [],
              "security": {
                "CACertificateFileLocation": "/data/certs/AmazonRootCA1.pem",
                "privateKeyFileLocation": "/data/certs/REPLACE_WITH_private.pem.key",
                "publicKeyFileLocation": "/data/certs/REPLACE_WITH_certificate.pem",
                "keyAlgorithm": "RS256",
                "keyFormat": "PEM",
                "verifyHostName": true,
                "verifyPeer": true
              }
            }
          }
        ]
      }
    }
  }
}
```

### Field meanings (short)

| Field | Meaning |
|---|---|
| `type: mqtt-AWS` | AWS IoT Core MQTT mode |
| `hostName` | AWS device data endpoint |
| `clientId` | usually your Thing name |
| cert paths | files copied onto reader under `/data/certs/` |
| `verifyPeer` / `verifyHostName` | keep `true` |

### Before using on a real reader

1. Copy the 3 files onto the reader under `/data/certs/` (same names)  
2. Fill endpoint + Thing name + exact filenames in JSON  
3. `PUT /cloud/cloudConfig`  
4. `PUT /cloud/start`  
5. Check AWS IoT → MQTT test client / CloudWatch for messages  

---

## How to fill `01_data_event_mqtt_aws.json`

Template file: `mqtt-aws-lab/01_data_event_mqtt_aws.json`

### A) Get AWS endpoint

1. AWS Console → **IoT Core**  
2. Left menu → **Settings**  
3. Copy **Device data endpoint**

Example shape:

```text
a1b2c3d4e5f6g7-ats.iot.ap-south-1.amazonaws.com
```

Put that value in JSON:

```json
"hostName": "a1b2c3d4e5f6g7-ats.iot.ap-south-1.amazonaws.com"
```

### B) Fill Thing / clientId / topic

If Thing name is `fxr90-dock01`:

```json
"clientId": "fxr90-dock01",
"publishTopic": ["datacollection_aws/fxr90-dock01"]
```

### C) Fill cert paths (original AWS names — no rename)

From `ls` in `mqtt-aws-lab/certs`, use exact filenames:

```json
"CACertificateFileLocation": "/data/certs/AmazonRootCA1.pem",
"privateKeyFileLocation": "/data/certs/422482e9....-private.pem.key",
"publicKeyFileLocation": "/data/certs/422482e9....-certificate.pem"
```

(Use your real long ID prefix, not this example.)

### D) Keep verify on

```json
"verifyHostName": true,
"verifyPeer": true
```

### E) On the reader later

1. Copy the 3 files to `/data/certs/` (same names)  
2. `PUT /cloud/cloudConfig` with the filled JSON  
3. `PUT /cloud/start`  
