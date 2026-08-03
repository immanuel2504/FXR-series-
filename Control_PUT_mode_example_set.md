# Design — `PUT /cloud/mode` Example Set

**Date:** 31 Jul 2026  
**Scope:** FXR90 Control docs (`FXR90-rest-api.yaml`)  
**Goal:** Enough examples for customers to succeed — **not** every option combination.

> **Guideline:** Do not overload. Prefer **6–8 strong request examples** + **1 success** + **1–2 errors**. Extra advanced examples stay in backlog only if customers ask.

---

## Recommended lean set (use this)

| # | Example name | Why it earns a slot |
|---|---|---|
| 1 | `simple_basic` | Default / most common start |
| 2 | `inventory_with_interval` | Distinct mode + interval settings |
| 3 | `portal_gpi_trigger` | Distinct mode + GPI workflow |
| 4 | `conveyor_basic` | Distinct mode customers deploy |
| 5 | `custom_with_selects` | Advanced RF / selects (merge Tag Focus) |
| 6 | `multi_antenna_per_port_power` | Common array-length pitfall |
| 7 | `tag_filter_prefix_include` | Shows filter constraint (no query) |
| 8 | `access_read_tid` | Access ops (not allowed in INVENTORY) |

**Responses / errors (keep small)**

| # | Name | Purpose |
|---|---|---|
| R1 | `success` (200) | What success looks like |
| E1 | `invalid_mode_constraint` (422) | One clear validation failure |
| E2 | `unauthorized` (401) | Auth failure |

**Total in Swagger UI:** ~8 request + 3 response/error = **manageable**.

### Explicitly do NOT add now

- Separate example per environment enum  
- Separate example per every stop-condition type  
- WRITE / LOCK / KILL access variants  
- Per-antenna query arrays  
- GEN2X / delay / radio GPI variants  

Those stay in **optional backlog** only.

---

## Design principles

1. **One example = one customer intent** — not one per field.
2. **Cover all 5 mode types** with the lean set (SIMPLE, INVENTORY, PORTAL, CONVEYOR, CUSTOM).
3. **Add an option example only if it prevents a common mistake** (power arrays, filter+query, accesses in INVENTORY).
4. **Reuse / merge existing 3 examples** into the lean set.
5. **Done > perfect** — ship lean set first; expand only on customer feedback.

---

## Current state (keep + improve)

| Current name | Action | New name |
|---|---|---|
| `set_mode` | Keep, rename for clarity | `simple_basic` |
| `set_mode_default_FXR90` | Keep, rename | `custom_fxr90_default` |
| `set_mode_TAG_FOCUS` | Keep, rename | `custom_tag_focus_selects` |

---

## Phase 1 — Ship this lean set (8 request examples)

Covers all 5 mode types + only the option cases that prevent common mistakes.

