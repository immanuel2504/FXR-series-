# PUT /cloud/apps/{appname}/pass-through — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Simple  
**Focus:** FX9600 only: `response`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/apps/{appname}/pass-through
│
├─ SHARED
│  ├─ command
│  └─ userapp
│
├─ FXR 60/90 only
│  └─ (none)
│
└─ FX9600 only
   └─ response
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/apps/{appname}/pass-through"]
  SHARED["SHARED<br/>command<br/>userapp"]
  FXR["FXR 60/90 only<br/>(none)"]
  FX["FX9600 only<br/>response"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `command` | yes | yes | shared |
| `response` | no | yes | FX9600 only |
| `userapp` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `command`, `userapp` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | `response` |

---

## Verdict

**PARTIAL** — Divergence:

1. **FX9600 only:** `response`
