# MQTT Azure Lab — steps done so far

Lab folder: `FXR-Series/mqtt-azure-lab/certs`

Goal: connect a device (later FXR / Python) to **Azure IoT Hub** with TLS certificates — same learning style as `mqtt-tls-lab`.

---

## How to know private key vs public / certificate

| File | What it is |
|---|---|
| `mydevkitkey.pem` | **Private key** (secret) |
| `mydevkitcertificate.pem` | **Certificate** (contains the **public** key + identity) |
| `ca.pem` | CA certificate (public trust paper — not your device key) |

### By the OpenSSL command that created it

```bash
-keyout mydevkitkey.pem          → private key
-out mydevkitcertificate.pem     → certificate (public side)
```

### By looking inside the file

**Private key** starts with:

```text
-----BEGIN PRIVATE KEY-----
```

or

```text
-----BEGIN RSA PRIVATE KEY-----
```

**Certificate** starts with:

```text
-----BEGIN CERTIFICATE-----
```

Check:

```bash
head -n 1 mydevkitkey.pem
head -n 1 mydevkitcertificate.pem
head -n 1 ca.pem
```

### By role

| Kind | Share it? | Used for |
|---|---|---|
| Private key | **Never share** | Prove “I am this device” |
| Certificate | Can share / register fingerprint | Public ID + public key |
| CA cert | Public | Trust the other side (Azure) |

### Map to FXR JSON

| JSON field | File |
|---|---|
| `privateKeyFileLocation` | `mydevkitkey.pem` |
| `publicKeyFileLocation` | `mydevkitcertificate.pem` (device cert; includes public key) |
| `CACertificateFileLocation` | `ca.pem` |

Note: on FXR/Azure examples, `publicKeyFileLocation` usually means the **device certificate file**, not a raw `.pub` file.

---

## Step 1 — Folder ✅ done

```text
mqtt-azure-lab/
 └── certs/
```

---

## Step 2 — Create IoT Hub (Azure portal)

1. Portal search → **IoT Hub** → **+ Create**
2. Resource group: e.g. `rg-mqtt-azure-lab`
3. Hub name: unique, e.g. `fxr-mqtt-hub-<name>`
4. Tier: **Free (F1)** if available
5. Review + create → Create → Go to resource

Hostname will look like:

```text
<hub-name>.azure-devices.net
```

---

## Step 3 — Create device (Azure portal)

1. IoT Hub → **Devices** → **+ Add Device**
2. Device ID: e.g. `fxr90-dock01`
3. Authentication type: **X.509 Self-Signed**
4. Thumbprints: paste after we generate the cert (Step 5)

(If portal requires thumbprint before save → generate cert first, then come back.)

---

## Step 4 — Generate device key + certificate ✅ done

In Git Bash:

```bash
cd /c/Users/Admin/Desktop/FXR-Series/mqtt-azure-lab/certs
export MSYS_NO_PATHCONV=1

openssl req -newkey rsa:2048 -nodes -keyout mydevkitkey.pem -x509 -days 365 -out mydevkitcertificate.pem -subj "/CN=fxr90-dock01"
```

That command creates both the device private key and self-signed certificate.

| File | Meaning |
|---|---|
| `mydevkitkey.pem` | device private key (secret) — like `client.key` |
| `mydevkitcertificate.pem` | device certificate — like `client.crt` |

Use the same name in `-subj "/CN=..."` and Azure Device ID (e.g. `fxr90-dock01`).

---

## Step 5 — Get fingerprint and register in Azure ✅ done (values below)

### Why

Azure IoT Hub (X.509 self-signed) does not store your full certificate file.  
It stores a short ID of the cert — the **fingerprint / thumbprint**.  
When the device connects, Azure checks that the cert’s fingerprint matches.

### Command

```bash
openssl x509 -in mydevkitcertificate.pem -fingerprint -noout
```

| Part | What it does |
|---|---|
| `openssl x509` | work with an X.509 certificate |
| `-in mydevkitcertificate.pem` | read the device cert |
| `-fingerprint` | print the fingerprint |
| `-noout` | do not print the full certificate text |

### Example output (our lab)

```text
SHA1 Fingerprint=0D:9D:C5:82:5D:17:82:81:84:82:5C:EF:21:B6:92:75:7B:DA:FC:51
```

### What to remove

- Remove the label `SHA1 Fingerprint=`
- Remove every `:` (colon)

**Before:**
```text
0D:9D:C5:82:5D:17:82:81:84:82:5C:EF:21:B6:92:75:7B:DA:FC:51
```

**After (paste into Azure):**
```text
0D9DC5825D17828184825CEF21B692757BDAFC51
```

### Paste in Azure portal

1. IoT Hub → **Devices** → device `fxr90-dock01` (create if needed)  
2. Authentication type: **X.509 Self-Signed**  
3. **Primary thumbprint** = `0D9DC5825D17828184825CEF21B692757BDAFC51`  
4. Save  

(Secondary thumbprint can be left empty for this lab, or set the same if the portal requires it.)

---

## Step 6 — Create `ca.pem` (trust Azure IoT Hub) ✅ done

