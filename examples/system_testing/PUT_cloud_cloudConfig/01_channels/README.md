# Channels (one plane at a time)

Scenario walkthroughs: [SCENARIOS.md](./SCENARIOS.md)  
Full matrix: [COVERAGE.md](./COVERAGE.md)  
Install cert + configure endpoint: [../HOW_TO_INSTALL_CERTIFICATE_AND_CONFIGURE_ENDPOINT.md](../HOW_TO_INSTALL_CERTIFICATE_AND_CONFIGURE_ENDPOINT.md)  
Already-installed cert (TLS): [../HOW_TO_USE_INSTALLED_CERTIFICATE.md](../HOW_TO_USE_INSTALLED_CERTIFICATE.md)

## Plain MQTT (lab)

| File | Updates |
|---|---|
| `01_control_commandResponse_mqtt.json` | control |
| `02_data_event_mqtt.json` | data |
| `03_management_event_mqtt.json` | management.event |
| `04_management_commandResponse_mqtt.json` | management.commandResponse |
| `05_control_enableLocalRest_true.json` | control local REST on |
| `06_clear_data_connections.json` | clear data |

## Secure MQTT TLS (files / installed)

| File | Plane |
|---|---|
| `07`–`10` | control / data / mgmt event / mgmt cmd — TLS files |
| `11`–`14` | data / control / mgmt event / mgmt cmd — installed cert |

## Cloud IoT — Azure / AWS

| File | Plane | type |
|---|---|---|
| `15` / `16` | mgmt event / cmd | `mqtt-Azure` |
| `17` / `18` | mgmt event / cmd | `mqtt-AWS` |
| `19` / `20` | control | Azure / AWS |
| `21` / `22` | control installed | Azure / AWS |
| `23` / `24` | data | AWS / Azure |
| `25` / `26` | data installed | AWS / Azure |
| `27` / `28` | mgmt installed | AWS |
| `29` / `30` | mgmt installed | Azure |

## Flags / clear

| File | Action |
|---|---|
| `31_control_enableLocalRest_false.json` | lock out local REST (control) |
| `32_management_enableLocalRest_false.json` | lock out local REST (mgmt) |
| `33_clear_management_event_connections.json` | clear mgmt events |
| `34_clear_control_connections.json` | clear control connections |

## Data transports (http / tcp / ws)

Use `../02_connection_types/` for `httpPost`, `tcpip-server`, `WEBSOCKET`.
