# Meeting: Fixed Reader common API reference

**Audience:** Docs / API / product stakeholders  
**Goal:** Align on one Fixed Reader API reference for FXR 60, FXR 90, and FX9600 (Starfish), and how to handle scheme differences.

---

## 1. Why we are here

While working on **Fixed Reader API reference documentation**, the plan was to create a **single API reference** for fixed reader models:

- FXR 60  
- FXR 90  
- FX9600 (Starfish)

We found that:

- **FXR 60 and FXR 90 use the same API scheme**  
- **FX9600 uses a different scheme**

To create one common document, we analysed how close those schemes really are.

**Discussion question:** Do we still agree the goal is **one unified Fixed Reader API reference**, not three separate documents?

---

## 2. What we compared

- Compared published **OpenAPI REST specs** for FXR series and FX9600  
- This shows what is **documented**, not every possible hidden device behaviour  
- Combined operations: about **81 APIs**  
- **41** share the **same path and method** on both — main base for a common scheme  
- The rest are documented on **one side only**

**Discussion question:** For APIs present on only one side — treat as model-only in the doc now, or first confirm with **firmware** whether the other device supports them (even if undocumented)?

---

## 3. Inventory finding

### FXR 60/90 extras (path in FXR OpenAPI only)
APIs appear in the FXR specification but **not** in the FX9600 OpenAPI. From specs alone we cannot confirm whether they are:

- **undocumented on FX9600** (device may still support the same or similar REST/MQTT behaviour), or  
- **not supported on FX9600**

**Ask for firmware / product:**  
For each FXR-only path — **confirm if FX9600 supports this (undocumented), or firmware confirms FX9600 does not support it.**

Until that confirmation, document these as **Applies to: FXR 60, FXR 90 only**.

Share list: `Fixed_Reader_API_Unification_Not_Matches.xlsx` (sheets: **1. Path not matches**, **2. Field not matches**).

### FX9600 extras (path in FX9600 OpenAPI only)
APIs appear in the FX9600 specification but not in the FXR 60/90 OpenAPI. From specs alone we cannot confirm whether they are:

- **undocumented on FXR**, or  
- **not supported on FXR**

**Ask for firmware / product:**  
For each FX9600-only path — **confirm if FXR 60/90 supports this (undocumented), or firmware confirms FXR does not support it.**

Until that confirmation, document these as **Applies to: FX9600 only**.

**Conclusion:** Inventory = what is **documented** on each side. Live device support needs **firmware confirmation** beyond OpenAPI.

**Decision needed:** Owner for firmware confirmation of one-side-only APIs (docs escalate; firmware answers support yes/no).

---

## 4. Even common APIs can differ in fields

Even when an operation is present on **both** products with the same path and method, **request/response fields are not always the same**.

**In other words:** the API call can match, but the **data contract can still differ**.

### What we typically see

- **Common fields** — same names/purpose on both → shared scheme  
- **FXR-only fields** — extra information only in FXR schema  
- **FX9600-only fields** — extra or differently shaped fields only in FX9600 schema  
- **Same name, different shape** — nested structure differs, or body vs query  

### Questions we asked for every shared operation

1. Which fields are present on both?  
2. Which fields are only on one side?  
3. Do shared field names actually mean the same shape?  

### Classification

| Status | Meaning |
|---|---|
| **MATCH** | Fields align → reuse as-is |
| **PARTIAL** | Shared core + extras → mark extras by model |
| **DIFF** | Shape/location incompatible → model-specific handling / adapter |

**Discussion question:** Are we aligned that “same API” in the doc must still show **field-level model differences**?

---

## 5. Proposed way to unify the document

Keep **one API reference**, and mark support at **two levels**.

### A. Method / path level

- **Applies to:** FXR 60, FXR 90, FX9600  
- **Applies to:** FXR 60, FXR 90 only  
- **Applies to:** FX9600 only  

### B. Field level

- Applies to **all models**  
- Applies to **FXR series only**  
- Applies to **FX9600 only**  
- If shape differs: show **common intent** + **model-specific format**  

This lets us publish one document without pretending every field works the same on every reader. FXR 60 and FXR 90 can stay grouped as **FXR series** where the scheme is the same.

### Decisions needed

1. Approve **Applies to** at path and field level?  
2. For DIFF cases: document **both shapes side by side**, or one preferred common shape + notes?  
3. Should OpenAPI use model tags (e.g. `x-device-support`) so docs can generate automatically?  

---

## 6. Suggested content priority

1. Document **MATCH** first (common core wins)  
2. Document **PARTIAL** with shared fields + model-only extras  
3. Handle **DIFF** carefully (harder structural mismatches)  
4. Add **model-only** APIs with clear **Applies to** labels  

**Discussion question:** Publish common core first, or a full unified draft with model tags?

---

## 7. Decisions to capture in the meeting

| # | Decision | Owner / answer |
|---|---|---|
| 1 | Proceed with **one unified Fixed Reader API reference**? | |
| 2 | Mark support at **path** and **field** level? | |
| 3 | Treat one-side-only APIs as **model-specific** until firmware confirms otherwise? | |
| 4 | For DIFF fields: **side-by-side** vs **one common shape + notes**? | |
| 5 | **Firmware owner** to confirm: for FXR-only paths — does FX9600 support (undocumented) or not? For FX9600-only paths — does FXR support (undocumented) or not? | |
| 6 | Next deliverable: sample unified page (one MATCH + one PARTIAL + one DIFF)? Due date? | |

---

## 8. Closing line

Our analysis shows we can still aim for **one Fixed Reader API reference** for FXR 60, FXR 90, and FX9600 — but only if the document clearly states **which APIs and which fields apply to which models**. Same path does not always mean same fields.

---

## Spoken short version

> We planned one Fixed Reader API reference for FXR 60, FXR 90, and FX9600. FXR 60 and 90 share one scheme; FX9600 is different. Comparing both OpenAPI specs, we found about 81 APIs total, with 41 common by path and method. Each side also has extras the other spec doesn’t list — we need firmware to confirm whether those are undocumented-but-supported or not supported. Even for the common 41, fields often differ. So we propose one document with “Applies to” at method level and field level.

---

## Related materials

- OpenAPI sources: `FXR90-rest-api.yaml`, `openapi.yaml`  
- Detail trees: `api_field_details/`  
- Not-matches (meeting share): `Fixed_Reader_API_Unification_Not_Matches.xlsx`  
- Analysis workbooks: `REST_API_Comparison_FXR60_90_vs_FX9600.xlsx`, `REST_API_Field_Analysis_ALL_BOTH.xlsx`  
- Deck: `Fixed_Reader_API_Unification_Meeting.pptx`
