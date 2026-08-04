# Certificate scenarios

Shared story: Dock 1 needs TLS before secure MQTT/AWS/Azure.

---

### `01_install/01_install_client_https_none.json`

**Setup:** IT put `dock01-client.pfx` on an internal HTTPS file server with no login.

**Problem:** Reader has no client cert for mutual TLS to the broker.

**What they send:** install with `type: client`, `authenticationType: NONE`.

**What happens:** Reader downloads PFX from URL, installs as named cert. Then cloudConfig/config can reference it.

**In one line:** install client PFX from open HTTPS URL.

---

### `01_install/02_install_client_https_basic.json`

**Setup:** PFX is on a protected HTTPS share (username/password).

**Problem:** Install fails without BASIC download credentials.

**What they send:** `authenticationType: BASIC` + `options.username/password`.

**In one line:** install client PFX from password-protected download server.

---

### `01_install/03_install_server_https_none.json`

**Setup:** Need a `server` type cert in the reader store (trust/server use per site design).

**What they send:** `type: server` + PFX URL.

**In one line:** install server-type certificate from URL.

---

### `01_install/04_install_app_https_none.json`

**Setup:** App-specific certificate required by site policy.

**What they send:** `type: app` + PFX URL.

**In one line:** install app-type certificate from URL.

---

### `01_install/17_install_client_https_transfer_protocol.json`

**Setup:** Site standard requires the transfer protocol to be stated explicitly instead of inferred from the URL.

**What they send:** normal install plus `transfer_protocol: HTTPS`.

**In one line:** install with the download protocol declared explicitly.

---

### `01_install/18_install_client_https_verify_peer_host.json`

**Setup:** Security policy says the reader must validate the file server's TLS certificate before downloading anything.

**What they send:** `verifyPeer: true` + `verifyHost: true`.

**What happens:** Download fails if the file server certificate is untrusted or its hostname does not match.

**In one line:** install with strict TLS validation of the download server.

---

### `01_install/19_install_client_https_private_ca_download.json`

**Setup:** The internal file server's TLS certificate is issued by the site's own CA, not a public one.

**Problem:** With `verifyPeer: true` the download fails because the reader does not trust that CA by default.

**What they send:** `CACertificateFileLocation` pointing to the site CA already on the reader.

**In one line:** install from a file server secured by a private CA.

---

### `01_install/20_install_client_https_verify_disabled.json`

**Setup:** Lab / staging file server reachable only by IP with a self-signed certificate.

**What they send:** `verifyPeer: false` + `verifyHost: false`.

**Note:** Staging only — do not use on production readers.

**In one line:** install from an untrusted download server with TLS checks off.

---

### Refresh (`02_refresh/`)

**Setup:** Cert already installed; renewed PFX is at the same source.

**What they send:** `PUT /cloud/certificates/{certname}` with `{ "type": "..." }`.

**In one line:** re-apply/refresh an already-installed certificate.

---

### Delete (`03_delete/`)

**Setup:** Old client/app cert no longer used.

**What they send:** `DELETE /cloud/certificates/{certname}?type=client` (or `app`).

**Note:** `server` type **cannot** be deleted via API.

**In one line:** remove unused client/app certificate.

---

### CA install (`04_ca_install/`)

**Setup:** Broker uses a private CA; reader must trust that CA.

**What they send:** `PUT /cloud/caCertificates/{caname}` with PEM `content`.

**In one line:** install CA root as PEM (different from PFX install).
