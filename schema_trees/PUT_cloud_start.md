# PUT /cloud/start — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Simple  
**Focus:** FXR 60/90 only: `applyImpinjGen2X`, `scanType`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/start
│
├─ SHARED
│  └─ doNotPersistState
│
├─ FXR 60/90 only
│  ├─ applyImpinjGen2X
│  └─ scanType
│
└─ FX9600 only
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/start"]
  SHARED["SHARED<br/>doNotPersistState"]
  FXR["FXR 60/90 only<br/>applyImpinjGen2X<br/>scanType"]
  FX["FX9600 only<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `applyImpinjGen2X` | yes | no | FXR 60/90 only |
| `doNotPersistState` | yes | yes | shared |
| `scanType` | yes | no | FXR 60/90 only |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `doNotPersistState` |
| **FXR 60/90 only** | `applyImpinjGen2X`, `scanType` |
| **FX9600 only** | *(none)* |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `applyImpinjGen2X`, `scanType`
