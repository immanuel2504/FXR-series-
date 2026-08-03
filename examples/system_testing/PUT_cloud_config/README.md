# PUT /cloud/config — test pack

```text
PUT_cloud_config/
├── README.md
├── scenario.md
├── 01_gpio_led/                 GPIO & LED building blocks
├── 02_data_connections/         Connection types (mqtt, http, tcp, …)
├── 03_global_settings/          batching, retention, management events
├── 04_customer_scenarios/       real site stories (start here)
│   ├── leds_and_gpio/
│   ├── data_delivery/
│   └── reliability_ops/
└── 05_bad_cases/                expect fail
```

## Start here (customer stories)

| Folder | Story examples |
|---|---|
| `04_customer_scenarios/leds_and_gpio/` | Dock LEDs, tag blink, cloud status, GPI interlock, alarm |
| `04_customer_scenarios/data_delivery/` | Day-1 MQTT, WMS HTTP, TLS MQTT, TCP, WebSocket, dual path |
| `04_customer_scenarios/reliability_ops/` | Batching, WAN retention, dataAck, fleet heartbeat, recommission |

**First three to try**
1. `04_customer_scenarios/leds_and_gpio/18_scenario_dock_door_leds.json`
2. `04_customer_scenarios/data_delivery/23_scenario_day1_mqtt_plus_leds.json` *(edit broker/topic)*
3. `04_customer_scenarios/leds_and_gpio/19_scenario_packing_tag_read_blink.json`

## Building blocks (learn fields)

| Folder | Use when |
|---|---|
| `01_gpio_led/` | Learning GPIO-LED fields alone |
| `02_data_connections/` | Learning each connection `type` |
| `03_global_settings/` | Learning batching / retention / heartbeat |
| `05_bad_cases/` | Confirm validation errors |

## Rule

At least one of `GPIO-LED` or `READER-GATEWAY` is required.

## Safety

- Change hosts, URLs, topics, cert paths before running  
- `02_data_connections/12_data_clear_connections.json` clears data links  
- Prefer a lab reader  
