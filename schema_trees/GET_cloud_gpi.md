# GET /cloud/gpi — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Simple  
**Focus:** FXR 60/90 only: `4`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/gpi
│
├─ SHARED
│  ├─ 1
│  ├─ 2
│  └─ 3
│
├─ FXR 60/90 only
│  └─ 4
│
└─ FX9600 only
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["GET /cloud/gpi"]
  SHARED["SHARED<br/>1<br/>2<br/>3"]
  FXR["FXR 60/90 only<br/>4"]
  FX["FX9600 only<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `1` | yes | yes | shared |
| `2` | yes | yes | shared |
| `3` | yes | yes | shared |
| `4` | yes | no | FXR 60/90 only |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `1`, `2`, `3` |
| **FXR 60/90 only** | `4` |
| **FX9600 only** | *(none)* |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `4`
