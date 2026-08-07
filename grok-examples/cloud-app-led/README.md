# `/cloud/app-led`

_Source priority: Grok audit workbook_

- **GET** - Retrieves application LED state (`getAppled`)
- **PUT** - Updates application LED state (`setAppled`)

1 example(s) exported from the spec, 4 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-app-led/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.default_state.PROPOSED.json` | GET | response 200 | `default_state` | proposed | yes | LED under reader control (Grok Nice-to-Have: on vs off) |
| `GET/response.200.overridden_state.PROPOSED.json` | GET | response 200 | `overridden_state` | proposed | yes | LED overridden by PUT /cloud/app-led |
| `PUT/request.set_appled.json` | PUT | request | `set_appled` | in-spec | yes |  |
| `PUT/request.set_appled_solid_green.PROPOSED.json` | PUT | request | `set_appled_solid_green` | proposed | yes | Solid green (Grok Medium #8) |
| `PUT/request.set_appled_off.PROPOSED.json` | PUT | request | `set_appled_off` | proposed | yes | Turn off / return to reader control |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/app-led" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/app-led" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_appled.json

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

Then run `python ../validate_pack.py cloud-app-led`.
