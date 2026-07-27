# DELETE /cloud/certificates/{certname} — schema trees

**Recheck status:** DIFF  
**Priority:** P0  
**Issue:** `type` is query param on FXR vs JSON body on FX9600.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
DELETE /cloud/certificates/{certname}
│
├─ SHARED / same idea
│  ├─ path `certname`
│  └─ field name `type`
│
├─ FXR 60/90
│  └─ query parameter `type`
│
└─ FX9600
   └─ request body `{ type }`
```

```mermaid
flowchart TB
  ROOT["DELETE /cloud/certificates/{certname}"]
  SHARED["SHARED / same idea<br/>path `certname`<br/>field name `type`"]
  FXR["FXR 60/90<br/>query parameter `type`"]
  FX["FX9600<br/>request body `{ type }`"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `path `certname`` | yes | yes | shared / same idea |
| `field name `type`` | yes | yes | shared / same idea |
| `query parameter `type`` | yes | no | FXR 60/90 |
| `request body `{ type }`` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `path `certname``, `field name `type`` |
| **FXR 60/90** | `query parameter `type`` |
| **FX9600** | `request body `{ type }`` |

### Notes

- Same semantic: which certificate type to delete.
- Location of `type` differs (query vs body).

---

## Normalize / adapter

Common: query `?type=` (REST-friendly) or always body. Adapter maps between query ↔ body per device.

---

## Verdict

**DIFF** — `type` is query param on FXR vs JSON body on FX9600.
