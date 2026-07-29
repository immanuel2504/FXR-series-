# PUT /cloud/cableLossCompensation — clear notes

**Recheck status:** MATCH (not a real API issue)  
**Side:** REQUEST  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml` / `openapi (2).json`

---

## Verdict

**Not an issue.** Both accept the same request ideas:

### 1) All ports at once

```json
{
  "cableLength": 10,
  "cableLossPerHundredFt": 5
}
```

### 2) Per read point

```json
{
  "1": { "cableLength": 5, "cableLossPerHundredFt": 0 },
  "2": { "cableLength": 15, "cableLossPerHundredFt": 10 }
}
```

Excel looked like PARTIAL/DIFF only because:
- FXR schema uses pattern keys `1`–`8`
- FX9600 schema writes placeholder `"<readPoint>"` (not a real JSON key)

Examples on both already use `"1"`, `"2"`, …

**No client/API change required** for common REST (optional docs-only cleanup of `<readPoint>`).
