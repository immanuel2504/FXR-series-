# Expect fail

| File | Why |
|---|---|
| `01_bad_missing_endpointConfig.json` | `endpointConfig` required |
| `02_bad_empty_endpointConfig.json` | empty object — nothing useful to merge |
| `03_bad_duplicate_connection_names.json` | duplicate `name` in data connections |
| `04_bad_invalid_connection_type.json` | unsupported `type` |
