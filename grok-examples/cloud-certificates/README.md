# `/cloud/certificates`

_Source priority: Grok audit workbook_

- **GET** - Retrieve installed certificate details (`getCertificates`)
- **PUT** - Install certificate (`setUpdatecertificate`)

1 example(s) exported from the spec, 5 proposed (Grok gaps).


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
| `GET/response.200.installed.PROPOSED.json` | GET | response 200 | `installed` | proposed | yes | Installed list (Grok Single Missing / Nice-to-Have) |
| `GET/response.200.none_installed.PROPOSED.json` | GET | response 200 | `none_installed` | proposed | yes | Empty list |
| `PUT/request.set_updateCertificate.json` | PUT | request | `set_updateCertificate` | in-spec | yes |  |
| `PUT/request.set_updateCertificate_client.PROPOSED.json` | PUT | request | `set_updateCertificate_client` | proposed | yes | Client cert for mTLS MQTT (Grok High #5) |
| `PUT/request.set_updateCertificate_app.PROPOSED.json` | PUT | request | `set_updateCertificate_app` | proposed | yes | App certificate, no download auth |
| `PUT/request.set_updateCertificate_inline_pem.PROPOSED.json` | PUT | request | `set_updateCertificate_inline_pem` | proposed | yes | Inline CA content |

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

Add under the operation `examples:` map in `FXR90-rest-api.yaml`, drop `.PROPOSED`:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file
```

Then run `python ../validate_pack.py cloud-certificates`.
