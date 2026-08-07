# `/cloud/ntpServer`

_Source priority: Grok audit workbook_

- **GET** - Retrieve the NTP server
- **PUT** - Set NTP server (`updateNtpServer`)

2 example(s) exported from the spec, 2 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-ntpserver/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.configured.PROPOSED.json` | GET | response 200 | `configured` | proposed | yes | Primary NTP (Grok Single Missing #4) |
| `PUT/request.set_ntpServer.json` | PUT | request | `set_ntpServer` | in-spec | yes |  |
| `PUT/request.set_ntpServer_legacy.json` | PUT | request | `set_ntpServer_legacy` | in-spec | yes |  |
| `PUT/request.set_ntpServer_single.PROPOSED.json` | PUT | request | `set_ntpServer_single` | proposed | yes | Primary only (Grok Nice Multi polish) |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/ntpServer" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/ntpServer" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_ntpServer.json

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

Then run `python ../validate_pack.py cloud-ntpserver`.
