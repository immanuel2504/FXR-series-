# PUT /cloud/apps/{appname}/uninstall — schema trees

**Recheck status:** DIFF  
**Priority:** P2  
**Issue:** Same as start/stop: FXR optional body `{ appname }` vs FX9600 path-only.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/apps/{appname}/uninstall
│
├─ SHARED / same idea
│  └─ path param `appname`
│
├─ FXR 60/90
│  └─ request body field `appname`
│
└─ FX9600
   └─ no request body
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/apps/{appname}/uninstall"]
  SHARED["SHARED / same idea<br/>path param `appname`"]
  FXR["FXR 60/90<br/>request body field `appname`"]
  FX["FX9600<br/>no request body"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `path param `appname`` | yes | yes | shared / same idea |
| `request body field `appname`` | yes | no | FXR 60/90 |
| `no request body` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `path param `appname`` |
| **FXR 60/90** | `request body field `appname`` |
| **FX9600** | `no request body` |

### Notes

- Same pattern as start/stop.

---

## Normalize / adapter

Common: path-only. Adapter: ignore FXR body on REST.

---

## Verdict

**DIFF** — Same as start/stop: FXR optional body `{ appname }` vs FX9600 path-only.
