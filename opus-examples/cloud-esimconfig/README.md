# `/cloud/eSimConfig`

- **GET** - Gets the eSIM configuration (`getEsimConfig`)
- **PUT** - Sets the eSIM configuration (`setEsimConfig`)

3 example(s) exported from the spec, 2 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-esimconfig/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.profiles_present.PROPOSED.json` | GET | response 200 | `profiles_present` | proposed | yes | Two profiles, one active - nickname matches PUT /cloud/eSimConfig |
| `GET/response.200.no_profiles.PROPOSED.json` | GET | response 200 | `no_profiles` | proposed | yes | eSIM present but no profile downloaded |
| `PUT/request.set_eSimConfig_enable.json` | PUT | request | `set_eSimConfig_enable` | in-spec | yes |  |
| `PUT/request.set_eSimConfig_add.json` | PUT | request | `set_eSimConfig_add` | in-spec | yes |  |
| `PUT/request.set_eSimConfig_delete.json` | PUT | request | `set_eSimConfig_delete` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/eSimConfig" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/eSimConfig" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_eSimConfig_enable.json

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

Then re-run `python ../validate_pack.py cloud-esimconfig` to confirm it still validates.
