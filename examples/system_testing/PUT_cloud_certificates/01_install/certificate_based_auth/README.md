# Certificate-based authentication to the download server

Use these when the file server does **not** ask for a username and password, but instead demands that the reader present its own certificate before it will hand over the PFX (mutual TLS).

`authenticationType` has no `CERTIFICATE` value — the enum is only `NONE` and `BASIC`. So for certificate-based access you leave `authenticationType: NONE` and supply the reader's client identity through the key fields below.

## The three ways to supply the reader's identity

| File | Fields | Use when |
|---|---|---|
| `01_keys_already_on_reader.json` | `publicKeyFileLocation` + `privateKeyFileLocation` | Keys were pushed to `/data` during provisioning |
| `02_keys_inline_pem.json` | `publicKeyFileContent` + `privateKeyFileContent` | Nothing pre-staged — send the PEM in the request |
| `03_reuse_installed_certificate.json` | `installedCertificateName` + `installedCertificateType` | A certificate was already installed through this same API |

Pick **one** approach per request. Do not mix location and content for the same key.

## Two certificates, do not confuse them

| Certificate | Fields | Purpose |
|---|---|---|
| The one being **installed** | `name`, `type`, `url`, `pfxPassword` | The PFX the reader downloads and stores |
| The one used to **get in** | `publicKey*`, `privateKey*`, `installedCertificate*` | The reader's ID card shown to the file server |

`privateKeyFileContent` is the key for the download connection. It is **not** the key inside the PFX — that one is unlocked with `pfxPassword`.

`CACertificateFileLocation` / `CACertificateFileContent` are a third thing again: the CA used to validate the **file server's** certificate when `verifyPeer` is true.

## Ordering note for `03_reuse_installed_certificate.json`

The named certificate must already exist on the reader. Confirm with `GET /cloud/certificates` before sending.

On a factory-fresh reader nothing is installed yet, so the first install cannot use this approach — bootstrap with `01` or `02`, then later installs can refer to the stored certificate by name.

## Test order

1. `GET /cloud/certificates` — note what is already installed
2. Send `01` or `02` (edit URL, paths, and PEM placeholders first)
3. `GET /cloud/certificates` — confirm the new certificate appears
4. Send `03` referencing a certificate confirmed in step 3

## Not yet verified

These fields are declared in `SetUpdatecertificateRequest` without descriptions, and the endpoint text for `PUT /cloud/certificates` does not mention them. The same block is documented on `SetOsRequest` and `SetInstalluserappRequest`.

FX9600 documents runtime validation errors for these fields on `/cloud/apps/install` (for example `failed to create temporary file with privateKeyFileContent`), which suggests the block is real firmware behaviour rather than a spec template.

Open question for firmware: does `PUT /cloud/certificates` wire up this block the same way `/cloud/os` and `/cloud/apps/install` do?

## Security

Never commit real private keys. Replace every `CHANGE_ME_*` placeholder before sending to a reader.
