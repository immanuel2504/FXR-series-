# Delete — `DELETE /cloud/certificates/{certname}`

No JSON body. Use **query** parameter `type`.

| Example | Call |
|---|---|
| Delete client cert | `DELETE /cloud/certificates/DOCK01_CLIENT?type=client` |
| Delete app cert | `DELETE /cloud/certificates/DOCK01_APP?type=app` |

**Cannot delete `server` type** via this API.

Confirm with `GET /cloud/certificates` before and after.
