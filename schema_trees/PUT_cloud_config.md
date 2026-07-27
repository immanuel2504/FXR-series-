# PUT /cloud/config — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Complex  
**Focus:** FX9600 only: `xml`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/config
│
├─ SHARED
│  ├─ GPIO-LED
│  └─ READER-GATEWAY
│
├─ FXR 60/90 only
│  └─ (none)
│
└─ FX9600 only
   └─ xml
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/config"]
  SHARED["SHARED<br/>GPIO-LED<br/>READER-GATEWAY"]
  FXR["FXR 60/90 only<br/>(none)"]
  FX["FX9600 only<br/>xml"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `GPIO-LED` | yes | yes | shared |
| `READER-GATEWAY` | yes | yes | shared |
| `xml` | no | yes | FX9600 only |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `GPIO-LED`, `READER-GATEWAY` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | `xml` |

---

## Verdict

**PARTIAL** — Divergence:

1. **FX9600 only:** `xml`
