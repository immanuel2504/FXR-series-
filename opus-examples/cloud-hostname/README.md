# `/cloud/hostName`

- **GET** - Retrieves reader hostname (`getHostName`)
- **PUT** - Sets reader hostname (`setHostName`)

1 example(s) exported from the spec, 1 proposed.

> **Note.** The request field is `hostname` (lowercase) while the response field is `hostName`. Not a defect, but worth calling out in both descriptions.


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
| `GET/response.200.configured.PROPOSED.json` | GET | response 200 | `configured` | proposed | yes | Matches the PUT /cloud/hostName example |
| `PUT/request.set_hostName.json` | PUT | request | `set_hostName` | in-spec | yes |  |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-hostname` to confirm it still validates.
