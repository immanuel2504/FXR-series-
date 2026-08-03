# Refresh — `PUT /cloud/certificates/{certname}`

Path `{certname}` must match an installed certificate name.  
Body only needs `type`.

| File | Body type | Example path |
|---|---|---|
| `01_refresh_client.json` | client | `/cloud/certificates/DOCK01_CLIENT` |
| `02_refresh_server.json` | server | `/cloud/certificates/DOCK01_SERVER` |
| `03_refresh_app.json` | app | `/cloud/certificates/DOCK01_APP` |
