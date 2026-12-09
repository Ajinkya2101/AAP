# Every File, with an Example

One row per file: what it does, and a short example. Where an example follows an invoice, it uses this
made-up invoice that went through the real pipeline:

> **Solis PLC Inc**, invoice INV-2026-82096, 13 Sep 2026: one line "SQL Database Managed Database
> Quarterly" 2,667.67 + 8% tax 213.41 = **2,881.08 USD**. Scanned PDF, one page.

Paths are under `src/aap/` unless shown otherwise. `__init__.py` files only mark packages and are left out.

## Shared (`schemas/`, `common/`, top level)

| File | What it does | Example |
|---|---|---|
| `config.py` | Reads settings from `.env` | `DECIDE_MODE=apply` → adapter B is used |
| `logging.py` | JSON log lines | `{"event": "stage.done", "stage": "map"}` |
| `schemas/fields.py` | A value plus where it came from | `2026-09-13`, printed as "September 13, 2026", page 1 |
| `schemas/source.py` | The invoice as printed (what the model fills in) | `"total": "2,881.08"` |
| `schemas/canonical.py` | The invoice cleaned and mapped | `vendor_id 30116`, `invoice_amount 2881.08` |
| `common/coa.py` | Splits account strings into segments | `01-510-6420-0000` → natural account `6420` |
| `common/lookups.py` | Oracle codes for invoice types | "Credit Memo" → `CREDIT` |
| `common/taxid.py` | Checks tax ID formats | `26-7281485` → valid US EIN |
| `common/text.py` | Text keys for matching | "SOLIS PLC INC." → `solis` |

## Screens and API (`api/`)

| File | What it does | Example |
|---|---|---|
| `api/main.py` | REST API | `POST /api/documents` uploads a file; `GET …/oracle.json` returns the JSON |
| `api/ui.py` | Web pages and their buttons | Approve button → `approve()` → posts to Oracle |
| `api/templates/base.html` | Page frame and menu | Dashboard · Admin |
| `api/templates/dashboard.html` (+ `_figures`, `_stats`, `_documents`) | Upload and the list of invoices | Row: Solis PLC Inc · 2881.08 USD · IN_REVIEW |
| `api/templates/document.html` | The invoice screen | See [SCREEN-OUTPUTS.md](SCREEN-OUTPUTS.md) |
| `api/templates/admin.html` | Queue, sync, failed documents | "llm queue: 1 running" |

## Jobs (`worker/`, `pipeline/`)

| File | What it does | Example |
|---|---|---|
| `worker/app.py` | Job queue in PostgreSQL | One job = one step for one invoice |
| `worker/tasks.py` | Runs steps, retries, timed jobs | A failed step is retried after 10, 30, 90 s |
| `worker/__main__.py` | Starts the worker | Restarts jobs left half-done by a crash |
| `pipeline/stages.py` | Runs each step and starts the next | PARSED → ROUTED → EXTRACTED → … → IN_REVIEW |
| `pipeline/status.py` | Document statuses and their history | IN_REVIEW, reason "clean" |

## Pipeline (`ingest/`, `extraction/`, `normalize/`, `mapping/`, `validation/`)

| File | What it does | Example |
|---|---|---|
| `ingest/intake.py` | Stores the upload once | Same file uploaded twice → one document |
| `ingest/filetypes.py` | File type from the content | A PNG named `scan.pdf` → `png` |
| `ingest/unpack.py` | Splits emails into invoices | Email with 2 PDFs → 2 documents |
| `ingest/emailparse.py` | Reads `.eml` / `.msg` | Finds attachment `INV-1001.pdf` |
| `ingest/parse/pdf.py` | Page text and images from PDFs | Page 1 image, no text (scanned) |
| `ingest/parse/image.py` | Photos and scans, straightened | Rotated 3° → straight |
| `ingest/parse/sheet.py` | Excel/CSV as a table | CSV → one table page |
| `ingest/parse/text.py` | Email body as text | HTML → plain text |
| `ingest/parse/common.py` | Shared page structure | — |
| `ingest/route.py` | Text good enough, or image only? | Scanned page → `image_only` |
| `extraction/extract.py` | Asks the model to read the invoice | Image → all printed values, 26 s |
| `extraction/source_check.py` | Finds each value on the page | No text to check → warning |
| `extraction/heuristic.py` | Simple reader used in tests | "Total: 99.00" → `99.00` |
| `extraction/prompts/v1…v5/*.txt` | Instructions for the model (v5 in use) | "Copy every value exactly as printed" |
| `normalize/normalize.py` | Cleans all values | "September 13, 2026" → `2026-09-13` |
| `normalize/amounts.py` | Amounts | "2,667.67" → `2667.67` |
| `normalize/dates.py` | Dates, flags unclear ones | "03/04/2026" with no country → ambiguous |
| `normalize/currency.py` | Currency code | "$" → USD or CAD (from the supplier) |
| `normalize/hints.py` | Supplier's country | NC address → `US` |
| `mapping/map.py` | Printed values → Oracle values | Tax ID → supplier 30116, site COLLIERSTA-HQ, terms 2/10 NET 30 |
| `mapping/choose.py` | Model picks one option when unclear | "Solis P.L.C." → Solis PLC Inc |
| `mapping/reference.py` | Oracle data in memory | Supplier list, terms list |
| `mapping/defaults.py` | Starter value maps | "Net 30 days" → `30 NET` |
| `mapping/locations.py` | Store → cost center table | Store 0316 → cost center 00316 |
| `mapping/instance.py` | Translates values for another Oracle | Supplier 1056 → 10345 |
| `mapping/proposals.py` | Learns new aliases from approvals | "Solis P.L.C." saved as an alias |
| `validation/engine.py` | Runs all checks | 14 pass, 2 warnings, 0 fail |
| `validation/rules/r01`–`r14` | One check each: required fields, maths, tax ID, supplier, dates, duplicates, bank, source, mapping, PO, currency, data age, invoice type, codes | Maths: 2667.67 + 213.41 = 2881.08 ✓ |

