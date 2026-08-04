# Simple AWS IoT Core setup (lab)

Beginner path: **no PFX**, **no HTTPS file server**, **no** `PUT /cloud/certificates`.

Copy PEM/key files onto the reader → configure `mqtt-AWS` → connect.

Advanced path (PFX download API, verifyPeer, BASIC auth): see [`../PUT_cloud_certificates/HOW_TO_AWS_AZURE.md`](../PUT_cloud_certificates/HOW_TO_AWS_AZURE.md).

Official Zebra guide: [Connect Fixed Readers to AWS IoT Core](https://zebradevs.github.io/rfid-ziotc-docs/other_cloud_support/AWS/index.html).

AWS methods from **`FXR90-rest-api.yaml`** (`mqtt-AWS` / `endpointConfig`): [`AWS_METHODS_FXR90.md`](./AWS_METHODS_FXR90.md).  
This guide is the simple REST path (**Method-1** file paths).

---

## 0) Control billing first

Do this before creating Things or connecting a reader.

1. AWS Console → **Billing and Cost Management** → **Budgets** → **Create budget**
2. Fill:

| Field | Value |
|---|---|
| Budget setup | Use a template (simplified) |
| Template | Zero spend budget |
| Budget name | `FXR-Lab-Zero-Spend` |
| Email recipients | your real email |
| Billing View | leave blank |

3. Create the budget and **confirm** any AWS email.

You get notified when spend goes above **$0.01**.

Also enable **Receive Free Tier alerts** under Billing preferences if available.

---

## 1) Create a Thing in AWS IoT Core

1. AWS IoT Core → **All devices** → **Things** → **Create thing**
2. Create a single Thing (example name: `FXR90-LAB`)
3. Choose **Auto-generate certificate**
4. Attach a policy that allows connect / publish / subscribe for this Thing
5. Copy the **device data endpoint** from AWS IoT → **Settings**  
   Example shape: `xxxx-ats.iot.<region>.amazonaws.com`  
   Port for this lab: **8883**

---

## 2) Download certificates and keys

On the **Download certificates and keys** page, download **only these three**:

| Download this | AWS label | What it is |
|---|---|---|
| 1 | **Device certificate** (`…certificate.pem.crt`) | Device public identity |
| 2 | **Private key file** (`…private.pem.key`) | Secret key — download **now** (only chance) |
| 3 | **Amazon Root CA 1** (RSA 2048) | Lets the reader trust AWS |

### Skip for the simple path

- Public key file (`…public.pem.key`)
- Amazon Root CA 3 (ECC)

Or use **Download all**, then keep only the three above.

### Important

- The **private key cannot be downloaded again** after you leave the page.
- Do **not** commit private keys or device certs to git.
- Keep them in a secure local folder outside the repo (or a local folder that is gitignored).

---

## 3) Rename for the reader

| Downloaded file | Rename to |
|---|---|
| `…-certificate.pem.crt` | `aws-pub.crt` |
| `…-private.pem.key` | `aws-pvt.key` |
| Amazon Root CA 1 | `AmazonRootCA1.pem` |

Lab copies (already renamed) live in:

```text
AWS_simple_setup/certs/
  aws-pub.crt
  aws-pvt.key
  AmazonRootCA1.pem
```

---

## 4) Copy files onto the reader (`/data/` — YAML example)

`FXR90-rest-api.yaml` AWS sample uses **`/data/`**:

```text
/data/AmazonRootCA1.pem
/data/aws-pub.crt
/data/aws-pvt.key
```

Copy the three files from `certs/` there.  
No `PUT /cloud/certificates` — only file copy + cloudConfig paths.

---

## 5) Configure cloud connection

Use (aligned with YAML `set_config_data_aws`):

[`config/01_mqtt_aws_method1_file_paths.json`](./config/01_mqtt_aws_method1_file_paths.json)  
or [`../PUT_cloud_cloudConfig/02_connection_types/05_data_mqtt_aws.json`](../PUT_cloud_cloudConfig/02_connection_types/05_data_mqtt_aws.json)

Edit at least:

| Field | Set to |
|---|---|
| `options.endpoint.hostName` | your ATS endpoint |
| `options.endpoint.port` | `8883` |
| `options.additional.clientId` | your Thing name (e.g. `FXR90-LAB`) |
| `options.publishTopic` | your lab topic |
| `security.*FileLocation` | `/data/...` paths from step 4 |

Then:

1. `PUT /cloud/cloudConfig` with that body  
2. Start / apply the connection (`PUT /cloud/start` or your usual start flow)

---

## 6) Verify

1. Reader connection status for the AWS endpoint = connected  
2. AWS IoT → **MQTT test client** → subscribe to your publish topic  
3. Confirm tag/events appear when the reader publishes  

Lab tip: disconnect / stop the reader when not testing to keep message usage low.

---

## Worksheet

```text
AWS region: ____________________
Thing / clientId: ____________________
ATS endpoint: ____________________.amazonaws.com
Policy attached to cert: yes / no
Files on reader:
  /data/AmazonRootCA1.pem
  /data/aws-pub.crt
  /data/aws-pvt.key
Publish topic: ____________________
Budget email confirmed: yes / no
```

---

## Optional later — make a PFX + host it (advanced path)

When you move to `PUT /cloud/certificates`:

1. Confirm `certs/` has `aws-pub.crt`, `aws-pvt.key`, `AmazonRootCA1.pem`
2. Build PFX:

```powershell
cd examples\system_testing\AWS_simple_setup
.\make_aws_pfx.ps1
```

3. Host with the **no-Docker** lab HTTPS server (works on any Windows PC — detects that PC’s IP):

```powershell
cd lab_file_servers
.\run_https_lab.ps1 -PfxPassword "labpass123"
```

Details: [`lab_file_servers/LAB_FILE_SERVERS.md`](./lab_file_servers/LAB_FILE_SERVERS.md).

4. Use the URL / `install_body.local.json` printed for **that** machine  
5. `PUT /cloud/certificates` on the reader

---

## What this simple path skips (later)

- Hosting the `.pfx` on HTTPS/FTPS/SFTP  
- `PUT /cloud/certificates` client install  
- `PUT /cloud/caCertificates/{caname}` PEM install API  
- `verifyPeer` / `verifyHost` / BASIC download auth  
- `installedCertificateName` cloudConfig style  
See:

- [`AWS_METHODS_FXR90.md`](./AWS_METHODS_FXR90.md) — Method-1 / 2 / 3 from `FXR90-rest-api.yaml`  
- [`../PUT_cloud_certificates/HOW_TO_AWS_AZURE.md`](../PUT_cloud_certificates/HOW_TO_AWS_AZURE.md) — REST install APIs
