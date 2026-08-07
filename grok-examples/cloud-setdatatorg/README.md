# `/cloud/setdataToRG`

_Source priority: Grok audit workbook_

- **PUT** - Set Data to RG (`setDataToRG`)

1 example(s) exported from the spec, 0 proposed (Grok gaps).

> **Note.** Grok audit asked to replace `{}` with a real payload. Schema is `additionalProperties: false, maxProperties: 0` — empty `{}` is the only valid body. Keep it; document that fields are rejected.

| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT.request.set_dataToRG.json` | PUT | request | `set_dataToRG` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/setdataToRG" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT.request.set_dataToRG.json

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

Then run `python ../validate_pack.py cloud-setdatatorg`.
