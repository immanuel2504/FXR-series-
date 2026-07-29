# GET /cloud/app-led — schema trees

**Recheck status:** DIFF  
**Priority:** P1  
**Issue:** Response shape differs: FXR object vs FX9600 string enum.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/app-led
│
├─ SHARED / same idea
│  └─ (none)
│
├─ FXR 60/90
│  └─ status (object field)
│
└─ FX9600
   └─ body is string enum DEFAULT | NON_DEFAULT
```

```mermaid
flowchart TB
  ROOT["GET /cloud/app-led"]
  SHARED["SHARED / same idea<br/>(none)"]
  FXR["FXR 60/90<br/>status (object field)"]
  FX["FX9600<br/>body is string enum DEFAULT | NON_DEFAULT"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `status (object field)` | yes | no | FXR 60/90 |
| `body is string enum DEFAULT | NON_DEFAULT` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | *(none)* |
| **FXR 60/90** | `status (object field)` |
| **FX9600** | `body is string enum DEFAULT | NON_DEFAULT` |

### Notes

- FXR 60/90: `200` → `{ status }` (object).
- FX9600: `200` → `string` enum `DEFAULT` | `NON_DEFAULT` (text/html in OpenAPI).

---

## Normalize / adapter

Common: return `{ "status": "DEFAULT"|"NON_DEFAULT" }`. Adapter: FX9600 wrap string → object; FXR unwrap/map `status`.

---

## Verdict

**DIFF** — Response shape differs: FXR object vs FX9600 string enum.
