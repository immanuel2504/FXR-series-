# PUT /cloud/apps/install — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Medium  
**Focus:** FXR 60/90 cert/key fields vs FX9600 `timeouts` (+ different `retry` shapes)

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

**Required (both):** `url`, `filename`, `authenticationType`

---

## Visual overview (where they diverge)

```text
PUT /cloud/apps/install  (request body)
│
├─ SHARED CORE
│  ├─ url*
│  ├─ filename*
│  ├─ authenticationType*  enum: NONE | BASIC
│  ├─ options { username*, password* }     # when BASIC
│  ├─ verifyPeer, verifyHost
│  ├─ CACertificateFileLocation
│  ├─ CACertificateFileContent
│  └─ headers                             # both accept; FX9600 docs Authorization
│
├─ SHARED NAME, DIFFERENT SHAPE
│  └─ retry
│     ├─ FXR 60/90: { count, delayInSec }
│     └─ FX9600:  { type, policy.retries, policy.wait.min/max }
│
├─ FXR 60/90 only  (client / installed cert + key material)
│  ├─ publicKeyFileLocation
│  ├─ publicKeyFileContent
│  ├─ privateKeyFileLocation
│  ├─ privateKeyFileContent
│  ├─ installedCertificateType
│  └─ installedCertificateName
│
└─ FX9600 only  (download timing)
   └─ timeouts
      ├─ connection
      └─ read
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/apps/install"]

  SHARED["SHARED CORE<br/>url · filename · authenticationType<br/>options · verify* · CA cert · headers"]
  RETRY["retry — same name, different shape"]
  FXR["FXR 60/90 only<br/>public/private key files<br/>installedCertificate*"]
  FX["FX9600 only<br/>timeouts.connection<br/>timeouts.read"]

  ROOT --> SHARED
  ROOT --> RETRY
  ROOT --> FXR
  ROOT --> FX

  RETRY --> RFXR["FXR 60/90: count, delayInSec"]
  RETRY --> RFX["FX9600: type + policy.wait"]
```

## Field comparison

| Field | FXR | FX9600 | Notes |
|---|---|---|---|
| `url` | yes* | yes* | shared |
| `filename` | yes* | yes* | shared |
| `authenticationType` | yes* | yes* | `NONE` \| `BASIC` |
| `options.username` / `password` | yes | yes | when BASIC |
| `verifyPeer` / `verifyHost` | yes | yes | shared |
| `CACertificateFileLocation` | yes | yes | shared (server trust) |
| `CACertificateFileContent` | yes | yes | shared (server trust) |
| `headers` | yes | yes | FX9600 docs `Authorization` |
| `retry` | yes | yes | **different nested shape** |
| `retry.count` / `delayInSec` | yes | no | FXR 60/90 only |
| `retry.type` / `policy.*` | no | yes | FX9600 only |
| `publicKeyFileLocation` | yes | no | FXR 60/90 only |
| `publicKeyFileContent` | yes | no | FXR 60/90 only |
| `privateKeyFileLocation` | yes | no | FXR 60/90 only |
| `privateKeyFileContent` | yes | no | FXR 60/90 only |
| `installedCertificateType` | yes | no | FXR 60/90 only |
| `installedCertificateName` | yes | no | FXR 60/90 only |
| `timeouts` | no | yes | FX9600 only |
| `timeouts.connection` | no | yes | FX9600 only |
| `timeouts.read` | no | yes | FX9600 only |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `url`, `filename`, `authenticationType`, `options`, `verifyHost`, `verifyPeer`, `CACertificateFileLocation`, `CACertificateFileContent`, `headers`, `retry` (name only) |
| **FXR 60/90 only** | `publicKey*`, `privateKey*`, `installedCertificateType`, `installedCertificateName` |
| **FX9600 only** | `timeouts`, `timeouts.connection`, `timeouts.read` |
| **Shape delta** | `retry`: FXR `{count, delayInSec}` vs FX9600 `{type, policy}` |

## Response 200

| Device | Schema |
|---|---|
| FXR | `string` (empty on success) |
| FX9600 | *(no response schema in OpenAPI)* |

## Verdict

**PARTIAL** — Core download fields match. Divergence is:

1. **FXR 60/90 only:** client/installed cert + key fields (`publicKey*`, `privateKey*`, `installedCertificate*`)
2. **FX9600-only:** `timeouts.{connection,read}`
3. **Both name `retry`, different objects** — normalize in a common scheme (map `count`↔`policy.retries`, `delayInSec`↔`wait`, or expose both under `x-device-support`)
