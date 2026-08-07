# `/cloud/impinjGen2X`

- **GET** - Get Impinj Gen2X configuration (`getImpinjGen2X`)
- **PUT** - Set Impinj Gen2X configuration (`setImpinjGen2X`)

18 example(s) exported from the spec, 0 proposed.

> **Note.** The `empty` response example represents an unconfigured reader. Keep it.


## Method folders

Examples are split by HTTP method:

```
cloud-impinjgen2x/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.empty.json` | GET | response 200 | `empty` | in-spec | yes |  |
| `GET/response.200.fastID_configured.json` | GET | response 200 | `fastID_configured` | in-spec | yes |  |
| `GET/response.200.tagFocus_configured.json` | GET | response 200 | `tagFocus_configured` | in-spec | yes |  |
| `GET/response.200.tagProtect_configured.json` | GET | response 200 | `tagProtect_configured` | in-spec | yes |  |
| `GET/response.200.tagQuieting_basic_configured.json` | GET | response 200 | `tagQuieting_basic_configured` | in-spec | yes |  |
| `GET/response.200.tagQuieting_advanced_configured.json` | GET | response 200 | `tagQuieting_advanced_configured` | in-spec | yes |  |
| `PUT/request.enable_fastID.json` | PUT | request | `enable_fastID` | in-spec | yes |  |
| `PUT/request.disable_fastID.json` | PUT | request | `disable_fastID` | in-spec | yes |  |
| `PUT/request.protect_tag.json` | PUT | request | `protect_tag` | in-spec | yes |  |
| `PUT/request.unprotect_tag.json` | PUT | request | `unprotect_tag` | in-spec | yes |  |
| `PUT/request.enable_protect_read.json` | PUT | request | `enable_protect_read` | in-spec | yes |  |
| `PUT/request.disable_protect_read.json` | PUT | request | `disable_protect_read` | in-spec | yes |  |
| `PUT/request.enable_tagFocus.json` | PUT | request | `enable_tagFocus` | in-spec | yes |  |
| `PUT/request.disable_tagFocus.json` | PUT | request | `disable_tagFocus` | in-spec | yes |  |
| `PUT/request.quiet_tags.json` | PUT | request | `quiet_tags` | in-spec | yes |  |
| `PUT/request.unquiet_tags.json` | PUT | request | `unquiet_tags` | in-spec | yes |  |
| `PUT/request.advanced_quiet_tags.json` | PUT | request | `advanced_quiet_tags` | in-spec | yes |  |
| `PUT/request.advanced_unquiet_tags.json` | PUT | request | `advanced_unquiet_tags` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/impinjGen2X" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/impinjGen2X" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.enable_fastID.json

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

Then re-run `python ../validate_pack.py cloud-impinjgen2x` to confirm it still validates.
