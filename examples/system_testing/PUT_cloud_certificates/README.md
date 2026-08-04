# Certificate — test pack

Focus: **Install Certificate** (`PUT /cloud/certificates`)

```text
PUT_cloud_certificates/
├── README.md
├── COLLECT_AND_KEEP.md
├── SCENARIOS.md
├── 01_install/          PUT /cloud/certificates
│   └── certificate_based_auth/   download server requires a client certificate
├── 02_refresh/          PUT /cloud/certificates/{certname}
├── 03_delete/           DELETE /cloud/certificates/{certname}?type=
├── 04_ca_install/       PUT /cloud/caCertificates/{caname}
└── 05_bad_cases/        expect fail
```

## Endpoints

| Action | Method | Path |
|---|---|---|
| List installed certs | `GET` | `/cloud/certificates` |
| **Install / update** | `PUT` | `/cloud/certificates` |
| Refresh | `PUT` | `/cloud/certificates/{certname}` |
| Delete | `DELETE` | `/cloud/certificates/{certname}?type=client\|app` |
| List CA certs | `GET` | `/cloud/caCertificates` |
| Install CA (PEM) | `PUT` | `/cloud/caCertificates/{caname}` |

## Install rules (from YAML)

- Required: `name`, `type`, `url`
- `type`: `client` | `server` | `app`
- `url` schemes: `https://`, `ftps://`, `sftp://`
- `authenticationType`: `NONE` | `BASIC` (BASIC needs `options.username` / `options.password`)
- `pfxPassword`: if the PFX is password-protected
- Same `name` replaces the existing certificate

Optional download-transport fields (see [`01_install/README.md`](./01_install/README.md)):
`transfer_protocol`, `verifyPeer`, `verifyHost`, `CACertificateFileLocation`, `CACertificateFileContent`,
`publicKeyFileLocation`, `publicKeyFileContent`, `privateKeyFileLocation`, `privateKeyFileContent`,
`installedCertificateType`, `installedCertificateName`, `headers`, `retry`.

## Suggested test order

1. Host a `.pfx` where the **reader** can download it  
2. `01_install/01_install_client_https_none.json` (edit URL)  
3. `GET /cloud/certificates` — confirm name/type/validity  
4. Optional refresh / delete / CA install  

## AWS / Azure

- Simple lab path (copy PEM/key files, no PFX server): [`../AWS_simple_setup/SIMPLE_AWS_SETUP.md`](../AWS_simple_setup/SIMPLE_AWS_SETUP.md)
- Full / advanced path (CA + PFX install APIs): [HOW_TO_AWS_AZURE.md](./HOW_TO_AWS_AZURE.md)

| Cloud | Install examples | Then configure |
|---|---|---|
| AWS IoT | CA via `04_ca_install/` + client `01_install/15_…aws…` | `mqtt-AWS` cloudConfig |
| Azure IoT | CA via `04_ca_install/` + client `01_install/16_…azure…` | `mqtt-Azure` cloudConfig |

## Security

Do **not** commit real passwords, private PFX files, or live download credentials.  
Replace placeholders before sending to a reader.
