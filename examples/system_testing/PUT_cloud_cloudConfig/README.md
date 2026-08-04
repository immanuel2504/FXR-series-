# Learn `PUT /cloud/cloudConfig`

Schema: `SetImportcloudconfigRequest` — **`endpointConfig` required**.

```text
endpointConfig
├── control.commandResponse      cloud commands in / responses out (+ enableLocalRest)
├── data.event                   tag read events out
├── management.commandResponse   management commands (+ enableLocalRest)
└── management.event             management/heartbeat events out
```

Selective merge: only sections you send are updated; omitted sections stay as-is.

## vs `PUT /cloud/config`

| | `PUT /cloud/config` | `PUT /cloud/cloudConfig` |
|---|---|---|
| GPIO-LED | yes | no |
| Data events | yes (`READER-GATEWAY`) | yes (`data.event`) |
| Control cloud channel | no | yes |
| Management cloud channels | partial (events via managementEventConfig content) | yes (endpoints) |
| Required | GPIO-LED and/or READER-GATEWAY | `endpointConfig` |

## Folder layout

```text
PUT_cloud_cloudConfig/
├── HOW_TO_INSTALL_CERTIFICATE_AND_CONFIGURE_ENDPOINT.md  install cert → update endpoint
├── HOW_TO_USE_INSTALLED_CERTIFICATE.md   already-installed cert (TLS) details
├── 01_channels/              one plane at a time
├── 02_connection_types/      data.event transport types
├── 03_customer_scenarios/
│   ├── day1_full_stack/
│   ├── control_plane/
│   ├── data_plane/
│   └── management_plane/
└── 04_bad_cases/
```

Install cert + configure endpoint: [HOW_TO_INSTALL_CERTIFICATE_AND_CONFIGURE_ENDPOINT.md](./HOW_TO_INSTALL_CERTIFICATE_AND_CONFIGURE_ENDPOINT.md)  
TLS with installed cert (detail): [HOW_TO_USE_INSTALLED_CERTIFICATE.md](./HOW_TO_USE_INSTALLED_CERTIFICATE.md)  
Push tag data over TCP: [`../TCP_simple_setup/SIMPLE_TCP_SETUP.md`](../TCP_simple_setup/SIMPLE_TCP_SETUP.md)

## Start here

1. `03_customer_scenarios/control_plane/11_scenario_local_rest_plus_mqtt_control.json`  
2. `03_customer_scenarios/data_plane/21_scenario_tags_to_site_mqtt.json`  
3. `03_customer_scenarios/day1_full_stack/01_scenario_lab_mqtt_all_planes.json` *(edit broker/topics)*  

## Safety

- Edit hostnames, topics, clientIds, cert paths before running  
- This can replace whole channel connection lists for sections you send  
- Prefer a lab reader  