### Why

`ca.pem` is **not** the device certificate.  
It is the root CA used so the device can check Azure’s server certificate (`verifyPeer`).

| File | Role |
|---|---|
| `mydevkitkey.pem` + `mydevkitcertificate.pem` | device proves itself to Azure |
| `ca.pem` | device trusts Azure IoT Hub |

Source mentioned in Azure docs / SDK:

- https://github.com/Azure/azure-iot-sdk-c/blob/main/certs/certs.c  
- Raw (easier to copy): https://raw.githubusercontent.com/Azure/azure-iot-sdk-c/main/certs/certs.c  

That file is C code with PEM strings inside. For global Azure (`*.azure-devices.net`), use **DigiCert Global Root G2**.

### How to build `ca.pem` from `certs.c`

1. Open the raw `certs.c` link above.  
2. Find the block under:

```text
/* DigiCert Global Root G2 */
```

3. You will see lines like:

```text
"-----BEGIN CERTIFICATE-----\r\n"
"MIIDjjCCAnagAwIBAgIQAzrx5qcRqaC7KGSxHQn65TANBgkqhkiG9w0BAQsFADBh\r\n"
...
"-----END CERTIFICATE-----\r\n"
```

4. **What to remove** from each line:

| Remove | Example |
|---|---|
| Starting `"` | `"MIIDjj...` |
| Ending `\r\n"` | `...\r\n"` |
| The `\r\n` text itself | keep only the Base64 |

5. Save the cleaned text as:

```text
mqtt-azure-lab/certs/ca.pem
```

Final file shape:

```text
-----BEGIN CERTIFICATE-----
MIIDjjCCAnagAwIBAgIQAzrx5qcRqaC7KGSxHQn65TANBgkqhkiG9w0BAQsFADBh
...
MrY=
-----END CERTIFICATE-----
```

### Check

```bash
cd /c/Users/Admin/Desktop/FXR-Series/mqtt-azure-lab/certs
openssl x509 -in ca.pem -noout -subject
```

Expected subject contains: **DigiCert Global Root G2**

### Easier alternative (same certificate)

Download DigiCert Global Root G2 PEM directly and save as `ca.pem`:

https://cacerts.digicert.com/DigiCertGlobalRootG2.crt.pem

### Compared to mqtt-tls-lab

| mqtt-tls-lab | mqtt-azure-lab |
|---|---|
| `ca.pem` = Zebra CA (our broker) | `ca.pem` = DigiCert G2 (Azure broker) |

### Files in `certs/` now ✅

```text
mydevkitkey.pem
mydevkitcertificate.pem
ca.pem
```

---

## Step 7 — Azure cloudConfig JSON (template)

Replace `YOUR_HUB` with your real IoT Hub name (the part before `.azure-devices.net`).

```json
{
  "endpointConfig": {
    "data": {
      "event": {
        "connections": [
          {
            "name": "DATA_AZURE",
            "description": "Tag events to Azure IoT Hub over MQTT TLS",
            "type": "mqtt-Azure",
            "options": {
              "enableSecurity": true,
              "endpoint": {
                "hostName": "YOUR_HUB.azure-devices.net",
                "port": 8883,
                "protocol": "ssl"
              },
              "basicAuthentication": {
                "username": "YOUR_HUB.azure-devices.net/fxr90-dock01/?api-version=2018-06-30",
                "password": "none"
              },
              "additional": {
                "cleanSession": false,
                "clientId": "fxr90-dock01",
                "keepAlive": 120,
                "qos": 1,
                "reconnectDelay": 2,
                "reconnectDelayMax": 60
              },
              "publishTopic": ["devices/fxr90-dock01/messages/events/"],
              "subscribeTopic": [],
              "security": {
                "CACertificateFileLocation": "/data/certs/ca.pem",
                "privateKeyFileLocation": "/data/certs/mydevkitkey.pem",
                "publicKeyFileLocation": "/data/certs/mydevkitcertificate.pem",
                "keyAlgorithm": "RS256",
                "keyFormat": "PEM",
                "verifyHostName": true,
                "verifyPeer": true
              }
            },
            "additionalOptions": {
              "batching": null,
              "retention": {
                "maxEventRetentionTimeInMin": 500,
                "maxNumEvents": 150000,
                "throttle": 500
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
| `type: mqtt-Azure` | Azure IoT Hub MQTT mode |
| `hostName` | your hub broker address |
| `clientId` | must match Device ID |
| `username` | Azure MQTT username format |
| `password: none` | cert auth (not SAS password) |
| `publishTopic` | Azure device-to-cloud topic |
| cert paths | files from `mqtt-azure-lab/certs` copied onto reader |
| `verifyPeer` / `verifyHostName` | keep `true` for correct TLS checks |

### Before using on a real reader

1. Copy the 3 PEM files onto the reader under `/data/certs/`  
2. Put your real hub name in place of `YOUR_HUB`  
3. `PUT /cloud/cloudConfig` with this JSON  
4. `PUT /cloud/start`  
5. In Azure portal → IoT Hub → device → check messages  
