# Learn legacy `component` / `linkProfile` / `payload`

Schema location: **`SetModeRequest`** (extra fields on top of `operatingMode.v1`)

```text
SetModeRequest = operatingMode.v1 +
├── component     (legacy string)
├── linkProfile   (legacy number)
└── payload       (legacy string)
```

From `FXR90-rest-api.yaml`:

> Additional legacy fields accepted by set_mode.  
> `component` / `payload` — retained for backward compatibility.  
> `linkProfile` — link profile identifier.

## Important

These are **legacy** compatibility fields for `PUT /cloud/mode`.

| Prefer today | Instead of |
|---|---|
| omit `component` / `payload` | legacy wrappers |
| `environment` | often preferred over hard-coding `linkProfile` |

They appear in swagger example `set_mode_default_FXR90`, but are **not** part of core `operatingMode.v1` properties.

`component`/`payload` on **pass-through** (`PUT /cloud/pass-through`) are a different API — do not confuse them.

## A. Modern vs swagger legacy

| # | File | Focus |
|---|---|---|
| 0 | `00_modern_without_legacy.json` | recommended: no legacy fields |
| 1 | `01_swagger_legacy_full.json` | full swagger-style legacy combo |

## B. Field-by-field

| # | File | Field |
|---|---|---|
| 2 | `02_component_RC_only.json` | `component: RC` |
| 3 | `03_linkProfile_1.json` | `linkProfile: 1` |
| 4 | `04_linkProfile_3.json` | `linkProfile: 3` |
| 5 | `05_payload_status.json` | `payload: status` |
| 6 | `06_payload_mode.json` | `payload: mode` |
| 7 | `07_component_and_payload.json` | both wrappers |
| 8 | `08_linkProfile_with_environment.json` | legacy + modern environment |
| 9 | `09_SIMPLE_with_legacy.json` | SIMPLE + all three |

## What to record when testing

For each file note:
- Accepted / rejected?
- Does GET mode echo these fields back?
- Does behavior change vs `00` (especially `linkProfile`)?

## Docs recommendation

For new customer examples in Swagger: **prefer omitting** these unless documenting backward compatibility.
