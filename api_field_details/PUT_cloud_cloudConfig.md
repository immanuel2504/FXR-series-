# PUT /cloud/cloudConfig — deep analysis

**Recheck status:** PARTIAL (Complex / important)  
**Side:** REQUEST  
**Sources:** `FXR90-rest-api.yaml` (`SetImport…` / import cloud config) + `openapi (2).json` (`importCloudConfigReq`)

---

## Executive verdict

**Same overall API idea on both devices.**  
You send one JSON document rooted at `endpointConfig` with three planes:

```text
endpointConfig
├─ control.commandResponse.connections[]
├─ data.event.connections[]
└─ management
   ├─ commandResponse.connections[]
   └─ event.connections[]
```

## Schema trees (both devices)

### FXR 60/90

```text
body
`- endpointConfig
   |- control
   |  `- commandResponse
   |     |- enableLocalRest          << FXR only
   |     `- connections[]
   |        |- name, type, description
   |        `- options
   |           |- endpoint, enableSecurity
   |           |- publishTopic[], subscribeTopic[]
   |           |- additional, security
   |- data
   |  `- event
   |     `- connections[]
   |        |- name, type, description
   |        |- options (endpoint, topics, additional, security)
   |        `- additionalOptions
   |           |- batching, retention
   |           `- dataAck             << FXR only
   `- management
      |- commandResponse
      |  |- enableLocalRest          << FXR only
      |  `- connections[] + options (same MQTT style)
      `- event
         `- connections[] + options (same MQTT style)
```

### FX9600

```text
body
`- endpointConfig
   |- control
   |  `- commandResponse
   |     `- connections[]
   |        |- name, type, description
   |        |- options (anyOf)
   |        |  |- endpoint (object|string), enableSecurity
   |        |  |- publishTopic[], subscribeTopic[]
   |        |  |- additional, security
   |        |  `- basicAuthentication  << FX9600 only
   |        `- additionalOptions       << on control (FX9600)
   |           |- batching, retention
   |- data
   |  `- event
   |     `- connections[]
   |        |- name, type, description
   |        |- options (anyOf)
   |        |  |- endpoint, enableSecurity, publishTopic[]
   |        |  |- additional, security, basicAuthentication
   |        |  |- URL, tcpipport, keyStrokeDelayInMs, lineEnding  << non-MQTT
   |        |  `- additionalConfig
   |        `- additionalOptions
   |           |- batching, retention
   |           (no dataAck)
   `- management
      |- commandResponse
      |  `- connections[] + options + basicAuthentication
      |     + additionalOptions (batching, retention)
      `- event
         `- connections[] + options (+ URL) + additionalOptions
```

### Diff highlights on the trees

| Mark | Meaning |
|---|---|
| `enableLocalRest` | FXR only |
| `dataAck` | FXR only |
| `basicAuthentication` | FX9600 only |
| `additionalOptions` on control/management | FX9600 only |
| `URL` / `tcpipport` / keyboard fields | FX9600 only |
| MQTT `options` core | Shared |

---

**PARTIAL is correct** — but the Excel row looks huge mainly because of **OpenAPI expansion noise** (`anyOf#N`, `oneOf#N`, `publishTopic` vs `publishTopic[]`), not because every listed path is a separate product feature.

After normalizing paths (strip `[]` / `anyOf` / `oneOf`):

| | Count |
|---|---|
| Shared paths | ~134 |
| FXR-only (real) | ~8 |
| FX9600-only (real) | ~83 (many are repeated across 4 connection planes) |

---

## What is NOT the issue (Excel noise)

These look like DIFF/PARTIAL in Excel but are **not** separate product issues:

1. **`anyOf#0/#1/#2` on cleanSession, clientId, qos, …** — same MQTT fields, alternate schema branches on FX9600.  
2. **`publishTopic` vs `publishTopic[]`** — same field; array items notation.  
3. **`number` vs `integer`** on port / qos / keepAlive / delays — schema typing, same JSON numbers.  
4. **Repeating the same delta on control + data + management** — one feature × multiple planes.

---

## Real issues (prioritized)

### P0 — Must decide for a common client

#### 1) `enableLocalRest` — **FXR only**

```text
endpointConfig.control.commandResponse.enableLocalRest
endpointConfig.management.commandResponse.enableLocalRest
```

FXR can enable local REST for control/management via cloudConfig.  
FX9600 schema has **no** `enableLocalRest`.

**Scenario:** Common config that sets `enableLocalRest: true` works on FXR; FX9600 may reject or ignore unknown field depending on device validation.

#### 2) `dataAck` — **FXR only** (data plane)

```text
endpointConfig.data.event.connections[].additionalOptions.dataAck
  ├─ enable
  ├─ responseTopic
  └─ correlationFieldName
```

FXR supports data acknowledgement options on the **data** connection.  
FX9600 has **no** `dataAck` block.

**Scenario:** Tag-data ACK / correlation config is FXR-specific in OpenAPI.

#### 3) Connection auth helpers — **FX9600 only**

```text
connections[].options.basicAuthentication.{username,password}
```

Present on FX9600 connection options; **not** in FXR cloudConfig schema.

**Scenario:** MQTT username/password under `basicAuthentication` is documented for FX9600 only (FXR may use security/cert paths instead).

#### 4) Extra `additionalOptions` on control / management — **FX9600 only**

FXR mainly exposes rich `additionalOptions` (batching/retention) on **data.event**.  
FX9600 also documents `additionalOptions.batching` + `additionalOptions.retention` on:

- `control.commandResponse.connections[]`
- `management.commandResponse.connections[]`
- `management.event.connections[]`

