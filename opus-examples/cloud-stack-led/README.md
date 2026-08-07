# `/cloud/stack-led`

- **GET** - Retrieves stack LED state (`getStackled`)
- **PUT** - Updates stack LED state (`setStackled`)

2 example(s) exported from the spec, 2 proposed.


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
| `GET/response.200.solid_green.PROPOSED.json` | GET | response 200 | `solid_green` | proposed | yes | Solid green, no expiry |
| `GET/response.200.flashing_red_with_countdown.PROPOSED.json` | GET | response 200 | `flashing_red_with_countdown` | proposed | yes | Flashing red alert with time remaining |
| `PUT/request.red_high_alert.json` | PUT | request | `red_high_alert` | in-spec | yes | Color:Red, Brightness:High, Flashing |
| `PUT/request.green_solid.json` | PUT | request | `green_solid` | in-spec | yes | Color:Green, Brightness:Low(Default), Solid |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-stack-led` to confirm it still validates.
