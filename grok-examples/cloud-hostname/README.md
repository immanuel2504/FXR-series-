# `/cloud/hostName`

_Source priority: Grok audit workbook_

- **GET** - Retrieves reader hostname (`getHostName`)
- **PUT** - Sets reader hostname (`setHostName`)

1 example(s) exported from the spec, 2 proposed (Grok gaps).

> **Note.** Request field is `hostname`; response field is `hostName`.


## Method folders

Examples are split by HTTP method:

```
cloud-hostname/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.configured.PROPOSED.json` | GET | response 200 | `configured` | proposed | yes | Current hostname (Grok suggested fxr90-reader-01; aligned to PUT example) |
| `PUT/request.set_hostName.json` | PUT | request | `set_hostName` | in-spec | yes |  |
| `PUT/request.set_hostName_lab.PROPOSED.json` | PUT | request | `set_hostName_lab` | proposed | yes | Alternate hostname style (Grok Nice-to-Have) |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/hostName" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/hostName" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_hostName.json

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

Then run `python ../validate_pack.py cloud-hostname`.
