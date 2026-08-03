# `PUT /cloud/config` — situations

## Two big parts

| Object | Customer intent |
|---|---|
| `GPIO-LED` | default GPO/LED + blink/actions on events |
| `READER-GATEWAY` | where tag events go (MQTT, HTTP, TCP, …) |

You can send **one or both**. Sending neither should fail.

## Simple stories

1. **LED on radio start** → GPIO-LED only  
2. **Send tags to MQTT broker** → READER-GATEWAY data mqtt  
3. **Send tags to webhook** → httpPost  
4. **Clear cloud data links** → `connections: []`  
5. **Tune offline buffer** → retention / batching  

## vs other APIs

| Need | Use |
|---|---|
| Data plane tag events | `PUT /cloud/config` → `READER-GATEWAY.endpointConfig.data` |
| Control / management cloud endpoints | `PUT /cloud/cloudConfig` |
| Operating mode / RF | `PUT /cloud/mode` |

## One sentence

**`PUT /cloud/config` = GPIO/LED behaviour + data-plane cloud gateway settings.**
