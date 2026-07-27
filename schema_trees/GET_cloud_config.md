# GET /cloud/config — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Complex  
**Focus:** FX9600 only: `xml` · nested deltas: FXR=10 / FX9600=148 paths

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`  
**Compare depth:** property paths up to 4 levels (schema only)

---

## Visual overview (where they diverge)

```text
GET /cloud/config
│
├─ SHARED (top-level)
│  ├─ GPIO-LED
│  └─ READER-GATEWAY
│
├─ FXR 60/90 only (top-level)
│  └─ (none)
│
└─ FX9600 only (top-level)
   └─ xml
```

```mermaid
flowchart TB
  ROOT["GET /cloud/config"]
  SHARED["SHARED top<br/>GPIO-LED<br/>READER-GATEWAY"]
  FXR["FXR 60/90 only top<br/>(none)"]
  FX["FX9600 only top<br/>xml"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison (top-level)

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `GPIO-LED` | yes | yes | shared (top-level) |
| `READER-GATEWAY` | yes | yes | shared (top-level) |
| `xml` | no | yes | FX9600 only |

### Bucket summary (top-level)

| Bucket | Fields |
|---|---|
| **Shared** | `GPIO-LED`, `READER-GATEWAY` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | `xml` |

---

## Nested path deltas (schema)

Compared **71** shared paths · **10** FXR 60/90-only · **148** FX9600-only (depth ≤ 4).

| Bucket | Count | Sample paths |
|---|---|---|
| Shared nested | 71 | `GPIO-LED`, `READER-GATEWAY`, `READER-GATEWAY.batching`, `READER-GATEWAY.batching.maxPayloadSizePerReport`, `READER-GATEWAY.batching.reportingInterval`, `READER-GATEWAY.endpointConfig`, `READER-GATEWAY.endpointConfig.control`, `READER-GATEWAY.endpointConfig.control.commandResponse`, `READER-GATEWAY.endpointConfig.control.commandResponse.connections`, `READER-GATEWAY.endpointConfig.data`, `READER-GATEWAY.endpointConfig.data.event`, `READER-GATEWAY.endpointConfig.data.event.connections`, … +59 more |
| FXR 60/90 only nested | 10 | `READER-GATEWAY.endpointConfig.data.batching`, `READER-GATEWAY.endpointConfig.data.batching.maxPayloadSizePerReport`, `READER-GATEWAY.endpointConfig.data.batching.reportingInterval`, `READER-GATEWAY.endpointConfig.data.retention`, `READER-GATEWAY.endpointConfig.data.retention.maxEventRetentionTimeInMin`, `READER-GATEWAY.endpointConfig.data.retention.maxNumEvents`, `READER-GATEWAY.endpointConfig.data.retention.throttle`, `READER-GATEWAY.endpointConfig.management.commandResponse.enableLocalRest`, `READER-GATEWAY.managementEventConfig.errors.reader_gateway`, `READER-GATEWAY.managementEventConfig.warnings.reader_gateway` |
| FX9600 only nested | 148 | `GPIO-LED.CLOUD_CONNECT`, `GPIO-LED.CLOUD_CONNECT.blink`, `GPIO-LED.CLOUD_CONNECT.blink.DURATION`, `GPIO-LED.CLOUD_CONNECT.blink.OFF`, `GPIO-LED.CLOUD_CONNECT.blink.ON`, `GPIO-LED.CLOUD_CONNECT.color`, `GPIO-LED.CLOUD_CONNECT.conditions`, `GPIO-LED.CLOUD_CONNECT.conditions.operands`, `GPIO-LED.CLOUD_CONNECT.conditions.operator`, `GPIO-LED.CLOUD_CONNECT.led`, `GPIO-LED.CLOUD_CONNECT.pin`, `GPIO-LED.CLOUD_CONNECT.postActionColor`, … +136 more |

### Notes

- Top-level: shared `GPIO-LED`, `READER-GATEWAY`; FX9600 adds `xml`.
- Nested: FX9600 expands `GPIO-LED` with many named events (CLOUD_CONNECT, CLOUD_DISCONNECT, ...).
- Nested FXR-only under `READER-GATEWAY`: endpointConfig.data.batching/retention, enableLocalRest, managementEventConfig.*.reader_gateway.

---

## Verdict

**PARTIAL** — FX9600 only: `xml` · nested deltas: FXR=10 / FX9600=148 paths
