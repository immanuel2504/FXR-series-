# `/cloud/stack-led`

_Source priority: Grok audit workbook_

- **GET** - Retrieves stack LED state (`getStackled`)
- **PUT** - Updates stack LED state (`setStackled`)

2 example(s) exported from the spec, 3 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-stack-led/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.solid_green.PROPOSED.json` | GET | response 200 | `solid_green` | proposed | yes | Solid green (Grok Nice-to-Have: flashing vs solid) |
| `GET/response.200.flashing_red_with_countdown.PROPOSED.json` | GET | response 200 | `flashing_red_with_countdown` | proposed | yes | Flashing red alert with countdown |
| `PUT/request.red_high_alert.json` | PUT | request | `red_high_alert` | in-spec | yes | Color:Red, Brightness:High, Flashing |
| `PUT/request.green_solid.json` | PUT | request | `green_solid` | in-spec | yes | Color:Green, Brightness:Low(Default), Solid |
| `PUT/request.amber_med_flash.PROPOSED.json` | PUT | request | `amber_med_flash` | proposed | yes | Extra color/brightness (Grok Nice Multi polish) |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/stack-led" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/stack-led" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.red_high_alert.json

```

## Folding a file back into the spec

Add under the operation `examples:` map in `FXR90-rest-api.yaml`, drop `.PROPOSED`:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file
```

Then run `python ../validate_pack.py cloud-stack-led`.
