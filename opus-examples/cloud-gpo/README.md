# `/cloud/gpo`

- **GET** - Retrieves the GPO status
- **PUT** - Updates GPO port state (`setGpo`)

1 example(s) exported from the spec, 4 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-gpo/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.all_low.PROPOSED.json` | GET | response 200 | `all_low` | proposed | yes | All outputs de-asserted |
| `GET/response.200.port_3_high.PROPOSED.json` | GET | response 200 | `port_3_high` | proposed | yes | After PUT /cloud/gpo set port 3 HIGH |
| `PUT/request.set_gpo.json` | PUT | request | `set_gpo` | in-spec | yes |  |
| `PUT/request.set_gpo_port1_high.PROPOSED.json` | PUT | request | `set_gpo_port1_high` | proposed | yes | Assert GPO 1 |
| `PUT/request.set_gpo_port3_low.PROPOSED.json` | PUT | request | `set_gpo_port3_low` | proposed | yes | De-assert GPO 3 |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/gpo" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/gpo" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_gpo.json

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

Then re-run `python ../validate_pack.py cloud-gpo` to confirm it still validates.
