# GET /cloud/cableLossCompensation — schema trees

**Recheck status:** DIFF  
**Priority:** P0  
**Issue:** Port map modeling differs (patternProperties vs literal `<readPoint>` key).

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/cableLossCompensation
│
├─ SHARED / same idea
│  ├─ per-port `cableLength`
│  └─ per-port `cableLossPerHundredFt`
│
├─ FXR 60/90
│  └─ patternProperties `^[1-8]$` (ports 1–8)
│
└─ FX9600
   └─ property named `<readPoint>` (docs: ports 1..N)
```

```mermaid
flowchart TB
  ROOT["GET /cloud/cableLossCompensation"]
  SHARED["SHARED / same idea<br/>per-port `cableLength`<br/>per-port `cableLossPerHundredFt`"]
  FXR["FXR 60/90<br/>patternProperties `^[1-8]$` (ports 1–8)"]
  FX["FX9600<br/>property named `<readPoint>` (docs: ports 1..N)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `per-port `cableLength`` | yes | yes | shared / same idea |
| `per-port `cableLossPerHundredFt`` | yes | yes | shared / same idea |
| `patternProperties `^[1-8]$` (ports 1–8)` | yes | no | FXR 60/90 |
| `property named `<readPoint>` (docs: ports 1..N)` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `per-port `cableLength``, `per-port `cableLossPerHundredFt`` |
| **FXR 60/90** | `patternProperties `^[1-8]$` (ports 1–8)` |
| **FX9600** | `property named `<readPoint>` (docs: ports 1..N)` |

### Notes

- Same payload idea: map of port → `{ cableLength, cableLossPerHundredFt }`.
- FXR: `number`; FX9600 schema: `integer` (examples still numeric).
- FXR max 8 ports; FX9600 “upto max supported read points”.

---

## Normalize / adapter

Common: object map `{ "1": { cableLength, cableLossPerHundredFt }, ... }`. Treat `<readPoint>` as documentation placeholder for port keys.

---

## Verdict

**DIFF** — Port map modeling differs (patternProperties vs literal `<readPoint>` key).
