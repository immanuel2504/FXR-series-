# `/cloud/region`

_Source priority: Grok audit workbook_

- **GET** - Retrieves reader region information (`getRegion`)
- **PUT** - Update region information (`setRegion`)

2 example(s) exported from the spec, 3 proposed (Grok gaps).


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
| `GET/response.200.india.PROPOSED.json` | GET | response 200 | `india` | proposed | yes | Second country sample (Grok Nice-to-Have) |
| `PUT/request.set_region.json` | PUT | request | `set_region` | in-spec | yes |  |
| `PUT/request.set_region_india.PROPOSED.json` | PUT | request | `set_region_india` | proposed | yes | India (Grok Medium #10) |
| `PUT/request.set_region_usa.PROPOSED.json` | PUT | request | `set_region_usa` | proposed | yes | USA |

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

Add under the operation `examples:` map in `FXR90-rest-api.yaml`, drop `.PROPOSED`:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file
```

Then run `python ../validate_pack.py cloud-region`.
