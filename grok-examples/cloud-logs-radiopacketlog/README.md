# `/cloud/logs/radioPacketLog`

_Source priority: Grok audit workbook_

- **GET** - Retrieve radioPacketLog
- **DELETE** - Purge Log

0 example(s) exported from the spec, 1 proposed (Grok gaps).

| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET.response.200.download.PROPOSED.json` | GET | response 200 | `download` | proposed | yes | radioPacketLog download |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/logs/radioPacketLog" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X DELETE "https://$READER/cloud/logs/radioPacketLog" \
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

Then run `python ../validate_pack.py cloud-logs-radiopacketlog`.
