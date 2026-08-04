# Install — `PUT /cloud/certificates`

Edit `url`, names, and passwords before sending. Then verify with `GET /cloud/certificates`.

## HTTPS

| File | type | auth | Notes |
|---|---|---|---|
| `01_install_client_https_none.json` | client | NONE | Day-1 open HTTPS |
| `02_install_client_https_basic.json` | client | BASIC | Protected HTTPS share |
| `03_install_server_https_none.json` | server | NONE | |
| `04_install_app_https_none.json` | app | NONE | |
| `05_install_server_https_basic.json` | server | BASIC | |
| `06_install_app_https_basic.json` | app | BASIC | |
| `07_install_client_https_no_pfx_password.json` | client | NONE | PFX not password-protected |
| `14_install_client_replace_same_name.json` | client | NONE | Same `name` replaces existing |
| `15_install_client_aws_iot_named.json` | client | BASIC | Name for AWS IoT use |
| `16_install_client_azure_iot_named.json` | client | BASIC | Name for Azure IoT use |

## FTPS / SFTP

| File | type | auth | Scheme |
|---|---|---|---|
| `08_install_client_ftps_none.json` | client | NONE | `ftps://` |
| `09_install_client_ftps_basic.json` | client | BASIC | `ftps://` |
| `10_install_client_sftp_none.json` | client | NONE | `sftp://` |
| `11_install_client_sftp_basic.json` | client | BASIC | `sftp://` |
| `12_install_server_ftps_basic.json` | server | BASIC | `ftps://` |
| `13_install_app_sftp_basic.json` | app | BASIC | `sftp://` |

## Download transport options

`SetUpdatecertificateRequest` also carries a block of optional fields that control **how the reader fetches the PFX**. They do not describe the certificate being installed.

| File | Fields shown | Notes |
|---|---|---|
| `17_install_client_https_transfer_protocol.json` | `transfer_protocol: HTTPS` | Explicit protocol instead of inferring from `url` |
| `21_install_client_sftp_transfer_protocol.json` | `transfer_protocol: SFTP` | Same, over `sftp://` |
| `18_install_client_https_verify_peer_host.json` | `verifyPeer`, `verifyHost` = true | Strict TLS check on the download server |
| `20_install_client_https_verify_disabled.json` | `verifyPeer`, `verifyHost` = false | Self-signed / IP-only download server |
| `19_install_client_https_private_ca_download.json` | `CACertificateFileLocation` | Download server CA already on the reader |
| `22_install_client_https_ca_content_inline.json` | `CACertificateFileContent` | Same CA supplied inline as PEM |
| `23_install_client_https_custom_headers.json` | `headers` | Bearer token / API key for the download request |
| `24_install_client_https_retry.json` | `retry.count`, `retry.delayInSec` | Retry a flaky download |
| `25_install_client_https_all_options.json` | Most of the above together | Full-surface reference payload |

## Certificate-based authentication

See [`certificate_based_auth/`](./certificate_based_auth/) for the case where the file server requires the **reader** to present a certificate instead of a password.

| File | Fields |
|---|---|
| `certificate_based_auth/01_keys_already_on_reader.json` | `publicKeyFileLocation`, `privateKeyFileLocation` |
| `certificate_based_auth/02_keys_inline_pem.json` | `publicKeyFileContent`, `privateKeyFileContent` |
| `certificate_based_auth/03_reuse_installed_certificate.json` | `installedCertificateType`, `installedCertificateName` |

## Rules

- Required: `name`, `type`, `url`
- URL schemes only: `https://`, `ftps://`, `sftp://`
- BASIC needs `options.username` + `options.password`
- `pfxPassword` only if the PFX file is protected
- `transfer_protocol`: `HTTPS` | `FTPS` | `SFTP` — optional, inferred from `url` when omitted
- `verifyPeer` / `verifyHost`: TLS checks against the **download server**
- CA for the download server: `CACertificateFileLocation` (path) **or** `CACertificateFileContent` (inline PEM)
- Client keys for mutual TLS to the download server: `publicKey*` / `privateKey*` as file location or inline content, or reuse an installed cert via `installedCertificateType` + `installedCertificateName`
- `headers`: free-form string map added to the download request
- `retry`: `count` + `delayInSec`
- `authenticationType` has no `CERTIFICATE` value — for certificate-based access keep it `NONE` and see [`certificate_based_auth/`](./certificate_based_auth/)
- Reader must be able to reach the URL (not only your PC)

> The download-transport fields are declared in `SetUpdatecertificateRequest` without descriptions, and the endpoint text does not mention them. The same block is documented on `SetOsRequest` and `SetInstalluserappRequest`. Confirm with firmware which of these the certificate endpoint actually honours before relying on them.
