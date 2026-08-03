# `PUT /cloud/cloudConfig` — situations

## What customers configure

| Plane | Purpose |
|---|---|
| **control** | Cloud sends commands; reader publishes responses (`cmd` / `rsp` topics) |
| **data** | Tag read events go to cloud |
| **management** | Heartbeats, errors, warnings, and management command/response |

## Simple story

Day-1 lab reader on one MQTT broker:

- control: subscribe `…/cmd`, publish `…/rsp`, keep local REST on  
- data: publish tag events to `…/tevents`  
- management: publish events to `…/mevents`, also allow management cmd/rsp  

That is `01_scenario_lab_mqtt_all_planes.json`.

## One sentence

**`cloudConfig` = import cloud endpoints for control, data, and management planes.**
