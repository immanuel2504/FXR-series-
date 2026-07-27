# GET /cloud/readerCapabilities — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Complex  
**Focus:** Top-level shared; nested details differ in OpenAPI.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/readerCapabilities
│
├─ SHARED
│  └─ capabilities
│
├─ FXR 60/90 only
│  └─ (none)
│
└─ FX9600 only
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["GET /cloud/readerCapabilities"]
  SHARED["SHARED<br/>capabilities"]
  FXR["FXR 60/90 only<br/>(none)"]
  FX["FX9600 only<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `capabilities` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `capabilities` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | *(none)* |

---

## Verdict

**PARTIAL** — Divergence:

Top-level fields shared; check nested OpenAPI if deeper diffs matter.
