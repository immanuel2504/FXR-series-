# `/cloud/start`

- **PUT** - Start RFID Inventory or BLE scan (`startInventory`)

6 example(s) exported from the spec, 0 proposed.

> **Note.** The empty `{}` example is a meaningful default (RFID inventory only). Keep it.


## Method folders

Examples are split by HTTP method:

```
cloud-start/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.start_Inventory.json` | PUT | request | `start_Inventory` | in-spec | yes |  |
| `PUT/request.start_Inventory_with_AutoStart.json` | PUT | request | `start_Inventory with AutoStart` | in-spec | yes |  |
| `PUT/request.start_Inventory_with_ImpinjGen2X.json` | PUT | request | `start_Inventory with ImpinjGen2X` | in-spec | yes |  |
| `PUT/request.start_BLE_only.json` | PUT | request | `start_BLE_only` | in-spec | yes |  |
| `PUT/request.start_RFID_only.json` | PUT | request | `start_RFID_only` | in-spec | yes |  |
| `PUT/request.start_BLE_and_RFID.json` | PUT | request | `start_BLE_and_RFID` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/start" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.start_Inventory.json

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

Then re-run `python ../validate_pack.py cloud-start` to confirm it still validates.
