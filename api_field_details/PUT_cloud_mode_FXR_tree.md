# PUT /cloud/mode REQUEST — FXR 60/90 (full tree)

```text
`- body: allOf
   |- type: string,enum=SIMPLE|INVENTORY|PORTAL|CONVEYOR|CUSTOM
   |- modeSpecificSettings: oneOf
   |  |- [oneOf#0]: object
   |  |  `- interval: object
   |  |     |- unit: string,enum=seconds|minutes|hours|days
   |  |     `- value: integer
   |  `- [oneOf#1]: object
   |     |- startTrigger: object
   |     |  |- port: integer
   |     |  `- signal: string,enum=HIGH|LOW
   |     `- stopInterval: integer
   |- environment: string,enum=LOW_INTERFERENCE|HIGH_INTERFERENCE|VERY_HIGH_INTERFERENCE|AUTO_DETECT|DEMO
   |- antennas: array
   |  `- []: integer
   |- filter: object
   |  |- value: string
   |  |- match: string,enum=prefix|suffix|regex
   |  `- operation: string,enum=include|exclude
   |- inventoryProtocol: object
   |  `- mode: string,enum=GEN2X|GEN2|HYBRID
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
   |- selects: oneOf
   |  |- [oneOf#0]: array
   |  |  `- []: object
   |  |     |- target: string,enum=SL|S0|S1|S2|S3
   |  |     |- action: string,enum=ASSERTSL_DEASSERTSL|ASSERTSL_NOTHING|NOTHING_DEASSERTSL|NEGATESL_NOTHING|DEASSERTSL_ASSERTSL|DEASSERTSL_NOTHING|NOTHING_ASSERTSL|NOTHING_NEGATESL|INVA_INVB|INVA_NOTHING|NOTHING_INVB|FLIPAB_NOTHING|INVB_INVA|INVB_NOTHING|NOTHING_INVA|NOTHING_FLIPAB
   |  |     |- membank: string,enum=EPC|TID|USER|RES
   |  |     |- pointer: integer
   |  |     |- length: integer
   |  |     |- mask: string
   |  |     `- truncate: integer
   |  `- [oneOf#1]: array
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
   |  |     |  |  `- wordCounter: integer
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
   |  |     |        `- []: string,enum=PERMALOCK_USER_BANK|WRITE_LOCK_USER_BANK|WRITE_UNLOCK_USER_BANK|WRITE_LOCK_TID_BANK|WRITE_UNLOCK_TID_BANK|PERMALOCK_EPC_BANK|WRITE_LOCK_EPC_BANK|PERMALOCK_ACCESS_PASSWORD|READ_WRITE_LOCK_ACCESS_PASSWORD|READ_WRITE_UNLOCK_ACCESS_PASSWORD|PERMALOCK_KILL_PASSWORD|READ_WRITE_LOCK_KILL_PASSWORD|READ_WRITE_UNLOCK_KILL_PASSWORD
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
   |           |  |  `- wordCounter: integer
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
   |           |        `- []: string,enum=PERMALOCK_USER_BANK|WRITE_LOCK_USER_BANK|WRITE_UNLOCK_USER_BANK|WRITE_LOCK_TID_BANK|WRITE_UNLOCK_TID_BANK|PERMALOCK_EPC_BANK|WRITE_LOCK_EPC_BANK|PERMALOCK_ACCESS_PASSWORD|READ_WRITE_LOCK_ACCESS_PASSWORD|READ_WRITE_UNLOCK_ACCESS_PASSWORD|PERMALOCK_KILL_PASSWORD|READ_WRITE_LOCK_KILL_PASSWORD|READ_WRITE_UNLOCK_KILL_PASSWORD
   |           `- [anyOf#4]: object
   |              |- type: string,enum=KILL
   |              `- config: object
   |                 `- password: string
   |- delayBetweenAntennaCycles: object
   |  |- type: string,enum=DISABLED|NO_TAGS|NO_UNIQUE_TAGS
   |  `- duration: integer
   |- tagMetaData: array
   |  `- []: oneOf
   |     |- [oneOf#0]: string,enum=RSSI|PHASE|SEEN_COUNT|ANTENNA|CHANNEL|PC|XPC|CRC|EPC|TID|USER|MAC|HOSTNAME|READER_LOCATION
   |     `- [oneOf#1]: object
   |        |- userDefined: string
   |        |- antennaNames: array
   |        |  `- []: string
   |        |- gpsCoordinates: object
   |        |  |- latitude: number
   |        |  `- longitude: number
   |        `- readerLocation: object
   |           |- latitude: number
   |           |- longitude: number
   |           |- altitude: number
   |           `- userDefined: string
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
   |- component: string
   |- linkProfile: number
   `- payload: string
```
