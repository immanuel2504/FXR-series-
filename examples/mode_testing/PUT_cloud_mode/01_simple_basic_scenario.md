# SIMPLE mode scenario — what actually happens

This explains the behavior of `01_simple_basic.json`.

## Config used

```json
{
  "type": "SIMPLE",
  "antennas": [1, 2, 3, 4],
  "transmitPower": 31.5,
  "antennaStopCondition": {
    "type": "DURATION",
    "value": 400
  },
  "query": {
    "sel": "ALL",
    "session": "S2",
    "tagPopulation": 2000,
    "target": "AB"
  },
  "inventoryProtocol": {
    "mode": "GEN2"
  },
  "radioStartConditions": {
    "type": "GPI",
    "gpis": [
      {
        "port": 1,
        "signal": "HIGH"
      }
    ]
  },
  "radioStopConditions": {
    "duration": 60
  }
}
```

## Setup saved on reader

```text
Mode: SIMPLE
Antennas: 1, 2, 3, 4 at 31.5 dBm
Start only when GPI1 = HIGH
Each antenna dwell ~400
Auto-stop after 60 seconds
Report tags once (SIMPLE default)
```

---

## Step-by-step

### 1. You send this body

```text
PUT /cloud/mode
```

Reader only **saves** the config.  
No reading yet.

### 2. You start

```text
PUT /cloud/start
```

Reader is ready, but RF does **not** start yet  
because `radioStartConditions` says wait for GPI.

### 3. Waiting

```text
Sensor / button on GPI port 1 is still LOW
→ reader waits
→ no tags are read yet
```

### 4. GPI becomes HIGH

```text
Door sensor / button → GPI1 = HIGH
```

Now radio starts inventoring tags.

### 5. Reading starts (antenna rotation)

```text
Antenna 1  → ~400
Antenna 2  → ~400
Antenna 3  → ~400
Antenna 4  → ~400
Antenna 1  → ~400
... keeps cycling
```

That rotation is `antennaStopCondition`.

### 6. Tags are reported

- Tag enters field → reported **once** (SIMPLE default)
- Same tag stays there → not reported again
- New tag appears → reported once

Also uses:

- Gen2 protocol
- query: look for many tags (`tagPopulation: 2000`), session S2, target AB

### 7. After 60 seconds

```text
radioStopConditions.duration = 60
```

Reader **stops by itself**.  
You do not need `PUT /cloud/stop` for this case (though you still can).

---

## Timeline picture

```text
PUT /cloud/mode     → config saved
PUT /cloud/start     → armed, waiting
        |
        |  (waiting for GPI1 HIGH)
        v
GPI1 = HIGH         → RF starts
Ant1→2→3→4→1…     → reading tags
        |
        |  (about 60 seconds)
        v
Auto stop           → reading ends
```

---

## Real-world example

Packing station:

1. Operator opens app / system calls start
2. Reader waits
3. Operator presses foot pedal / item breaks sensor (GPI HIGH)
4. Reader reads tags on antennas 1–4 for 60 seconds
5. Stops automatically

That’s what this scenario does.

---

## Field roles in this scenario

| Field | Role |
|---|---|
| `type: SIMPLE` | Basic inventory; report each tag once by default |
| `antennas` / `transmitPower` | Which ports and how strong |
| `antennaStopCondition` | How long on each antenna before switching |
| `radioStartConditions` | When reading begins (GPI1 HIGH) |
| `radioStopConditions` | When whole reading ends (60 seconds) |
| `query` / `inventoryProtocol` | How Gen2 inventory is performed |
