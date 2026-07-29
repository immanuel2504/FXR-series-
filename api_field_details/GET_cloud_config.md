# GET /cloud/config — schema trees

**Recheck status:** PARTIAL  
**Side:** RESPONSE  
**Sources:** `FXR90-rest-api.yaml` (`GetConfigResponse`) + `openapi (2).json` (`readerConfigResponse`)

---

## Schema trees (both devices)

### FXR 60/90

```text
GET /cloud/config  (RESPONSE)
`- body
   |- GPIO-LED                    << present, but GET schema is thin
   |  `- (often "NOT_CONFIGURED" string, or object)
   |     (full event map lives in GPIOLEDConfig for PUT;
   |      GET OpenAPI does not expand events like FX9600)
   |
   `- READER-GATEWAY
      |- batching                 (object OR array)
      |- retention                (object OR array)
      |- endpointConfig
      |  |- control.commandResponse.connections[]
      |  |- data
      |  |  |- batching           << FXR nested here too
      |  |  |- retention          << FXR nested here too
      |  |  `- event.connections[]  (may include dataAck)
      |  `- management
      |     |- commandResponse
      |     |  |- enableLocalRest << FXR only
      |     |  `- connections[]
      |     `- event.connections[]
      `- managementEventConfig
         |- errors / warnings / heartbeat / gpiEvents / gpoEvents / ...
         `- (includes reader_gateway flags on FXR)
```

### FX9600

```text
GET /cloud/config  (RESPONSE)
`- body
   |- xml                         << FX9600 only
   |
   |- GPIO-LED                    << fully expanded in schema
   |  |- GPODefaults / LEDDefaults / GPIDebounce
   |  |- CLOUD_CONNECT[]
   |  |- CLOUD_DISCONNECT[]
   |  |- GPI_1_H[] / GPI_1_L[] / GPI_2_H[] / GPI_2_L[]
   |  |- TAG_READ[] / RADIO_START[] / RADIO_STOP[]
   |  `- (each event = actions: type, pin, state, blink, conditions, ...)
   |
   `- READER-GATEWAY
      |- batching
      |- retention
      |- endpointConfig
      |  |- control.commandResponse.connections[]
      |  |- data.event.connections[]
      |  `- management.commandResponse/event.connections[]
      `- managementEventConfig
         `- errors / warnings / heartbeat / ...
```

### Diff highlights on the trees

| Mark | Meaning |
|---|---|
| `xml` | FX9600 only |
| Rich `GPIO-LED` event tree | Documented in detail on FX9600 GET; thin on FXR GET schema |
| `enableLocalRest`, nested data batching/retention, `dataAck` | FXR-leaning under READER-GATEWAY |
| `READER-GATEWAY` MQTT/endpoint core | Shared idea on both |

---

## Simple verdict

Same top-level idea: **`GPIO-LED` + `READER-GATEWAY`**.  
FX9600 adds **`xml`** and a **much more detailed GPIO-LED tree**.  
FXR has some **extra READER-GATEWAY nested fields**.  
Excel’s huge path list is mostly GPIO-LED event expansion + `anyOf` noise.
