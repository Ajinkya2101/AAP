# Where Each Output on the Invoice Screen Comes From

The invoice screen (`/ui/documents/{id}`) and the Oracle-ready JSON. For each output: the layer and the
code that produces it. Layers are explained in [ARCHITECTURE.md](ARCHITECTURE.md#layers).

## The screen

```text
┌─ A  Title: supplier · invoice number — status ───────────────────────────────┐
│  B  Links: ZIP · CSV · JSON · Delete                                          │
├────────────────────────┬─────────────────────────────────────────────────────┤
│  C  Original file      │  D  Review task (reasons, suggested action)          │
│                        │  E  Decision form (lines, PO, GL account, Approve)   │
│                        │  F  Correct what was read                            │
│                        │  G  Invoice fields                                   │
│                        │  H  Validation                                       │
│                        │  I  Agent decisions                                  │
│                        │  J  Holds · K  Oracle result · L  History            │
└────────────────────────┴─────────────────────────────────────────────────────┘
```

| Area | Shows | Layer | Produced by |
|---|---|---|---|
| A | Supplier name | L3 Pipeline | `mapping/map.py` (name from Oracle's supplier list) |
| A | Invoice number | L3 Pipeline | `extraction/extract.py` → `normalize/normalize.py` |
| A | Status | L2 Jobs | `pipeline/status.py`, set by each step; last by `agents/nodes/finalize.py` |
| B | Download links, Delete | L6 Outputs | `pipeline/export.py`, `pipeline/delete.py` |
| C | Original PDF | L8 Storage | `filestore.py` (stored at upload by `ingest/intake.py`) |
| D | Reasons and summary | L4 Agents | `agents/nodes/finalize.py`, gathering reasons from triage, GL and adapter B |
| E | Lines and amounts | L4 Agents | `agents/nodes/keying.py` (lines as AP keys them) |
| E | PO and PO line | L4 Agents | `agents/nodes/matching.py` |
| E | GL account | L4 Agents | `agents/nodes/gl.py`, replaced by adapter B (`agents/nodes/decide.py`) when it differs |
| E | Approve / Reject | L6 Outputs | `submit/decision.py` |
| F | Values as printed | L3 Pipeline | `extraction/extract.py` (the model's reading) |
| F | Save corrections | L6 Outputs | `submit/correct.py` (re-runs the checks) |
| G | Invoice fields (see below) | L3 Pipeline | `normalize/` and `mapping/map.py` |
| H | Warnings and failures | L3 Pipeline | `validation/rules/` |
| I | One row per decision | L4 Agents / L5 Models | Each agent step; the model name appears where AI was used |
| J | Holds | L4 Agents | `agents/nodes/matching.py` |
| K | Oracle request and invoice ID | L6 / L7 / L9 | `submit/submit.py` → `adapters/ebs_mock.py` → `ebs_mock/import_program.py` |
| L | Status history | L2 Jobs | `pipeline/status.py` |

## Invoice fields (area G)

Each field shows its **value**, how it was **printed**, the **method** (how it was obtained) and **flags**
(why to look at it).

| Field | Comes from |
|---|---|
| Invoice type | Printed title, `normalize/normalize.py` |
| Supplier name, ID | `mapping/map.py`, matched by tax ID, name or a model choice |
| Supplier site | `mapping/map.py` |
| Tax ID, invoice number, dates, amounts, bank details | Printed values, `normalize/` |
| Due date | Printed, or calculated from the terms in `mapping/map.py` |
| GL date | Invoice date if its period is open, `mapping/map.py` |
| Currency | Printed, or the supplier's default, `normalize/currency.py` + `mapping/map.py` |
| Terms | Matched to Oracle's terms, `mapping/map.py` |
| Cost center | From the printed store, `mapping/map.py` |
| Operating unit | From the supplier site, `mapping/map.py` |

This table shows the invoice **before** the agents. Their lines and GL accounts appear in area E and in the
Oracle JSON.

## The Oracle-ready JSON

`/api/documents/{id}/oracle.json`, built by `pipeline/oracle_json.py` (L6).

| Part | Contains | Comes from |
|---|---|---|
| `meta` | Document, version, model used | L3 Pipeline (upload, extraction) |
| `status` | Ready or needs review, missing fields, warnings | L3 validation + L4 review reasons |
| `header` | Supplier number, site, terms, payment method, amounts, dates | L3 `mapping/map.py` |
| `lines` | Line type, amount, GL account | L4 keying, GL and adapter B |
| `source_ids` | Oracle IDs (supplier, site, terms) | L7 Oracle data copied by `refsync/` |

The JSON and what is posted to Oracle are built from the same data (`adapters/payload.py`), so they always
match.
