# `/cloud/region`

- **GET** - Retrieves reader region information (`getRegion`)
- **PUT** - Update region information (`setRegion`)

2 example(s) exported from the spec, 2 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-region/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.multiple_values.json` | GET | response 200 | `multiple_values` | in-spec | yes |  |
| `PUT/request.set_region.json` | PUT | request | `set_region` | in-spec | yes |  |
| `PUT/request.set_region_india.PROPOSED.json` | PUT | request | `set_region_india` | proposed | yes | India |
| `PUT/request.set_region_usa.PROPOSED.json` | PUT | request | `set_region_usa` | proposed | yes | United States |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/region" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/region" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_region.json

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

Then re-run `python ../validate_pack.py cloud-region` to confirm it still validates.
