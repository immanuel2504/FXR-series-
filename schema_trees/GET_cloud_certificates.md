# GET /cloud/certificates — schema trees

**Recheck status:** DIFF  
**Priority:** P0  
**Issue:** FXR returns array; FX9600 schema is a single object (same item fields).

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/certificates
│
├─ SHARED / same idea
│  ├─ name
│  ├─ type
│  ├─ installTime
│  ├─ issuerName
│  ├─ publickey
│  ├─ serial
│  ├─ subjectName
│  ├─ validityStart
│  └─ validityEnd
│
├─ FXR 60/90
│  └─ response type = array of cert objects
│
└─ FX9600
   └─ response type = single cert object
```

```mermaid
flowchart TB
  ROOT["GET /cloud/certificates"]
  SHARED["SHARED / same idea<br/>name<br/>type<br/>installTime<br/>issuerName<br/>publickey<br/>serial<br/>… +3"]
  FXR["FXR 60/90<br/>response type = array of cert objects"]
  FX["FX9600<br/>response type = single cert object"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `name` | yes | yes | shared / same idea |
| `type` | yes | yes | shared / same idea |
| `installTime` | yes | yes | shared / same idea |
| `issuerName` | yes | yes | shared / same idea |
| `publickey` | yes | yes | shared / same idea |
| `serial` | yes | yes | shared / same idea |
| `subjectName` | yes | yes | shared / same idea |
| `validityStart` | yes | yes | shared / same idea |
| `validityEnd` | yes | yes | shared / same idea |
| `response type = array of cert objects` | yes | no | FXR 60/90 |
| `response type = single cert object` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `name`, `type`, `installTime`, `issuerName`, `publickey`, `serial`, `subjectName`, `validityStart`, `validityEnd` |
| **FXR 60/90** | `response type = array of cert objects` |
| **FX9600** | `response type = single cert object` |

### Notes

- Item/object field names align.
- Need array vs object adapter for a common client.

---

## Normalize / adapter

Common: always `CertInfo[]`. Adapter: FX9600 wrap object → `[object]` (or document single-cert quirk).

---

## Verdict

**DIFF** — FXR returns array; FX9600 schema is a single object (same item fields).
