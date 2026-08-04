# Bad cases — expect fail

| File | Why it should fail |
|---|---|
| `01_bad_missing_url.json` | `url` required |
| `02_bad_missing_name.json` | `name` required |
| `03_bad_missing_type.json` | `type` required |
| `04_bad_basic_without_options.json` | BASIC needs username/password |
| `05_bad_invalid_url_scheme.json` | `http://` not allowed — only `https://`, `ftps://`, `sftp://` |
| `06_bad_invalid_transfer_protocol.json` | `SCP` not in enum — only `HTTPS`, `FTPS`, `SFTP` |
| `07_bad_invalid_type_value.json` | `type` must be `server`, `client`, or `app` |
