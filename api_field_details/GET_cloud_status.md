# GET /cloud/status — notes

**Status:** PARTIAL (RESPONSE)  
**Complexity:** Medium  
**Sources:** `FXR90-rest-api.yaml` + `openapi (2).json`

---

## Confirmed RESPONSE diff tree

```text
GET /cloud/status
- response body
   |
   +-- SHARED
   |   |- antennas           (port map → connected|disconnected)
   |   |- cpu                (system, user)
   |   |- flash              (platform / readerConfig / readerData / rootFileSystem: free|total|used)
   |   |- interfaceConnectionStatus.data[]  (interface, description, connectionStatus, connectionError)
   |   |- ntp                (offset, reach)   << FX9600 also allows "NOT_CONFIGURED"
   |   |- powerNegotiation, powerSource
   |   |- radioConnection, ram, systemTime, temperature, uptime
   |   `- radio activity field  << spelling differs (see below)
   |
   +-- FXR 60/90 only
   |   |- ble                (scanState, scanStartTime, beaconCounts)
   |   |- impinjGen2X        (active, feature)
   |   `- radioActivity      (correct spelling)
   |
   +-- FX9600 only
   |   |- imageDownloadProgress
   |   |- overallUpdateProgress
   |   |- updateProgressDetails  (applications, os, platform, radioFirmware, rootFileSystem)
   |   |- status                 (e.g. rebooting)
   |   `- radioActivitiy         (typo spelling of radioActivity)
   |
   `-- Shape notes
       |- antennas ports: FXR 1–8 ; FX9600 0–13 (+ unknown enum)
       `- Excel oneOf#N on cpu/flash/ntp/… = nullable OpenAPI noise, not missing fields
```

---

## Full trees

- [FXR full tree](GET_cloud_status_FXR_tree.md)
- [FX9600 full tree](GET_cloud_status_FX9600_tree.md)

---

## What is NOT the issue (Excel noise)

1. **`cpu.system[oneOf#0]` / `flash.*.*[oneOf#0]` / nested `ntp…[oneOf#0]`** — nullable/`oneOf` expansion; same fields exist on both.  
2. **Shared flash/cpu/ram/interface paths listed only on one side** — extractor artifact, not product gaps.

---

## Field buckets (Excel row)

| Bucket | Fields |
|---|---|
| **Shared** | `cpu`, `flash`, `interfaceConnectionStatus`, `powerSource`, `radioConnection`, `ram`, `systemTime`, `temperature`, `uptime` |
| **FXR only** | `ble`, `impinjGen2X` |
| **FX9600 only** | `imageDownloadProgress`, `overallUpdateProgress`, `updateProgressDetails`, `status` |
| **Schema deltas (both sides, different contract)** | `antennas` indexes/enums; `ntp` object vs `oneOf`; `radioActivity` vs `radioActivitiy` (+ `unknown`); `number` vs `integer`; `powerNegotiation` free string vs enum |

---

## Verdict

**PARTIAL** — common health/status core; common client must:

1. Map **`radioActivity` ↔ `radioActivitiy`** (and accept FX9600 `unknown`)
2. Treat **`ble` / `impinjGen2X`** as FXR-optional
3. Treat **update progress + `status`** as FX9600-optional
4. Normalize **antenna ports** (FXR 1–8 vs FX9600 0–13) and **`ntp`** (`object` vs `oneOf` / `NOT_CONFIGURED`)
5. Ignore **`number` vs `integer`** as non-blocking for JSON clients
