# PUT /cloud/mode REQUEST — FX9600 (full tree)

```text
`- body: object
   |- type: string,enum=SIMPLE|INVENTORY|PORTAL|CONVEYOR|CUSTOM|DIRECTIONALITY
   |- modeSpecificSettings: oneOf
   |  |- [oneOf#0]: object
   |  |  `- interval: object
   |  |     |- unit: string,enum=seconds|minutes|hours|days
   |  |     `- value: integer
   |  |- [oneOf#1]: object
   |  |  |- startTrigger: object
   |  |  |  |- port: integer,enum=1|2|3|4
   |  |  |  `- signal: string,enum=HIGH|LOW
   |  |  `- stopInterval: integer
   |  `- [oneOf#2]: object
   |     |- basicConfig: object
   |     |  |- readerHeight: number
   |     |  |- tagHeight: number
   |     |  |- orientation: number
   |     |  |- zonePlan: integer,enum=4|6
   |     |  |- innerZoneWidth: number
   |     |  |- zoneExtension: number
   |     |  |- beamConfig: oneOf
   |     |  |  |- [oneOf#0]: object
   |     |  |  |  `- density: object
   |     |  |  |     |- type: string,enum=DENSE|DEFAULT|SPARSE
   |     |  |  |     `- polarization: string,enum=TOTAL|THETA|PHI|LHCP|RHCP
   |     |  |  `- [oneOf#1]: object
   |     |  |     `- beams: array
   |     |  |        `- []: object
   |     |  |           |- azimuth: integer
   |     |  |           |- elevation: integer
   |     |  |           `- polarization: string,enum=TOTAL|THETA|PHI|RHCP|LHCP
   |     |  `- zoneNames: array
   |     |     `- []: string
   |     |- advancedConfig: object
   |     |  |- report_new: boolean
   |     |  |- report_transition: boolean
   |     |  |- report_timed_out: boolean
   |     |  |- report_direction: array
   |     |  |  `- []: string,enum=IN|OUT|NONE|UNKNOWN|ERROR
   |     |  |- report_location_history: boolean
   |     |  |- report_zone_history: boolean
   |     |  |- report_update_duration_seconds: number
   |     |  |- report_raw: boolean
   |     |  |- tag_timeout_seconds_min: number
   |     |  |- tag_timeout_seconds_default: number
   |     |  |- tag_timeout_seconds_max: number
   |     |  |- sigma_multiplier: integer
   |     |  |- background_processing_interval_seconds: number
   |     |  |- direction_lookback_seconds: number
   |     |  |- ma_duration_seconds: number
   |     |  |- debug_level: string,enum=ERROR|WARNING|INFO|DEBUG
   |     |  |- hysteresis_feet: number
   |     |  |- user_defined: string|object
   |     |  |- regression_min_n: integer
   |     |  |- regression_min_duration_seconds: number
   |     |  |- regression_extrapolation_multiplier: number
   |     |  |- regression_slope_threshold: number
   |     |  |- confirm_direction_with_final_zone: boolean
   |     |  |- max_tags_limit: integer
   |     |  |- raw_location_conf_threshold: integer
   |     |  |- median_min_n: integer
   |     |  |- speed_threshold: number
   |     |  |- high_quality_reads_threshold: number
   |     |  |- dfm_threshold: number
   |     |  |- regression_error_threshold: number
   |     |  `- regression_window_duration_seconds: number
   |     `- aar: object
   |        |- address: string
   |        |- x: number
   |        |- y: number
   |        |- z: number
   |        `- offset: number
   |- environment: string,enum=LOW_INTERFERENCE|HIGH_INTERFERENCE|VERY_HIGH_INTERFERENCE|AUTO_DETECT|DEMO
   |- antennas: array
   |  `- []: integer
   |- filter: object
   |  |- value: string
   |  |- match: string,enum=prefix|suffix|regex
   |  `- operation: string,enum=include|exclude
   |- transmitPower: oneOf
   |  |- [oneOf#0]: number
   |  `- [oneOf#1]: array
   |     `- []: number
   |- antennaStopCondition: oneOf
   |  |- [oneOf#0]: object
   |  |  |- type: string,enum=DURATION|INVENTORY_COUNT|GPI|SINGLE_INVENTORY_LIMITED_DURATION
   |  |  `- value: oneOf
   |  |     |- [oneOf#0]: number
   |  |     `- [oneOf#1]: object
   |  |        |- port: integer
   |  |        |- signal: string,enum=HIGH|LOW
   |  |        `- debounceTime: integer
   |  `- [oneOf#1]: array
   |     `- []: object
   |        |- type: string,enum=DURATION|INVENTORY_COUNT|GPI|SINGLE_INVENTORY_LIMITED_DURATION
   |        `- value: oneOf
   |           |- [oneOf#0]: number
   |           `- [oneOf#1]: object
   |              |- port: integer
   |              |- signal: string,enum=HIGH|LOW
   |              `- debounceTime: integer
   |- query: oneOf
   |  |- [oneOf#0]: object
   |  |  |- tagPopulation: integer
   |  |  |- sel: string,enum=ALL|SL|NOT_SL
   |  |  |- session: string,enum=S0|S1|S2|S3
   |  |  `- target: string,enum=A|B|AB
   |  `- [oneOf#1]: array
   |     `- []: object
   |        |- tagPopulation: integer
   |        |- sel: string,enum=ALL|SL|NOT_SL
   |        |- session: string,enum=S0|S1|S2|S3
   |        `- target: string,enum=A|B|AB
   |- selects: array,oneOf
   |  |- [oneOf#0]: array?
   |  |  `- []: object
   |  |     |- target: string,enum=SL|S0|S1|S2|S3
   |  |     |- action: string,enum=ASSERTSL_DEASSERTSL|ASSERTSL_NOTHING|NOTHING_DEASSERTSL|NEGATESL_NOTHING|DEASSERTSL_ASSERTSL|DEASSERTSL_NOTHING|NOTHING_ASSERTSL|NOTHING_NEGATESL|INVA_INVB|INVA_NOTHING|NOTHING_INVB|FLIPAB_NOTHING|INVB_INVA|INVB_NOTHING|NOTHING_INVA|NOTHING_FLIPAB
   |  |     |- membank: string,enum=EPC|TID|USER|RES
   |  |     |- pointer: integer
   |  |     |- length: integer
   |  |     |- mask: string
   |  |     `- truncate: integer
   |  `- [oneOf#1]: array?
   |     `- []: array
   |        `- []: object
   |           |- target: string,enum=SL|S0|S1|S2|S3
   |           |- action: string,enum=ASSERTSL_DEASSERTSL|ASSERTSL_NOTHING|NOTHING_DEASSERTSL|NEGATESL_NOTHING|DEASSERTSL_ASSERTSL|DEASSERTSL_NOTHING|NOTHING_ASSERTSL|NOTHING_NEGATESL|INVA_INVB|INVA_NOTHING|NOTHING_INVB|FLIPAB_NOTHING|INVB_INVA|INVB_NOTHING|NOTHING_INVA|NOTHING_FLIPAB
   |           |- membank: string,enum=EPC|TID|USER|RES
   |           |- pointer: integer
   |           |- length: integer
   |           |- mask: string
   |           `- truncate: integer
   |- delayAfterSelects: integer
   |- accesses: oneOf
   |  |- [oneOf#0]: array
   |  |  `- []: anyOf
   |  |     |- [anyOf#0]: object
   |  |     |  |- config: object
   |  |     |  |  |- membank: string,enum=EPC|TID|USER|RESERVED
   |  |     |  |  |- wordPointer: integer
   |  |     |  |  `- wordCount: integer
   |  |     |  `- type: string,enum=READ
   |  |     |- [anyOf#1]: object
   |  |     |  |- type: string,enum=WRITE
   |  |     |  `- config: object
   |  |     |     |- membank: string,enum=EPC|TID|USER|RESERVED
   |  |     |     |- wordPointer: integer
   |  |     |     |- data: string
   |  |     |     `- blockSize: integer
   |  |     |- [anyOf#2]: object
   |  |     |  |- type: string,enum=ACCESS
   |  |     |  `- config: object
   |  |     |     `- password: string
   |  |     |- [anyOf#3]: object
   |  |     |  |- type: string,enum=LOCK
   |  |     |  `- config: object
   |  |     |     `- actions: array
   |  |     |        `- []: string,enum=PERMALOCK_USER_BANK|WRITE_LOCK_USER_BANK|WRITE_UNLOCK_USER_BANK|WRITE_LOCK_TID_BANK|WRITE_UNLOCK_TID_BANK|PERMALOCK_EPC_BANK|WRITE_LOCK_EPC_BANK|PERMALOCK_ACCESS_PASSWORD|READ_WRITE_LOCK_ACCESS_PASSWORD|READ_WRITE_UNLOCK_ACCESS_PASSWORD|PERMALOCK_KILL_PASSWORD|READ_WRITE_LOCK_KILL_PASSWORD|READ_WRITE_UNLOCK_KILL_PASSWORD|PERMALOCK_TID_BANK|WRITE_UNLOCK_EPC_BANK
   |  |     `- [anyOf#4]: object
   |  |        |- type: string,enum=KILL
   |  |        `- config: object
   |  |           `- password: string
   |  `- [oneOf#1]: array
   |     `- []: array
   |        `- []: anyOf
   |           |- [anyOf#0]: object
   |           |  |- config: object
   |           |  |  |- membank: string,enum=EPC|TID|USER|RESERVED
   |           |  |  |- wordPointer: integer
   |           |  |  `- wordCount: integer
   |           |  `- type: string,enum=READ
   |           |- [anyOf#1]: object
   |           |  |- type: string,enum=WRITE
   |           |  `- config: object
   |           |     |- membank: string,enum=EPC|TID|USER|RESERVED
   |           |     |- wordPointer: integer
   |           |     |- data: string
   |           |     `- blockSize: integer
   |           |- [anyOf#2]: object
   |           |  |- type: string,enum=ACCESS
   |           |  `- config: object
   |           |     `- password: string
   |           |- [anyOf#3]: object
   |           |  |- type: string,enum=LOCK
   |           |  `- config: object
   |           |     `- actions: array
   |           |        `- []: string,enum=PERMALOCK_USER_BANK|WRITE_LOCK_USER_BANK|WRITE_UNLOCK_USER_BANK|WRITE_LOCK_TID_BANK|WRITE_UNLOCK_TID_BANK|PERMALOCK_EPC_BANK|WRITE_LOCK_EPC_BANK|PERMALOCK_ACCESS_PASSWORD|READ_WRITE_LOCK_ACCESS_PASSWORD|READ_WRITE_UNLOCK_ACCESS_PASSWORD|PERMALOCK_KILL_PASSWORD|READ_WRITE_LOCK_KILL_PASSWORD|READ_WRITE_UNLOCK_KILL_PASSWORD|PERMALOCK_TID_BANK|WRITE_UNLOCK_EPC_BANK
   |           `- [anyOf#4]: object
   |              |- type: string,enum=KILL
   |              `- config: object
   |                 `- password: string
   |- delayBetweenAntennaCycles: object
   |  |- type: string,enum=DISABLED|NO_TAGS|NO_UNIQUE_TAGS
   |  `- duration: integer
   |- tagMetaData: array
   |  `- []: string|object,enum=RSSI|PHASE|SEEN_COUNT|ANTENNA|CHANNEL|PC|XPC|CRC|EPC|TID|USER|RESERVED|MAC|HOSTNAME
   |     |- userDefined: string
   |     `- antennaPortNames: array
   |        `- []: string
   |- radioStartConditions: object
   |  |- type: string,enum=GPI|GPI_WITH_RESTART
   |  `- gpis: array
   |     `- []: object
   |        |- port: integer
   |        |- signal: string,enum=HIGH|LOW
   |        `- debounceTime: integer
   |- radioStopConditions: object
   |  |- duration: integer
   |  |- antennaCycles: integer
   |  |- tagCount: integer
   |  |- durationAfterNoMoreUniqueTags: integer
   |  `- gpis: array
   |     `- []: object
   |        |- port: integer
   |        |- signal: string,enum=HIGH|LOW
   |        `- debounceTime: integer
   |- reportFilter: object
   |  |- duration: integer
   |  |- type: string,enum=RADIO_WIDE|PER_ANTENNA
   |  `- addl_keys: array
   |     `- []: string,enum=TID
   |- rssiFilter: object
   |  `- threshold: integer
   `- beams: array
      `- []: object
         |- azimuth: integer
         |- elevation: integer
         `- polarization: string,enum=TOTAL|THETA|PHI|RHCP|LHCP
```
