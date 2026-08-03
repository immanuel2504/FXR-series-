# PUT /cloud/mode — test examples

Test these JSON bodies on a reader **before** adding them to `FXR90-rest-api.yaml`.

## Endpoint

```http
PUT /cloud/mode
Authorization: Bearer <token>
Content-Type: application/json
```

## How to test (example)

```bash
curl -k -X PUT "https://<reader-ip>/cloud/mode" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d @01_simple_basic.json
```

Expected success: HTTP `200` with empty string body.

## File list

| File | Purpose |
|---|---|
| `01_simple_basic.json` | SIMPLE baseline |
| `02_inventory_with_interval.json` | INVENTORY + interval |
| `03_portal_gpi_trigger.json` | PORTAL + GPI trigger |
| `04_conveyor_basic.json` | CONVEYOR baseline |
| `05_with_query.json` | `query` only |
| `06_with_filter.json` | `filter` only (prefix — no query) |
| `07_with_selects.json` | `selects` |
| `08_with_accesses.json` | `accesses` READ TID |
| `09_with_reportFilter.json` | `reportFilter` |
| `10_with_tagMetaData.json` | `tagMetaData` |
| `11_with_radioStartConditions.json` | `radioStartConditions` |
| `12_with_radioStopConditions.json` | `radioStopConditions` |
| `13_with_inventoryProtocol.json` | `inventoryProtocol` |
| `14_with_delayBetweenAntennaCycles.json` | `delayBetweenAntennaCycles` |
| `15_with_selects_and_delayAfterSelects.json` | `selects` + `delayAfterSelects` |

## Constraints to remember while testing

- Stop inventory first if reader is running: `PUT /cloud/stop`
- `06_with_filter.json` uses prefix → do not add `query` / `selects`
- `08_with_accesses.json` — not for INVENTORY; do not combine with `reportFilter`
- `11` / `12` — not for PORTAL
- `rssiFilter` skipped (FX9600 only)

## After testing

Mark each file Pass / Fail, then we add only the passing ones into the OpenAPI YAML.
