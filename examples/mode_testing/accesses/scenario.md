# `accesses` — situations

## Shape (READ)

```json
"accesses": [
  {
    "type": "READ",
    "config": {
      "membank": "TID",
      "wordPointer": 0,
      "wordCounter": 6
    }
  }
]
```

## Situation

Inventory finds tags, but you also need the TID memory contents.

`accesses` with `READ` runs a Gen2 Read after the tag is inventoried.

## Types in one sentence

| type | Meaning |
|---|---|
| READ | read memory words |
| WRITE | write memory words |
| ACCESS | open secured tag with password |
| LOCK | lock/unlock banks or passwords |
| KILL | permanently kill tag |

## Common mistakes

| Mistake | Fix |
|---|---|
| INVENTORY + accesses | use CUSTOM/SIMPLE |
| reportFilter + accesses | remove one of them |
| tagMetaData includes TID/EPC/USER | keep only ANTENNA/RSSI (etc. non-bank) |

## One sentence

**`accesses` = Gen2 Read/Write/Lock/Kill/Access operations on tags during mode.**
