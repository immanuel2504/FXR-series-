# `/cloud/app-led`

- **GET** - Retrieves application LED state (`getAppled`)
- **PUT** - Updates application LED state (`setAppled`)

1 example(s) exported from the spec, 4 proposed.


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
| `GET/response.200.default_state.PROPOSED.json` | GET | response 200 | `default_state` | proposed | yes | LED under reader control |
| `GET/response.200.overridden_state.PROPOSED.json` | GET | response 200 | `overridden_state` | proposed | yes | LED overridden by PUT /cloud/app-led |
| `PUT/request.set_appled.json` | PUT | request | `set_appled` | in-spec | yes |  |
| `PUT/request.set_appled_solid_green.PROPOSED.json` | PUT | request | `set_appled_solid_green` | proposed | yes | Solid green, no expiry |
| `PUT/request.set_appled_off.PROPOSED.json` | PUT | request | `set_appled_off` | proposed | yes | Return the LED to reader control |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-app-led` to confirm it still validates.
