# GET /cloud/cableLossCompensation — clear notes

**Recheck status:** MATCH (not a real API issue)  
**Side:** RESPONSE  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml` / `openapi (2).json`

---

## Verdict

**Not an issue.** Both return the same JSON:

```json
{
  "1": { "cableLength": 10, "cableLossPerHundredFt": 5 },
  "2": { "cableLength": 20, "cableLossPerHundredFt": 8 }
}
```

Excel looked different only because FX9600 OpenAPI uses placeholder `"<readPoint>"` while FXR uses keys `1`–`8`. Real examples on both use `"1"`, `"2"`, …

**No change required.**
