# PUT /cloud/apps/{appname}/autostart — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Simple  
**Focus:** FXR 60/90 only: `appname`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/apps/{appname}/autostart
│
├─ SHARED
│  └─ autostart
│
├─ FXR 60/90 only
│  └─ appname
│
└─ FX9600 only
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/apps/{appname}/autostart"]
  SHARED["SHARED<br/>autostart"]
  FXR["FXR 60/90 only<br/>appname"]
  FX["FX9600 only<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `appname` | yes | no | FXR 60/90 only |
| `autostart` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `autostart` |
| **FXR 60/90 only** | `appname` |
| **FX9600 only** | *(none)* |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `appname`