## Agents (`agents/`)

| File | What it does | Example |
|---|---|---|
| `agents/graph.py` | Order of the agent steps | triage → keying → GL → adapter B → finalize |
| `agents/state.py` | Data passed between steps; reason codes | `GL_REVIEW` |
| `agents/context.py` | Records each decision | One row per step |
| `agents/runner.py` | Starts the agents for an invoice | Result: IN_REVIEW |
| `agents/recheck.py` | Re-checks held invoices | Goods received → hold released |
| `agents/nodes/triage.py` | Chooses the route | No problems, no PO → `non_po` |
| `agents/nodes/keying.py`, `tools/keying.py` | Lines as the AP team keys them | One line of 2881.08, tax included |
| `agents/nodes/matching.py`, `tools/pairing.py` | Matches PO invoices to the PO and receipts | Billed 10, received 6 → hold |
| `agents/nodes/gl.py`, `tools/gl.py` | Chooses the GL account | 136 of 139 past lines used 6420 → `01-510-6420-0000` |
| `agents/nodes/decide.py` | Adapter B writes the Oracle fields | Agrees with the code → no review needed |
| `agents/nodes/finalize.py` | Opens the review task | Reasons: none; action: approve |

## Models (`llm/`, `decide/`, `embed/`)

| File | What it does | Example |
|---|---|---|
| `llm/client.py` | Sends requests to the model | Answer must match a JSON schema |
| `llm/stub.py` | Fake model for tests | Returns the known answer instantly |
| `llm/model_fetch.py` | Downloads the model once | Saves to the `models` volume |
| `decide/history.py` | Supplier's past data | Past accounts and terms of supplier 30116 |
| `decide/context.py` | Adapter B's background info, only from before the invoice date | Top account 6420 (98% of past spend) |
| `decide/request.py` | Builds adapter B's request | Printed values + background info |
| `decide/schema.py` | Limits adapter B to valid options | Account must be one of 3 past accounts |
| `embed/__init__.py`, `embed/backfill.py` | Similarity of line texts | "SQL Database" ≈ "Managed DB" |

## Outputs (`submit/`, `pipeline/`)

| File | What it does | Example |
|---|---|---|
| `submit/decision.py` | Approve or reject | Approve → version 3 frozen, sent to Oracle |
| `submit/correct.py` | Clerk fixes a value the model misread | Date fixed → invoice checked again |
| `submit/submit.py` | Sends to Oracle and checks the result | Key `34093db5-…:3` prevents double posting |
| `submit/apload.py` | Client's pipe-delimited file format | `H\|INV-2026-82096\|1056\|COLLIERSTA-HQ\|…` |
| `pipeline/oracle_json.py` | The Oracle-ready JSON | Supplier 1056, amount 2881.08, account `01-510-6420-0000` |
| `pipeline/export.py` | CSV, JSON and ZIP downloads | `invoice.csv`: one row per line |
| `pipeline/delete.py` | Deletes an invoice and its data | Audit log is kept |

## Oracle adapter (`adapters/`, `refsync/`)

