# GET /cloud/readerCapabilities — notes

**Status:** PARTIAL (RESPONSE)  
**Complexity:** Medium  
**Sources:** `FXR90-rest-api.yaml` + `openapi (2).json` (`getReaderCapabilites`)

---

## Confirmed RESPONSE diff tree

```text
GET /cloud/readerCapabilities
- response body
   |
   +-- SHARED
   |   `- capabilities
   |      |- antennas[]            (port, type)
   |      |- apiSupported
   |      |- app LED colors field  << name casing differs (see below)
   |      |- asyncManagementEventsSupported, beepersSupported, clockSupport
   |      |- daAppPackageFormat, daAppsSupported, daLanguageBindings
   |      |- directionalitySupported
   |      |- endpointTypesSupported[]  (type, SSL, auth, batching, dataOnly, retention)
   |      |- externalSerialPort, keypadSupport, llrpSupported
   |      |- maxAppLEDs, maxDataEndpoints, maxNumOperationsInAccessSequence, maxNumPreFilters
   |      |- messageFormatsSupported
   |      |- networkInterfaces[]   (type, internal, ipStack, ipAssignment, 802.1x)
   |      |- numGPIs, numGPOs
   |      |- restAPISupported, rssiFilterSupported
   |      |- supportedDisplayType, supportedPowerSource, supportedTagDataFormat
   |      |- tagLocationingSupported, triggers
   |
   +-- FXR 60/90 only (real)
   |   `- capabilities.networkInterfaces[]
   |      |- NetworkType           (AUTO | LTE | NR5G)
   |      |- supportedSim          (Physical SIM | Embedded SIM)
   |      `- type enum includes WAN
   |
   +-- Shape / naming deltas (same idea, different contract)
   |   |- apiSupported.versions
   |   |     FXR     = array[{ version, documentation }]
   |   |     FX9600  = object{ version, documentation }
   |   `- appLEDColors (FXR)  vs  appLedColors (FX9600)
   |
   `-- Enum / value notes (same field names)
       |- antennas[].type: external|internal  vs  EXTERNAL|INTERNAL
       |- supportedDisplayType: FXR adds HDMI
       `- supportedPowerSource: FXR adds POWERBRICK
```

---

## What is NOT the issue (Excel noise)

These look like Only-FXR / Only-FX9600 in Excel but are **not** separate product gaps:

1. **`foo` vs `foo[]`** — same array field; OpenAPI path extractor noise.  
2. **`apiSupported.versions[].documentation` vs `…versions.documentation`** — same keys; the real issue is **array vs object**, not missing docs fields.  
3. **Most capability flags and nested endpoint/antenna paths** — shared on both.

---

## Field buckets (client-facing)

| Bucket | Fields |
|---|---|
| **Shared** | Almost all `capabilities.*` (GPIO counts, LLRP, endpoints, antennas, networkInterfaces core, feature flags, formats, triggers, …) |
| **FXR only** | `networkInterfaces[].NetworkType`, `networkInterfaces[].supportedSim`, WAN in `networkInterfaces[].type` |
| **Shape/name** | `apiSupported.versions` **array** (FXR) vs **object** (FX9600); `appLEDColors` vs `appLedColors` |
| **Enum extras** | FXR: `HDMI`, `POWERBRICK`; antenna type case differs |

---

## Full trees

- [FXR full tree](GET_cloud_readerCapabilities_FXR_tree.md)
- [FX9600 full tree](GET_cloud_readerCapabilities_FX9600_tree.md)

---

## Verdict

**PARTIAL is correct** — shared capabilities model, but a common client must normalize:

1. **`apiSupported.versions`**: array ↔ single object  
2. **`appLEDColors` / `appLedColors`**: casing  
3. **WAN / SIM / NetworkType**: FXR-only cellular extras on `networkInterfaces[]`  
4. Optional: antenna type case + a few enum extras (`HDMI`, `POWERBRICK`)
