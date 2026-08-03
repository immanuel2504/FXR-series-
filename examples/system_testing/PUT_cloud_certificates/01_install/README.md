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

## Rules

- Required: `name`, `type`, `url`
- URL schemes only: `https://`, `ftps://`, `sftp://`
- BASIC needs `options.username` + `options.password`
- `pfxPassword` only if the PFX file is protected
- Reader must be able to reach the URL (not only your PC)
