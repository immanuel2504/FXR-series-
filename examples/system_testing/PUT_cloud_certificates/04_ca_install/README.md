# Install CA — `PUT /cloud/caCertificates/{caname}`

Different from PFX install (`01_install/`):

| | PFX install | CA install |
|---|---|---|
| Endpoint | `PUT /cloud/certificates` | `PUT /cloud/caCertificates/{caname}` |
| Name | body `name` | **path** `{caname}` |
| Body | `url` (+ auth / pfxPassword) | PEM `content` only |

Paste real PEM between `BEGIN` / `END` (keep those lines).  
Verify: `GET /cloud/caCertificates`  
Delete: `DELETE /cloud/caCertificates/{caname}`

---

## Path map (use this `{caname}`)

| File | `{caname}` path | Use for |
|---|---|---|
| `01_install_ca_generic.json` | `MyRootCA` | Any CA (template) |
| `02_install_ca_amazon_root_ca1.json` | `AmazonRootCA1` | AWS IoT (common) |
| `03_install_ca_amazon_root_ca3.json` | `AmazonRootCA3` | AWS IoT alternate root |
| `04_install_ca_aws_ats_rsa.json` | `AmazonRootCA1` | AWS ATS endpoint trust |
| `05_install_ca_azure_digicert_global_root_g2.json` | `DigiCertGlobalRootG2` | Azure IoT Hub TLS |
| `06_install_ca_azure_baltimore.json` | `BaltimoreCyberTrustRoot` | Legacy Azure CA name |
| `07_install_ca_azure_named_cacertazure.json` | `cacertazure` | Matches cloudConfig `/data/apps/cacertazure.pem` naming style |
| `08_install_ca_emqx_broker.json` | `broker.emqx.io-ca` | Public EMQX / lab broker |
| `09_install_ca_site_private_root.json` | `SITE_ROOT_CA` | Private company root |
| `10_install_ca_site_intermediate.json` | `SITE_INTERMEDIATE_CA` | Intermediate CA |
| `11_install_ca_mqtt_tls_broker.json` | `MQTT_BROKER_CA` | Generic MQTT TLS |
| `12_install_ca_https_endpoint.json` | `HTTPS_ENDPOINT_CA` | httpPost HTTPS trust |
| `13_install_ca_replace_same_name.json` | `AmazonRootCA1` | Replace/renew same name |
| `14_install_ca_mqtt_payload_with_name.json` | `AmazonRootCA1` | MQTT API style (`name` + `content`; REST still uses path) |
| `15_install_ca_pretty_multiline_pem.json` | `MyRootCA` | Multi-line PEM placeholder |

### Expect fail

| File | Why |
|---|---|
| `16_bad_missing_content.json` | `content` required |
| `17_bad_empty_content.json` | empty PEM |
| `18_bad_not_pem_headers.json` | not PEM format |

---

## How to send (example AWS)

1. Put Amazon Root CA 1 PEM into `02_install_ca_amazon_root_ca1.json`
2. `PUT https://<READER_IP>/cloud/caCertificates/AmazonRootCA1`
3. `GET /cloud/caCertificates` → should list `AmazonRootCA1`
4. Point cloudConfig `CACertificateFileLocation` / trust to that CA as your site requires

## Azure example

1. Edit `05_…` or `07_…` with hub CA PEM  
2. `PUT .../cloud/caCertificates/DigiCertGlobalRootG2` (or `cacertazure`)  
3. Then configure `mqtt-Azure`

Do not commit real production CA material if your policy forbids it; placeholders are intentional.
