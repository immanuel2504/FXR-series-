# `/cloud/gpi`

_Source priority: Grok audit workbook_

- **GET** - Get GPI Status (`getGPIStatus`)

0 example(s) exported from the spec, 2 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-gpi/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.all_low.PROPOSED.json` | GET | response 200 | `all_low` | proposed | yes | No input asserted (Grok Single Missing / Nice-to-Have) |
| `GET/response.200.port_3_asserted.PROPOSED.json` | GET | response 200 | `port_3_asserted` | proposed | yes | GPI 3 HIGH |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/gpi" \
  -H "Authorization: Bearer $TOKEN"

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

Then run `python ../validate_pack.py cloud-gpi`.
