# `/cloud/cableLossCompensation`

_Source priority: Grok audit workbook_

- **GET** - Retrieves the cableLossCompensation (`getCablelosscompensation`)
- **PUT** - Sets the cableLossCompensation (`setCablelosscompensation`)

2 example(s) exported from the spec, 1 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-cablelosscompensation/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.inline.json` | GET | response 200 | `inline` | in-spec | yes |  |
| `PUT/request.set_cableLossCompensation.json` | PUT | request | `set_cableLossCompensation` | in-spec | yes |  |
| `PUT/request.set_cableLoss_single_port.PROPOSED.json` | PUT | request | `set_cableLoss_single_port` | proposed | yes | One port only (Grok Nice-to-Have) |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/cableLossCompensation" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/cableLossCompensation" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_cableLossCompensation.json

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

Then run `python ../validate_pack.py cloud-cablelosscompensation`.
