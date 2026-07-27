# PUT /cloud/cloudConfig — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Complex  
**Focus:** Top-level fields match; nested differs (FXR-only=2, FX9600-only=3 paths).

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`  
**Compare depth:** property paths up to 4 levels (schema only)

---

## Visual overview (where they diverge)

```text
PUT /cloud/cloudConfig
│
├─ SHARED (top-level)
│  └─ endpointConfig
│
├─ FXR 60/90 only (top-level)
│  └─ (none)
│
└─ FX9600 only (top-level)
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/cloudConfig"]
  SHARED["SHARED top<br/>endpointConfig"]
  FXR["FXR 60/90 only top<br/>(none)"]
  FX["FX9600 only top<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison (top-level)

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `endpointConfig` | yes | yes | shared (top-level) |

### Bucket summary (top-level)

| Bucket | Fields |
|---|---|
| **Shared** | `endpointConfig` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | *(none)* |

---

## Nested path deltas (schema)

Compared **29** shared paths · **2** FXR 60/90-only · **3** FX9600-only (depth ≤ 4).

| Bucket | Count | Sample paths |
|---|---|---|
| Shared nested | 29 | `endpointConfig`, `endpointConfig.control`, `endpointConfig.control.commandResponse`, `endpointConfig.control.commandResponse.connections`, `endpointConfig.control.commandResponse.connections.description`, `endpointConfig.control.commandResponse.connections.name`, `endpointConfig.control.commandResponse.connections.options`, `endpointConfig.control.commandResponse.connections.type`, `endpointConfig.data`, `endpointConfig.data.event`, `endpointConfig.data.event.connections`, `endpointConfig.data.event.connections.additionalOptions`, … +17 more |
| FXR 60/90 only nested | 2 | `endpointConfig.control.commandResponse.enableLocalRest`, `endpointConfig.management.commandResponse.enableLocalRest` |
| FX9600 only nested | 3 | `endpointConfig.control.commandResponse.connections.additionalOptions`, `endpointConfig.management.commandResponse.connections.additionalOptions`, `endpointConfig.management.event.connections.additionalOptions` |

### Notes

- Top-level: both only endpointConfig — wrappers match.
- FXR 60/90 only nested: enableLocalRest on control + management commandResponse.
- FX9600 only nested: additionalOptions on some control/management connections.
- Nearly aligned; keep PARTIAL for those small nested deltas.

---

## Verdict

**PARTIAL** — Top-level fields match; nested differs (FXR-only=2, FX9600-only=3 paths).
