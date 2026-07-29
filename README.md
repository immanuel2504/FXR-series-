# FXR-series-

REST API comparison: **FXR 60/90** vs **FX9600** toward a common scheme.

## Sources

| Device | Spec |
|---|---|
| FXR 60/90 | `FXR90-rest-api.yaml` |
| FX9600 | `openapi.yaml` (schemas often via `openapi (2).json` components) |
| MQTT (FX9600) | `FX9600 Mqqt command.json` |

## Key folders / artifacts

- `api_field_details/` — simple schema summaries for PARTIAL + DIFF endpoints
- `*.xlsx` — field analysis, work division, DIFF/PARTIAL detail sheets
- `FXR_vs_FX9600_REST_Comparison.pptx` — project status deck

## Shared API surface (approx.)

- **41** operations on both devices (BOTH)
- **PARTIAL** — shared core + extras
- **DIFF** — need normalize / adapter (see `api_field_details/README.md`)