| File | What it does | Example |
|---|---|---|
| `adapters/base.py` | What any Oracle adapter must provide | `ccid_valid(account, date)` |
| `adapters/ebs_mock.py` | Adapter for the mock Oracle | Reads the supplier's last 20 invoices |
| `adapters/payload.py` | Invoice → Oracle interface rows | Line 1 ITEM 2667.67, line 2 TAX 213.41 |
| `refsync/sync.py`, `__main__.py` | Copies Oracle master data nightly | 16 suppliers, 20 sites |

## Storage (`db/`, top level)

| File | What it does | Example |
|---|---|---|
| `db/models.py` | App database tables | `document`, `invoice_version`, `review_task` |
| `db/session.py` | Database connections | — |
| `db/migrate.py` | Setup at start | Creates tables, loads defaults |
| `db/migrations/versions/0001`–`0006` | Database changes over time | 0006 adds history for adapter B |
| `filestore.py` | Stores files and page images | `originals/c8/c858…` |
| `audit.py` | Write-only audit log | "invoice.approved by clerk" |
| `audit_check.py` | Checks the audit log is complete | 0 problems |

## Mock Oracle (`ebs_mock/`)

| File | What it does | Example |
|---|---|---|
| `ebs_mock/ddl/*.sql` | Creates the Oracle-style tables | `ap.ap_invoices_all` |
| `ebs_mock/ddl_loader.py` | Runs those SQL files | — |
| `ebs_mock/seed/*.py` | Generates made-up Oracle data | 162 suppliers, 6,015 invoices |
| `ebs_mock/scenarios.py` | 15 test scenarios | S1: PO invoice with a quantity hold |
| `ebs_mock/client_load.py` | Fills the mock with client data | 16 suppliers, 494 invoices |
| `ebs_mock/import_program.py` | Oracle's invoice import | Duplicate number → rejected |
| `ebs_mock/concurrent_manager.py` | Runs the import in the background | Request pending → completed |
| `ebs_mock/cli.py` | Simulates Oracle events | `aap-mock receive --po 4500123 --qty 2` |

## Offline tools

| File | What it does | Example |
|---|---|---|
| `clientdata/check.py` | Checks a client data delivery | "1 distribution on an unknown account" |
| `clientdata/readers.py`, `tables.py`, `views.py` | Read client files as Oracle tables | `pay_terms.xlsx` → AP_TERMS |
| `clientdata/terms.py` | Term details from the name | "30 NET 2%10" → 30 days, 2% within 10 |
| `clientdata/lov.py` | Lookup lists from Excel | "Invoice Type" sheet → codes |
| `clientdata/replica.py` | Loads client data into `ebs_kk` / `aap_kk` | — |
| `clientdata/goldset.py` | Test set: invoice + what AP keyed | Split into test / dev / train |
| `clientdata/history.py` | What past data alone predicts | Terms always = site default |
| `clientdata/labels.py` | Training labels for reading | Lists invoices to check by hand |
| `clientdata/fixtures.py` | Made-up client delivery for tests | 3 suppliers, 14 invoices |
| `eval/harness.py`, `__main__.py` | Runs a test set and scores it | `python -m aap.eval --system s2` |
| `eval/metrics.py`, `gl.py`, `shadow.py` | Scoring | JSON vs what AP keyed |
| `eval/report.py`, `model_use.py`, `determinism.py` | Reports | How often the model was asked |
| `finetune/export.py`, `chat.py` | Training data | 200 examples per supplier |
| `decide/synth.py` | Made-up copies of real invoices for training | New number, same accounts |
| `decide/evaluate.py`, `curve.py` | Adapter B accuracy | 81.7% of invoices fully right |
| `training/src/aap_train/*.py` | Trains the model adapters (own project, `train.bat`) | `train.bat run configs/b-qlora.yaml` |
| `training/configs/*.yaml` | Training settings | Rank 32, 2 epochs |
| `tools/invoicegen/*` | Generates test invoice PDFs | 500 invoices in 11 layouts |
| `tools/vllm_smoke.py` | Quick model test | One invoice → JSON |
| `tools/db_sample_rows.py` | Writes the sample-rows doc | [DATABASE-SAMPLE-ROWS.md](DATABASE-SAMPLE-ROWS.md) |

## Tests

| Folder | Covers |
|---|---|
| `tests/unit/` | Single functions, no database |
| `tests/integration/` | Mock Oracle, adapter, client data load |
| `tests/e2e/` | Whole flow: upload → review → Oracle, screens |
| `training/tests/` | Training code, no GPU |

## Setup files

| File | What it does |
|---|---|
| `start_container.bat` | Starts everything |
| `train.bat` | Runs training |
| `docker-compose*.yml`, `docker/*` | Container setup |
| `.env.example`, `.env.kk.example` | Settings templates |
| `pyproject.toml`, `alembic.ini` | Dependencies, migration config |
