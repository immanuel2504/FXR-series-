# FXR90 OpenAPI with examples

| File | Purpose |
|------|---------|
| `FXR90-rest-api.yaml` | Canonical OpenAPI (unchanged) |
| `FXR90-rest-api.with-examples.yaml` | Copy with named examples injected from `grok-examples/` (+ extras from `opus-examples/`) |

Open `FXR90-rest-api.with-examples.yaml` in Swagger UI / Redoc to review all examples before merging them back into the canonical file.

Injected in this copy:
- +37 request examples
- +39 response examples
- +9 path/query parameter examples

Known pre-existing schema defects in the source (network `IPV6.prefix`, GET config `GPIO-LED`) are still present; they are not “fixed” by this copy.
