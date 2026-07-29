# Fixed Reader API Unification — share mail

**Subject:** Fixed Reader API Unification — please review differences spreadsheet (Vulcan + Starfish inputs)

**Attachments:**
1. `Fixed_Reader_API_Unification_Not_Matches.xlsx`
2. `api_field_details.zip`

---

Hi Team,

As discussed in the Fixed Reader API unification meeting, we are working toward a **single Fixed Reader API reference** covering **FXR 60 / FXR 90 (Vulcan)** and **FX9600 (Starfish)**.

We have listed the differences between the two reader families in the attached spreadsheet. Please review and fill your team’s columns so we can decide what needs to change in schema/docs and what should stay model-specific.

**Files:**
- `Fixed_Reader_API_Unification_Not_Matches.xlsx` — differences list for review
- `api_field_details.zip` — full field-level details per endpoint (referenced in the **API field details** column)

| Sheet | What it covers | What we need from you |
|---|---|---|
| **1. Path not matches** | Endpoint exists on one product only (exact path + method) | Confirm if the other side supports it (undocumented) or does not support it — use **Meeting action** |
| **2. Field issues** | Same path on both, but request/response fields differ | Fill **Vulcan** / **Starfish** columns: *Why different?* · *Is it needed?* · *How to fix?* |

Please fill your respective columns and send the updated file back. We will use your inputs to align on the next steps for the unified documentation.

Thanks,  
[Your name]
