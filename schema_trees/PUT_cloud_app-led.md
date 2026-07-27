# PUT /cloud/app-led — schema trees

**Recheck status:** DIFF  
**Priority:** P1  
**Issue:** FXR uses JSON body; FX9600 uses query parameters.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/app-led
│
├─ SHARED / same idea
│  ├─ color
│  ├─ seconds
│  └─ flash (same names, different location)
│
├─ FXR 60/90
│  └─ JSON body `{ color, flash, seconds }`
│
└─ FX9600
   └─ query params `color`, `seconds`, `flash`
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/app-led"]
  SHARED["SHARED / same idea<br/>color<br/>seconds<br/>flash (same names, different location)"]
  FXR["FXR 60/90<br/>JSON body `{ color, flash, seconds }`"]
  FX["FX9600<br/>query params `color`, `seconds`, `flash`"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `color` | yes | yes | shared / same idea |
| `seconds` | yes | yes | shared / same idea |
| `flash (same names, different location)` | yes | yes | shared / same idea |
| `JSON body `{ color, flash, seconds }`` | yes | no | FXR 60/90 |
| `query params `color`, `seconds`, `flash`` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `color`, `seconds`, `flash (same names, different location)` |
| **FXR 60/90** | `JSON body `{ color, flash, seconds }`` |
| **FX9600** | `query params `color`, `seconds`, `flash`` |

### Notes

- FXR 60/90 request: application/json `SetAppledRequest`.
- FX9600 request: no body — query string only.

---

## Normalize / adapter

Common: JSON body `{ color, flash, seconds }`. Adapter: FX9600 map body → query params.

---

## Verdict

**DIFF** — FXR uses JSON body; FX9600 uses query parameters.
