# `/cloud/certificates/{certname}`

- **PUT** - Refresh certificate (`setRefreshcertificate`)
- **DELETE** - Delete certificate (`delCertificate`)

1 example(s) exported from the spec, 1 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-certificates-certname/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.set_refreshCertificate_server.json` | PUT | request | `set_refreshCertificate_server` | in-spec | yes |  |
| `parameters.PROPOSED.json` | - | parameters | `-` | proposed | yes | Suggested example values for path/query parameters |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/certificates/reader-server-cert?type=client" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_refreshCertificate_server.json

curl -sk -X DELETE "https://$READER/cloud/certificates/reader-server-cert?type=client" \
  -H "Authorization: Bearer $TOKEN"

```

Path parameter values above come from `parameters.PROPOSED.json`; substitute your own.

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

Then re-run `python ../validate_pack.py cloud-certificates-certname` to confirm it still validates.
