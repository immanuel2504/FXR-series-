# PUT /cloud/os — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Medium  
**Focus:** FXR 60/90 only: `installedCertificateName`, `installedCertificateType`, `privateKeyFileContent`, `privateKeyFileLocation`, `publicKeyFileContent`, `publicKeyFileLocation`, `transfer_protocol` · FX9600 only: `timeouts`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/os
│
├─ SHARED
│  ├─ CACertificateFileContent
│  ├─ CACertificateFileLocation
│  ├─ authenticationType
│  ├─ headers
│  ├─ options
│  ├─ retry
│  ├─ url
│  ├─ verifyHost
│  └─ verifyPeer
│
├─ FXR 60/90 only
│  ├─ installedCertificateName
│  ├─ installedCertificateType
│  ├─ privateKeyFileContent
│  ├─ privateKeyFileLocation
│  ├─ publicKeyFileContent
│  ├─ publicKeyFileLocation
│  └─ transfer_protocol
│
└─ FX9600 only
   └─ timeouts
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/os"]
  SHARED["SHARED<br/>CACertificateFileContent<br/>CACertificateFileLocation<br/>authenticationType<br/>headers<br/>options<br/>retry<br/>url<br/>verifyHost<br/>verifyPeer"]
  FXR["FXR 60/90 only<br/>installedCertificateName<br/>installedCertificateType<br/>privateKeyFileContent<br/>privateKeyFileLocation<br/>publicKeyFileContent<br/>publicKeyFileLocation<br/>transfer_protocol"]
  FX["FX9600 only<br/>timeouts"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `CACertificateFileContent` | yes | yes | shared |
| `CACertificateFileLocation` | yes | yes | shared |
| `authenticationType` | yes | yes | shared |
| `headers` | yes | yes | shared |
| `installedCertificateName` | yes | no | FXR 60/90 only |
| `installedCertificateType` | yes | no | FXR 60/90 only |
| `options` | yes | yes | shared |
| `privateKeyFileContent` | yes | no | FXR 60/90 only |
| `privateKeyFileLocation` | yes | no | FXR 60/90 only |
| `publicKeyFileContent` | yes | no | FXR 60/90 only |
| `publicKeyFileLocation` | yes | no | FXR 60/90 only |
| `retry` | yes | yes | shared |
| `timeouts` | no | yes | FX9600 only |
| `transfer_protocol` | yes | no | FXR 60/90 only |
| `url` | yes | yes | shared |
| `verifyHost` | yes | yes | shared |
| `verifyPeer` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `CACertificateFileContent`, `CACertificateFileLocation`, `authenticationType`, `headers`, `options`, `retry`, `url`, `verifyHost`, `verifyPeer` |
| **FXR 60/90 only** | `installedCertificateName`, `installedCertificateType`, `privateKeyFileContent`, `privateKeyFileLocation`, `publicKeyFileContent`, `publicKeyFileLocation`, `transfer_protocol` |
| **FX9600 only** | `timeouts` |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `installedCertificateName`, `installedCertificateType`, `privateKeyFileContent`, `privateKeyFileLocation`, `publicKeyFileContent`, `publicKeyFileLocation`, `transfer_protocol`
2. **FX9600 only:** `timeouts`
