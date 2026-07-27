# PUT /cloud/stop — schema trees

**Recheck status:** DIFF  
**Priority:** P1  
**Issue:** FXR optional `{ scanType: [ble|rfid] }`; FX9600 empty body (RFID stop only).

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/stop
│
├─ SHARED / same idea
│  └─ operation stops RFID inventory (default)
│
├─ FXR 60/90
│  └─ request `scanType` array enum `ble` | `rfid`
│
└─ FX9600
   └─ no request body schema
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/stop"]
  SHARED["SHARED / same idea<br/>operation stops RFID inventory (default)"]
  FXR["FXR 60/90<br/>request `scanType` array enum `ble` | `rfid`"]
  FX["FX9600<br/>no request body schema"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `operation stops RFID inventory (default)` | yes | yes | shared / same idea |
| `request `scanType` array enum `ble` | `rfid`` | yes | no | FXR 60/90 |
| `no request body schema` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `operation stops RFID inventory (default)` |
| **FXR 60/90** | `request `scanType` array enum `ble` | `rfid`` |
| **FX9600** | `no request body schema` |

### Notes

- FXR can stop BLE and/or RFID; FX9600 OpenAPI is RFID-only stop.

---

## Normalize / adapter

Common: optional `{ scanType?: ["rfid"|"ble"] }` default `["rfid"]`. Adapter: drop/ignore on FX9600; reject `ble` if unsupported.

---

## Verdict

**DIFF** — FXR optional `{ scanType: [ble|rfid] }`; FX9600 empty body (RFID stop only).
