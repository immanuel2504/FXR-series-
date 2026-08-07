# `/cloud/certificates`

- **GET** - Retrieve installed certificate details (`getCertificates`)
- **PUT** - Install certificate (`setUpdatecertificate`)

1 example(s) exported from the spec, 5 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-certificates/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.installed.PROPOSED.json` | GET | response 200 | `installed` | proposed | yes | One server and one client certificate installed |
| `GET/response.200.none_installed.PROPOSED.json` | GET | response 200 | `none_installed` | proposed | yes | No certificates installed |
| `PUT/request.set_updateCertificate.json` | PUT | request | `set_updateCertificate` | in-spec | yes |  |
| `PUT/request.set_updateCertificate_client.PROPOSED.json` | PUT | request | `set_updateCertificate_client` | proposed | yes | Install a client certificate for mutual-TLS MQTT |
| `PUT/request.set_updateCertificate_app.PROPOSED.json` | PUT | request | `set_updateCertificate_app` | proposed | yes | Install an app certificate with no download auth |
| `PUT/request.set_updateCertificate_inline_pem.PROPOSED.json` | PUT | request | `set_updateCertificate_inline_pem` | proposed | yes | Supply CA content inline instead of pointing at a file |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/certificates" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/certificates" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_updateCertificate.json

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

Then re-run `python ../validate_pack.py cloud-certificates` to confirm it still validates.
