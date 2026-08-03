# System API — testing pack

Separate from Control `mode_testing`.

## Folders

| Folder | Endpoint |
|---|---|
| `PUT_cloud_config/` | `PUT /cloud/config` (GPIO-LED + data gateway) |
| `PUT_cloud_cloudConfig/` | `PUT /cloud/cloudConfig` (control/data/management endpoints) |
| `PUT_cloud_certificates/` | `PUT /cloud/certificates` (install cert) + refresh/delete/CA |

## Suggested System order

1. `PUT /cloud/config`  
2. `PUT /cloud/cloudConfig`  
3. `PUT /cloud/certificates` (TLS prep)  
4. `GET /cloud/config` (verify)  
5. `GET /cloud/version` / `status`  
6. Others (`cableLossCompensation`, `updatePassword`, `reboot`, …)