| # | Example name | Mode | Customer learns |
|---|---|---|---|
| 1 | `simple_basic` | SIMPLE | Minimal continuous inventory |
| 2 | `inventory_with_interval` | INVENTORY | Report interval via `modeSpecificSettings` |
| 3 | `portal_gpi_trigger` | PORTAL | GPI start + stopInterval |
| 4 | `conveyor_basic` | CONVEYOR | Conveyor multi-antenna setup |
| 5 | `custom_with_selects` | CUSTOM | Selects / Tag Focus style (merge old #5+#6) |
| 6 | `multi_antenna_per_port_power` | SIMPLE | Per-antenna transmitPower array |
| 7 | `tag_filter_prefix_include` | CUSTOM | Prefix filter (omit query) |
| 8 | `access_read_tid` | CUSTOM | Gen2 READ (not for INVENTORY) |

### Responses / errors with Phase 1 (keep to 3)

| Response / error | Name | Purpose |
|---|---|---|
| 200 success | `success` | Empty string / success body |
| 422 | `invalid_mode_constraint` | One clear validation failure |
| 401 | `unauthorized` | Missing/invalid bearer token |

> Payloads below for #1–4, #6–8 still apply. For #5 use `custom_tag_focus_selects` payload (or merge metadata from `custom_fxr90_default` if needed). Skip environment / GPI-stop / reportFilter-only examples unless requested later.

---

## Phase 1 payloads

### 1. `simple_basic`

```yaml
summary: SIMPLE mode — basic continuous inventory
description: Minimal SIMPLE configuration with common antennas, query, and duration stop.
value:
  type: SIMPLE
  antennas: [1, 2, 3, 4]
  transmitPower: 31.5
  antennaStopCondition:
    type: DURATION
    value: 400
  query:
    sel: ALL
    session: S2
    tagPopulation: 2000
    target: AB
  inventoryProtocol:
    mode: GEN2
  radioStopConditions:
    duration: 60
```

### 2. `inventory_with_interval`

```yaml
summary: INVENTORY mode — report each tag on an interval
description: Uses modeSpecificSettings.interval. Do not set reportFilter or accesses in INVENTORY mode.
value:
  type: INVENTORY
  antennas: [1, 2]
  transmitPower: [27, 27]
  environment: HIGH_INTERFERENCE
  modeSpecificSettings:
    interval:
      unit: seconds
      value: 60
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
```

### 3. `portal_gpi_trigger`

```yaml
summary: PORTAL mode — GPI start trigger
description: Starts inventory when GPI goes HIGH; stops after stopInterval seconds without unique tags. Do not set radioStartConditions/radioStopConditions in PORTAL.
value:
  type: PORTAL
  antennas: [1, 2]
  transmitPower: 30
  environment: HIGH_INTERFERENCE
  modeSpecificSettings:
    startTrigger:
      port: 1
      signal: HIGH
    stopInterval: 5
  query:
    sel: ALL
    session: S1
    tagPopulation: 100
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
```

### 4. `conveyor_basic`

```yaml
summary: CONVEYOR mode — multi-antenna pass-through
description: Typical conveyor dock door / line setup with per-antenna reporting defaults.
value:
  type: CONVEYOR
  antennas: [1, 2, 3, 4]
  transmitPower: [30, 30, 30, 30]
  environment: HIGH_INTERFERENCE
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 200
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
    - CHANNEL
```

### 5. `custom_fxr90_default`

```yaml
summary: CUSTOM mode — typical FXR90 defaults
description: Existing FXR90 custom example with metadata and reportFilter.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [17]
  antennaStopCondition:
    type: DURATION
    value: 100
  component: RC
  linkProfile: 3
  payload: status
  delayBetweenAntennaCycles:
    type: DISABLED
    duration: 0
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2
  reportFilter:
    duration: 0
    type: PER_ANTENNA
  tagMetaData:
    - RSSI
    - PHASE
    - SEEN_COUNT
    - ANTENNA
    - CHANNEL
    - PC
    - XPC
    - CRC
```

### 6. `custom_tag_focus_selects`

```yaml
summary: CUSTOM mode — Tag Focus style Gen2 selects
description: Uses selects on TID bank; query.sel is NOT_SL. Existing example retained/cleaned.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    tagPopulation: 10
    sel: NOT_SL
    session: S1
    target: A
  inventoryProtocol:
    mode: GEN2
  selects:
    - target: S1
      action: INVB_NOTHING
      membank: TID
      pointer: 6
      length: 24
      mask: '800600'
  reportFilter:
    duration: 1
    type: PER_ANTENNA
```

### 7. `environment_high_interference`

```yaml
summary: SIMPLE mode — high interference environment
description: Shows environment profile selection for dense-reader sites.
value:
  type: SIMPLE
  antennas: [1, 2]
  transmitPower: 27
  environment: HIGH_INTERFERENCE
  query:
    sel: ALL
    session: S2
    tagPopulation: 500
    target: AB
  inventoryProtocol:
    mode: GEN2
```

### 8. `multi_antenna_per_port_power`

```yaml
summary: SIMPLE mode — per-antenna transmit power
description: transmitPower array length must match antennas array length.
value:
  type: SIMPLE
  antennas: [1, 2, 3, 4]
  transmitPower: [30, 27, 24, 20]
  antennaStopCondition:
    type: DURATION
    value: 200
  query:
    sel: ALL
    session: S1
    tagPopulation: 300
    target: A
  inventoryProtocol:
    mode: GEN2
```

### 9. `antenna_stop_gpi`

```yaml
summary: CUSTOM mode — stop antenna cycle on GPI
description: antennaStopCondition type GPI with port/signal/debounceTime.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: [30, 30]
  antennaStopCondition:
    type: GPI
    value:
      port: 1
      signal: LOW
      debounceTime: 50
  query:
    sel: ALL
    session: S1
    tagPopulation: 100
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 10. `tag_filter_prefix_include`

```yaml
summary: CUSTOM mode — EPC prefix include filter
description: Prefix filter cannot be combined with query or selects. Omit query/selects.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: 27
  filter:
    value: E280
    match: prefix
    operation: include
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 11. `access_read_tid`

```yaml
summary: CUSTOM mode — Gen2 READ TID memory
description: accesses not allowed in INVENTORY; do not combine with reportFilter or memory tagMetaData banks.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 50
    target: A
  inventoryProtocol:
    mode: GEN2
  accesses:
    - type: READ
      config:
        membank: TID
        wordPointer: 0
        wordCounter: 6
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 12. `report_filter_and_metadata`

```yaml
summary: CUSTOM mode — report filter with metadata
description: Controls how often tags are reported and which fields are included.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: [28, 28]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2
  reportFilter:
    duration: 5
    type: PER_ANTENNA
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
    - CHANNEL
    - PC
```

---

## Phase 1 — response / error examples

### 200 success

```yaml
examples:
  success:
    summary: Mode applied successfully
    value: ''
```

### 422 — invalid constraint

```yaml
examples:
  invalid_accesses_in_inventory:
    summary: accesses not allowed in INVENTORY mode
    value:
      code: 1
      message: Invalid payload for mode API. accesses cannot be set in INVENTORY mode
  transmit_power_length_mismatch:
    summary: transmitPower array length must match antennas
    value:
      code: 1
      message: Invalid payload for mode API. transmitPower array length must match antennas array length
```

### 401 unauthorized

```yaml
examples:
  unauthorized:
    summary: Missing or invalid bearer token
    value:
      code: 2
      message: Authentication failed
```

---

## Phase 2 — Optional backlog only (do not add unless needed)

**When:** Only if customers/reviewers ask for a specific missing scenario  
**Rule:** Add **1 example at a time**, not the whole list  
**Default:** Keep these out of the YAML to avoid overload

### Phase 2 summary table

| # | Example name | Focus | Mode |
|---|---|---|---|
| 13 | `environment_auto_detect` | Auto environment profile | SIMPLE |
| 14 | `environment_demo` | Max performance demo profile | SIMPLE |
| 15 | `antenna_stop_inventory_count` | Stop after N inventories | CUSTOM |
| 16 | `antenna_stop_single_limited_duration` | Single inventory limited duration | CUSTOM |
| 17 | `per_antenna_query` | Query array per antenna | CUSTOM |
| 18 | `tag_filter_regex_exclude` | Regex exclude filter | CUSTOM |
| 19 | `selects_epc_mask` | Gen2 select on EPC bank | CUSTOM |
| 20 | `access_write_user` | WRITE USER memory | CUSTOM |
| 21 | `access_lock_epc` | LOCK EPC bank | CUSTOM |
| 22 | `radio_start_gpi` | Start radio on GPI | CUSTOM |
| 23 | `radio_stop_tag_count` | Stop after tag count | CUSTOM |
| 24 | `inventory_protocol_gen2x` | GEN2X protocol | CUSTOM |
| 25 | `delay_between_antenna_cycles` | Spectrum sharing delay | CUSTOM |
| 26 | `delay_after_selects` | Wait after selects before query | CUSTOM |

### Extra Phase 2 errors

| Error | Name | Purpose |
|---|---|---|
| 422 | `invalid_portal_radio_conditions` | radioStart/Stop not allowed in PORTAL |
| 422 | `prefix_filter_with_query` | prefix filter cannot combine with query |

---

## Phase 2 payloads

### 13. `environment_auto_detect`

```yaml
summary: SIMPLE mode — AUTO_DETECT environment
description: Reader assesses RF environment and adjusts link profile / dynamic range.
value:
  type: SIMPLE
  antennas: [1, 2]
  transmitPower: 27
  environment: AUTO_DETECT
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2
```

### 14. `environment_demo`

```yaml
summary: SIMPLE mode — DEMO environment
description: Use for demos needing maximum read rate; assumes no nearby readers.
value:
  type: SIMPLE
  antennas: [1]
  transmitPower: 31.5
  environment: DEMO
  query:
    sel: ALL
    session: S0
    tagPopulation: 50
    target: A
  inventoryProtocol:
    mode: GEN2
```

### 15. `antenna_stop_inventory_count`

```yaml
summary: CUSTOM mode — stop after inventory count
description: antennaStopCondition type INVENTORY_COUNT.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: [30, 30]
  antennaStopCondition:
    type: INVENTORY_COUNT
    value: 10
  query:
    sel: ALL
    session: S1
    tagPopulation: 100
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
```

### 16. `antenna_stop_single_limited_duration`

```yaml
summary: CUSTOM mode — single inventory limited duration
description: antennaStopCondition type SINGLE_INVENTORY_LIMITED_DURATION.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: SINGLE_INVENTORY_LIMITED_DURATION
    value: 250
  query:
    sel: ALL
    session: S1
    tagPopulation: 64
    target: A
  inventoryProtocol:
    mode: GEN2
```

### 17. `per_antenna_query`

```yaml
summary: CUSTOM mode — per-antenna query settings
description: query array length must match antennas array length.
value:
  type: CUSTOM
  antennas: [1, 2, 3]
  transmitPower: [30, 27, 24]
  antennaStopCondition:
    - type: DURATION
      value: 100
    - type: DURATION
      value: 150
    - type: DURATION
      value: 200
  query:
    - sel: ALL
      session: S1
      tagPopulation: 100
      target: A
    - sel: ALL
      session: S2
      tagPopulation: 200
      target: AB
    - sel: SL
      session: S1
      tagPopulation: 50
      target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 18. `tag_filter_regex_exclude`

```yaml
summary: CUSTOM mode — regex exclude filter
description: Exclude tags matching a C++ STL regex pattern.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: 27
  filter:
    value: '^E280.*'
    match: regex
    operation: exclude
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 19. `selects_epc_mask`

```yaml
summary: CUSTOM mode — Gen2 select on EPC bank
description: Select tags whose EPC matches mask before inventory.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: SL
    session: S1
    tagPopulation: 64
    target: A
  inventoryProtocol:
    mode: GEN2
  selects:
    - target: SL
      action: ASSERTSL_NOTHING
      membank: EPC
      pointer: 32
      length: 16
      mask: '3000'
  delayAfterSelects: 2
  reportFilter:
    duration: 1
    type: PER_ANTENNA
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
```

### 20. `access_write_user`

```yaml
summary: CUSTOM mode — Gen2 WRITE USER memory
description: Do not combine with reportFilter or memory tagMetaData banks.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 20
    target: A
  inventoryProtocol:
    mode: GEN2
  accesses:
    - type: ACCESS
      config:
        password: '00000000'
    - type: WRITE
      config:
        membank: USER
        wordPointer: 0
        data: 'DEADBEEF'
        blockSize: 0
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 21. `access_lock_epc`

```yaml
summary: CUSTOM mode — Gen2 LOCK EPC bank
description: Lock example; use carefully in production. Not valid in INVENTORY mode.
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 10
    target: A
  inventoryProtocol:
    mode: GEN2
  accesses:
    - type: ACCESS
      config:
        password: '12345678'
    - type: LOCK
      config:
        actions:
          - WRITE_LOCK_EPC_BANK
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 22. `radio_start_gpi`

```yaml
summary: CUSTOM mode — start radio on GPI
description: radioStartConditions not allowed in PORTAL mode.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: [30, 30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 100
    target: A
  inventoryProtocol:
    mode: GEN2
  radioStartConditions:
    type: GPI
    gpis:
      - port: 1
        signal: HIGH
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 23. `radio_stop_tag_count`

```yaml
summary: CUSTOM mode — stop radio after tag count
description: radioStopConditions.tagCount cannot be combined with durationAfterNoMoreUniqueTags.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: [28, 28]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 200
    target: A
  inventoryProtocol:
    mode: GEN2
  radioStopConditions:
    tagCount: 50
  tagMetaData:
    - ANTENNA
    - RSSI
    - SEEN_COUNT
```

### 24. `inventory_protocol_gen2x`

```yaml
summary: CUSTOM mode — GEN2X inventory protocol
description: Sets inventoryProtocol.mode to GEN2X. Pair with PUT /cloud/impinjGen2X + start applyImpinjGen2X as needed.
value:
  type: CUSTOM
  antennas: [1, 2]
  transmitPower: [30, 30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2X
  tagMetaData:
    - ANTENNA
    - RSSI
    - TID
  reportFilter:
    duration: 0
    type: PER_ANTENNA
    addl_keys:
      - TID
```

### 25. `delay_between_antenna_cycles`

```yaml
summary: CUSTOM mode — delay when no unique tags
description: Helps spectrum sharing when antennas cycle with no unique tags.
value:
  type: CUSTOM
  antennas: [1, 2, 3, 4]
  transmitPower: 27
  antennaStopCondition:
    type: DURATION
    value: 100
  delayBetweenAntennaCycles:
    type: NO_UNIQUE_TAGS
    duration: 75
  query:
    sel: ALL
    session: S1
    tagPopulation: 256
    target: A
  inventoryProtocol:
    mode: GEN2
  tagMetaData:
    - ANTENNA
    - RSSI
```

### 26. `delay_after_selects`

```yaml
summary: CUSTOM mode — wait after selects before query
description: delayAfterSelects in milliseconds (0–65).
value:
  type: CUSTOM
  antennas: [1]
  transmitPower: [30]
  antennaStopCondition:
    type: DURATION
    value: 100
  query:
    sel: SL
    session: S1
    tagPopulation: 64
    target: A
  inventoryProtocol:
    mode: GEN2
  selects:
    - target: SL
      action: ASSERTSL_NOTHING
      membank: EPC
      pointer: 32
      length: 16
      mask: 'E280'
  delayAfterSelects: 5
  tagMetaData:
    - ANTENNA
    - RSSI
```

### Phase 2 error examples

```yaml
invalid_portal_radio_conditions:
  summary: radio conditions not allowed in PORTAL
  value:
    code: 1
    message: Invalid payload for mode API. radioStartConditions and radioStopConditions cannot be set in PORTAL mode

prefix_filter_with_query:
  summary: prefix filter cannot be combined with query
  value:
    code: 1
    message: Invalid payload for mode API. query cannot be configured when filter.match is prefix
```

### Phase 2 constraint checklist

| Rule | Example(s) |
|---|---|
| No radio start/stop in PORTAL | Errors only; success examples use CUSTOM |
| Prefix filter ≠ query/selects | Error example; Phase 1 #10 already shows valid case |
| `tagCount` ≠ `durationAfterNoMoreUniqueTags` | #23 uses tagCount only |
| Array lengths match `antennas` | #17 |
| No accesses + reportFilter | #20/#21 have no reportFilter |
| Memory tagMetaData needs `addl_keys` with reportFilter | #24 |

---

## Phase 3 — Optional polish

| Item | Detail |
|---|---|
| Rename awkward existing keys | Prefer snake_case names with summaries |
| Add `summary` + `description` on every example | Improves Swagger UI |
| Align field casing | Prefer schema casing (`tagPopulation`, `linkProfile`) |
| Cross-link in description | Point customers to these named examples by use case |

---

## Constraint checklist (do not violate in success examples)

| Rule | Applies |
|---|---|
| No `accesses` in INVENTORY | Ex 2 |
| No `reportFilter` in INVENTORY | Ex 2 |
| No `radioStartConditions` / `radioStopConditions` in PORTAL | Ex 3 |
| Prefix `filter` cannot combine with `query` or `selects` | Ex 10 |
| `accesses` cannot combine with `reportFilter` | Ex 11 vs 12 separate |
| `accesses` cannot combine with tagMetaData RESERVED/EPC/TID/USER | Ex 11 uses ANTENNA/RSSI only |
| `transmitPower` / `antennaStopCondition` / `query` array lengths must match `antennas` | Ex 8, 9 |

---

## Suggested Swagger UI grouping (by summary prefix)

Customers browsing examples should see them ordered roughly as:

1. Mode types: SIMPLE → INVENTORY → PORTAL → CONVEYOR → CUSTOM  
2. Common options: environment, per-port power, GPI stop  
3. Filtering / selects / access  
4. Reporting / metadata  

---

## Definition of done for this design

- [x] 12 Phase-1 examples defined with payloads  
- [x] Existing 3 examples mapped into the new set  
- [x] Constraints called out  
- [x] Response + error examples defined  
- [x] Phase 2 backlog listed  
- [ ] User approval before YAML edit  

---

## Next step

After you approve this set, add Phase 1 examples + 200/422/401 responses into `PUT /cloud/mode` in `FXR90-rest-api.yaml`.
