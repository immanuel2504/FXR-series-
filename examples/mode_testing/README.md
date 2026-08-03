# PUT /cloud/mode — testing pack

All Control mode learning/test folders live here.

Root: `examples/mode_testing/`

## How to use

1. Pick one field folder  
2. Read that folder’s `README.md`  
3. `PUT /cloud/mode` with a JSON file  
4. `PUT /cloud/start` → check events → `PUT /cloud/stop`  
5. Mark Pass/Fail before adding anything to Swagger YAML  

## Folders

### Lean approved examples

| Folder | Contents |
|---|---|
| `PUT_cloud_mode/` | Original lean mode examples (`01`–`15`) |

### Field-by-field learning

| Folder | Field |
|---|---|
| `filter/` | `filter` (prefix/suffix/regex) |
| `modeSpecificSettings_inventory_interval/` | INVENTORY `interval` |
| `modeSpecificSettings_portal/` | PORTAL `startTrigger` / `stopInterval` |
| `antennaStopCondition/` | per-antenna stop |
| `query/` | Gen2 query |
| `selects/` | Gen2 selects (+ delayAfterSelects) |
| `accesses/` | READ/WRITE/LOCK/ACCESS/KILL |
| `delayBetweenAntennaCycles/` | delay between cycles |
| `radioStartConditions/` | when RF starts after `/start` |
| `radioStopConditions/` | when RF session ends |
| `reportFilter/` | report rate |
| `rssiFilter/` | RSSI threshold (**FX9600 only**) |
| `legacy_component_linkProfile_payload/` | legacy `component` / `linkProfile` / `payload` |

### Suggested order

1. `PUT_cloud_mode` — mode types  
2. `query` → `filter` → `selects`  
3. `antennaStopCondition` → `delayBetweenAntennaCycles`  
4. `radioStartConditions` → `radioStopConditions`  
5. `reportFilter` → `accesses`  
6. `modeSpecificSettings_*`  
7. `legacy_*` / `rssiFilter` last  

## Notes

- Bad `*_bad_*` files are expected to fail (often 422)  
- `accesses/17_KILL_DO_NOT_RUN.json` — do not run on real tags  
- Prefer modern configs without legacy fields for new docs  
