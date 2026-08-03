# Filter / Select — tiny end-to-end examples

## Sample tags in the field

```text
Tag A EPC: E280111100001111
Tag B EPC: E280222200002222
Tag C EPC: 3000999900009999
Tag D EPC: E2801111FFFFAAAA
```

---

## Example 1 — Keep EPC prefix `E280` (`filter`)

### Request

```json
{
  "type": "CUSTOM",
  "antennas": [1, 2],
  "transmitPower": 27,
  "filter": {
    "value": "E280",
    "match": "prefix",
    "operation": "include"
  }
}
```

### Result reported

```text
E280111100001111
E280222200002222
E2801111FFFFAAAA
```

Dropped: `3000999900009999`

---

## Example 2 — Drop EPC prefix `E280` (`filter`)

### Request

```json
{
  "type": "CUSTOM",
  "antennas": [1, 2],
  "transmitPower": 27,
  "filter": {
    "value": "E280",
    "match": "prefix",
    "operation": "exclude"
  }
}
```

### Result reported

```text
3000999900009999
```

Dropped: all `E280...` tags

---

## Example 3 — Keep EPC suffix `1111` (`filter`)

### Request

```json
{
  "type": "CUSTOM",
  "antennas": [1],
  "transmitPower": 27,
  "filter": {
    "value": "1111",
    "match": "suffix",
    "operation": "include"
  },
  "query": {
    "sel": "ALL",
    "session": "S1",
    "tagPopulation": 50,
    "target": "A"
  }
}
```

### Result reported

```text
E280111100001111
```

Dropped: B, C, D (do not end with `1111`)

> Note: suffix/regex can be used with `query`. Prefix filter cannot.

---

## Example 4 — Keep only longer prefix `E2801111` (`filter`)

### Request

```json
{
  "type": "CUSTOM",
  "antennas": [1, 2],
  "transmitPower": 27,
  "filter": {
    "value": "E2801111",
    "match": "prefix",
    "operation": "include"
  }
}
```

### Result reported

```text
E280111100001111
E2801111FFFFAAAA
```

Dropped:
```text
E280222200002222
3000999900009999
```

---

## Example 5 — Select by TID mask, then ask SL (`selects` + `query`)

Assume:

```text
Tag A TID matches mask 800600
Tag B TID matches mask 800600
Tag C TID does not match
Tag D TID does not match
```

### Request

```json
{
  "type": "CUSTOM",
  "antennas": [1],
  "transmitPower": [30],
  "selects": [
    {
      "target": "SL",
      "action": "ASSERTSL_NOTHING",
      "membank": "TID",
      "pointer": 6,
      "length": 24,
      "mask": "800600"
    }
  ],
  "query": {
    "sel": "SL",
    "session": "S1",
    "tagPopulation": 10,
    "target": "A"
  }
}
```

### What happens

```text
1) selects marks A and B as SL
2) query asks only SL tags
3) A and B are reported
```

### Result reported

```text
Tag A
Tag B
```

---

## Example 6 — Same select, but ask NOT_SL

Same `selects`, change query:

```json
"query": {
  "sel": "NOT_SL",
  "session": "S1",
  "tagPopulation": 10,
  "target": "A"
}
```

### Result reported

```text
Tag C
Tag D
```

---

## How to build your own quickly

1. Read with no filter:
   ```json
   { "type": "SIMPLE", "query": { "sel": "ALL", "session": "S1", "tagPopulation": 100, "target": "A" } }
   ```
2. Copy common EPC start, e.g. `E280`
3. Use Example 1 with that value
4. Confirm only wanted tags remain