**Scenario:** Batching/retention on control/management planes is FX9600-schema-only; FXR may not accept those blocks there.

---

### P1 — Shape / naming differences (adapter or align docs)

#### 5) MQTT `retain` + `alpnProtocolNames` — **FX9600 only**

```text
options.additional.retain
options.additional.alpnProtocolNames
```

#### 6) Security tree variants — **FX9600 richer / differently named**

Same idea (TLS/certs), different nesting on some planes:

| Concept | FXR (typical) | FX9600 (extra / alt) |
|---|---|---|
| Key format | `security.keyFormat` | also `keyFormant` typo path in some branches* |
| Verify host | `verifyHostName` / peer flags | also `verifyHost` |
| Auth bundle | flatter security fields | `security.authenticationType` + `authenticationOptions{...}` |
| Local certs | — | `useLocalCerts` |

\*Confirm typo `keyFormant` in FX9600 schema if present — docs bug risk.

#### 7) `endpoint` type — **object (FXR) vs object\|string (FX9600)**

FX9600 allows `options.endpoint` as object **or** string in some branches.  
FXR models endpoint as object (`hostName`, `port`, `protocol`).

#### 8) Non-MQTT data connection knobs — **FX9600 only**

On `data.event.connections[].options`:

- `URL`
- `tcpipport`
- `keyStrokeDelayInMs`
- `lineEnding`

These look like **HTTP / TCP / keyboard / USB-style** endpoints, not pure MQTT.  
FXR cloudConfig schema is more MQTT-centric for the shared connection model.

#### 9) `subscribeTopic` on event planes

FXR documents `subscribeTopic` (array) on **data.event** and **management.event**.  
Normalized compare shows those paths as FXR-leaning; FX9600 still has subscribeTopic on commandResponse MQTT connections.  
**Action:** treat event-plane subscribeTopic as a verify-on-device item (schema gap vs real support).

---

### P2 — Low impact (typing / docs)

- `number` vs `integer` on ports, qos, keepAlive, delays  
- Optional `null` on FXR `data…batching` vs object-only on FX9600  
- `hostName` vs `hostname` casing in alternate schema branches  

These rarely break a careful client if values are plain JSON numbers/strings.

---

## Shared happy path (works as the common core)

Both sides share this MQTT-style connection skeleton:

```json
{
  "endpointConfig": {
    "control": {
      "commandResponse": {
        "connections": [
          {
            "name": "ctrl",
            "type": "MQTT",
            "description": "control",
            "options": {
              "endpoint": { "hostName": "broker.example", "port": 8883, "protocol": "ssl" },
              "enableSecurity": true,
              "publishTopic": ["reader/ctrl/pub"],
              "subscribeTopic": ["reader/ctrl/sub"],
              "additional": {
                "clientId": "reader-1",
                "cleanSession": true,
                "keepAlive": 60,
                "qos": 0,
                "reconnectDelay": 1,
                "reconnectDelayMax": 60
              },
              "security": {
                "installedCertificateName": "clientCert",
                "installedCertificateType": "client"
              }
            }
          }
        ]
      }
    },
    "data": {
      "event": {
        "connections": [
          {
            "name": "data",
            "type": "MQTT",
            "options": {
              "endpoint": { "hostName": "broker.example", "port": 8883, "protocol": "ssl" },
              "publishTopic": ["reader/data"],
              "additional": { "clientId": "reader-1-data", "qos": 0 }
            },
            "additionalOptions": {
              "batching": { "reportingInterval": 5, "maxPayloadSizePerReport": 1000 },
              "retention": { "maxNumEvents": 100, "maxEventRetentionTimeInMin": 60, "throttle": 0 }
            }
          }
        ]
      }
    },
    "management": {
      "commandResponse": { "connections": [] },
      "event": { "connections": [] }
    }
  }
}
```

Use this as the **common subset**. Add FXR-only or FX9600-only blocks only when targeting that model.

---

## Scenario: one config file for both readers

| Config feature | FXR | FX9600 | Common? |
|---|---|---|---|
| MQTT broker host/port/topics | Yes | Yes | **Yes** |
| Data batching/retention | Yes (data plane) | Yes (data + more planes) | **Yes on data** |
| `enableLocalRest` | Yes | No in schema | **FXR-only** |
| `dataAck` | Yes | No in schema | **FXR-only** |
| `basicAuthentication` | No in schema | Yes | **FX9600-only** |
| `retain` / ALPN | No in schema | Yes | **FX9600-only** |
| Keyboard/URL/tcpip options | No | Yes | **FX9600-only** |

**Client strategy:** ship a shared MQTT core; gate advanced blocks with `Applies to: FXR` / `Applies to: FX9600`.

---

## Unification recommendations

1. **Document `Applies to` at field-group level** (not only at path level).  
2. **Common core** = MQTT connection options + data `additionalOptions.batching/retention`.  
3. Decide fate of **FXR `enableLocalRest` + `dataAck`** (add to FX9600, or mark FXR-series-only).  
4. Decide fate of **FX9600 `basicAuthentication`, `retain`, ALPN, non-MQTT options, control/management additionalOptions** (add to FXR, or FX9600-only).  
5. Clean OpenAPI noise: collapse `anyOf` MQTT option duplicates; use one `publishTopic: string[]` style.  
6. Do **not** treat Excel’s long `$[].…[anyOf#N]` lists as dozens of unique product gaps.

---

## Verdict

**PARTIAL — real nested feature deltas on top of a shared `endpointConfig` MQTT core.**

Excel’s enormous Only-FXR / Only-FX9600 lists are **mostly modeling noise + repeated planes**.  
Focus unification on the **P0/P1 themes** above, not every expanded path.
