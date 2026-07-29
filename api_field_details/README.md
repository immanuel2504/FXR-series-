# API field details — FXR 60/90 vs FX9600

Folder: `api_field_details/` — simple schema-only field summaries per endpoint (no nested dumps, no examples).

## DIFF (10) — need normalize / adapter

### P0
- [GET /cloud/cableLossCompensation](GET_cloud_cableLossCompensation.md) — Port map modeling differs (patternProperties vs literal `<readPoint>` key).
- [GET /cloud/certificates](GET_cloud_certificates.md) — FXR returns array; FX9600 schema is a single object (same item fields).
- [DELETE /cloud/certificates/{certname}](DELETE_cloud_certificates_certname.md) — `type` is query param on FXR vs JSON body on FX9600.
- [PUT /cloud/network](PUT_cloud_network.md) — FXR: one root interface key (`eth0`/`mlan0`/…). FX9600: flat fields + `networkInterface` wrapper.

### P1
- [GET /cloud/app-led](GET_cloud_app-led.md) — Response shape differs: FXR object vs FX9600 string enum.
- [PUT /cloud/app-led](PUT_cloud_app-led.md) — FXR uses JSON body; FX9600 uses query parameters.
- [PUT /cloud/stop](PUT_cloud_stop.md) — FXR optional `{ scanType: [ble|rfid] }`; FX9600 empty body (RFID stop only).

### P2
- [PUT /cloud/apps/{appname}/start](PUT_cloud_apps_appname_start.md) — FXR optional JSON `{ appname }` (MQTT); FX9600 path-only, no body schema.
- [PUT /cloud/apps/{appname}/stop](PUT_cloud_apps_appname_stop.md) — Same as start: FXR optional body `{ appname }` vs FX9600 path-only.
- [PUT /cloud/apps/{appname}/uninstall](PUT_cloud_apps_appname_uninstall.md) — Same as start/stop: FXR optional body `{ appname }` vs FX9600 path-only.

## PARTIAL (17)

- [PUT /cloud/apps/install](PUT_cloud_apps_install.md)
- [PUT /cloud/apps/{appname}/autostart](PUT_cloud_apps_appname_autostart.md)
- [PUT /cloud/apps/{appname}/pass-through](PUT_cloud_apps_appname_pass-through.md)
- [GET /cloud/mode](GET_cloud_mode.md)
- [PUT /cloud/mode](PUT_cloud_mode.md)
- [PUT /cloud/start](PUT_cloud_start.md)
- [GET /cloud/status](GET_cloud_status.md)
- [GET /cloud/readerCapabilities](GET_cloud_readerCapabilities.md)
- [GET /cloud/network](GET_cloud_network.md)
- [PUT /cloud/cloudConfig](PUT_cloud_cloudConfig.md)
- [GET /cloud/config](GET_cloud_config.md)
- [PUT /cloud/config](PUT_cloud_config.md)
- [GET /cloud/version](GET_cloud_version.md)
- [PUT /cloud/os](PUT_cloud_os.md)
- [PUT /cloud/ntpServer](PUT_cloud_ntpServer.md)
- [GET /cloud/gpi](GET_cloud_gpi.md)
- [GET /cloud/region](GET_cloud_region.md)
