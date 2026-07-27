# PUT /cloud/ntpServer — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Simple  
**Focus:** FXR 60/90 only: `server1`, `server2`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/ntpServer
│
├─ SHARED
│  └─ server
│
├─ FXR 60/90 only
│  ├─ server1
│  └─ server2
│
└─ FX9600 only
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/ntpServer"]
  SHARED["SHARED<br/>server"]
  FXR["FXR 60/90 only<br/>server1<br/>server2"]
  FX["FX9600 only<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `server` | yes | yes | shared |
| `server1` | yes | no | FXR 60/90 only |
| `server2` | yes | no | FXR 60/90 only |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `server` |
| **FXR 60/90 only** | `server1`, `server2` |
| **FX9600 only** | *(none)* |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `server1`, `server2`
