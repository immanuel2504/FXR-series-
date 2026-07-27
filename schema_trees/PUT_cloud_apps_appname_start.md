# PUT /cloud/apps/{appname}/start — schema trees

**Recheck status:** DIFF  
**Priority:** P2  
**Issue:** FXR optional JSON `{ appname }` (MQTT); FX9600 path-only, no body schema.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/apps/{appname}/start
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
  ROOT["PUT /cloud/apps/{appname}/start"]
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

- Both identify the app via path `{appname}`.
- FXR body `appname` is for MQTT parity; not required for local REST.

---

## Normalize / adapter

Common: path-only. Adapter: ignore FXR body on REST; include `appname` only for MQTT.

---

## Verdict

**DIFF** — FXR optional JSON `{ appname }` (MQTT); FX9600 path-only, no body schema.
