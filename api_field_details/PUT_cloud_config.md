# PUT /cloud/config — clear notes

**Recheck status:** PARTIAL  
**Side:** REQUEST  
**Sources:** `FXR90-rest-api.yaml` + `openapi (2).json`

---

## Schema trees (both devices)

### FXR 60/90

```text
PUT /cloud/config  (REQUEST) — FXR 60/90
body
|- GPIO-LED
|  |- GPODefaults
|  |- LEDDefaults
|  `- events -> action[]
|     |- shared events: CLOUD_CONNECT, CLOUD_DISCONNECT, GPI_1_H, GPI_1_L, GPI_2_H, GPI_2_L, RADIO_START, RADIO_STOP, TAG_READ
|     `- FXR-only events: GPI_3_H, GPI_3_L, GPI_4_H, GPI_4_L
|        each action: type, pin/led, state, blink, conditions, ...
|
`- READER-GATEWAY
   |- batching / retention
   |- endpointConfig
   |  |- control.commandResponse.connections[]
   |  |- data.event.connections[]
   |  `- management.commandResponse / event.connections[]
   |     (+ FXR extras possible: enableLocalRest, dataAck family)
   `- managementEventConfig
```

### FX9600

```text
PUT /cloud/config  (REQUEST) — FX9600
body
|- xml                              << FX9600 only
|
|- GPIO-LED
|  |- GPODefaults
|  |- LEDDefaults
|  |- GPIDebounce                   << FX9600 only
|  `- events -> action[]
|     |- shared events: CLOUD_CONNECT, CLOUD_DISCONNECT, GPI_1_H, GPI_1_L, GPI_2_H, GPI_2_L, RADIO_START, RADIO_STOP, TAG_READ
|     `- FX9600-only events: (none)
|        each action: type, pin/led, state, blink, conditions, ...
|
`- READER-GATEWAY
   |- batching / retention
   |- endpointConfig
   |  |- control / data / management connections[]
   |     (+ FX9600 extras possible: basicAuth, retain, URL family)
   `- managementEventConfig
```

### Diff highlights

| Item | FXR | FX9600 |
|---|---|---|
| Top-level `xml` | no | **yes** |
| `GPIO-LED.GPIDebounce` | no | yes |
| Shared GPIO events | CLOUD_CONNECT, CLOUD_DISCONNECT, GPI_1_H, GPI_1_L, GPI_2_H, GPI_2_L, RADIO_START, RADIO_STOP, TAG_READ | same |
| FXR-only GPIO events | GPI_3_H, GPI_3_L, GPI_4_H, GPI_4_L | — |
| FX9600-only GPIO events | — | none |
| Action fields | type / pin / state / blink / conditions | same idea |
| READER-GATEWAY | MQTT/endpoint core | MQTT/endpoint core + some extras |

---

## Issue (simple)

Same request sections: **GPIO-LED** + **READER-GATEWAY**.

Real differences:
1. FX9600: top-level **`xml`**; **`GPIDebounce`**
2. GPIO event port coverage differs (FXR has extra GPI_3/GPI_4 if listed above)
3. READER-GATEWAY nested extras follow the cloudConfig pattern (shared MQTT core)

Huge Excel `anyOf#N` lists are **noise**.

---

## Verdict

**PARTIAL** — shared config model; small Applies-to deltas.
