# AAP Module: Every File with a Worked Example

| Item | Value |
|---|---|
| State described | `main`, 2026-12-08 |
| Readers | Engineers who change or review the code |
| Layers | As defined in [SYSTEM-ARCHITECTURE.md §2](SYSTEM-ARCHITECTURE.md#2-layers) (L0 Shared … L10 Offline tooling) |

Each file has one line on what it does and one example. Two kinds of example:

- **Actual**: produced by running the code on 2026-12-08, either on the stored pipeline result below or
  by calling the function with the values shown. Copied without editing (long output is shortened with `…`).
- **Illustrative**: written from the code, with made-up values. The shape is right; the numbers are
  examples.

No client data is in this document. The running example is a **generated** invoice from the synthetic
data set, processed by the real pipeline with the real model and adapter B (eval run, 2026-12-07).

## The running example

| | |
|---|---|
| File | `R0040_30116_INV-2026-82096.pdf`, 231,680 bytes, one scanned (image-only) page |
| Document ID | `34093db5-cd2f-44aa-a72b-53015c51fbf5` |
| Supplier as printed | Solis PLC Inc · 1369 Warren Locks, Colliertstad, NC 41169 · EIN 26-7281485 · billing@solis.example |
| Invoice | INV-2026-82096, dated "September 13, 2026", terms "2% / 10 days, net 30", currency USD |
| Line | "SQL Database Managed Database Quarterly" 2,667.67 |
| Tax and total | "Sales Tax 8%" 213.41 · total 2,881.08 |
| Result | `IN_REVIEW`, no review reasons, suggested action `approve`; GL 01-510-6420-0000 from exact history; adapter B agrees |

Accounts in the synthetic data have 4 segments joined by `-` (company-cost center-natural account-future).
The client replica uses 8 segments joined by `.`.

---

## Contents

1. [L0 Shared: schemas, common, config](#1-l0-shared)
2. [L1 Presentation: API and UI](#2-l1-presentation)
3. [L2 Orchestration: worker, stages, status](#3-l2-orchestration)
4. [L3 Pipeline: ingest](#4-l3-pipeline-ingest-stages-1-4)
5. [L3 Pipeline: extraction](#5-l3-pipeline-extraction-stage-5)
6. [L3 Pipeline: normalize](#6-l3-pipeline-normalize-stage-6)
7. [L3 Pipeline: mapping](#7-l3-pipeline-mapping-stage-7)
8. [L3 Pipeline: validation](#8-l3-pipeline-validation-stage-8)
9. [L4 Agents](#9-l4-agents)
10. [L5 Models: llm, decide, embed](#10-l5-models)
11. [L6 Decisions and outputs](#11-l6-decisions-and-outputs)
12. [L7 ERP adapter and reference sync](#12-l7-erp-adapter-and-reference-sync)
13. [L8 Data: database, file store, audit](#13-l8-data)
14. [L9 Mock Oracle EBS](#14-l9-mock-oracle-ebs)
15. [L10 Offline: client data](#15-l10-offline-client-data)
16. [L10 Offline: eval](#16-l10-offline-eval)
17. [L10 Offline: fine-tuning datasets and adapter B tooling](#17-l10-offline-fine-tuning-datasets-and-adapter-b-tooling)
18. [L10 Offline: training project (`training/`)](#18-l10-offline-training-project)
19. [L10 Offline: invoice generator and tools (`tools/`)](#19-l10-offline-tools)
20. [Prompts, templates, DDL, migrations](#20-prompts-templates-ddl-migrations)
21. [Tests](#21-tests)
22. [Runtime and repository files](#22-runtime-and-repository-files)

---

## 1. L0 Shared

### `src/aap/__init__.py`
Package docstring and `__version__ = "0.2.0"`. **Example (illustrative):** `GET /health` returns `{"status": "ok", "version": "0.2.0", "llm_backend": "vllm", "adapter": "ebs_mock"}`.

### `src/aap/config.py`
Typed settings from the environment and `.env` (pydantic-settings); `get_settings()` is cached.
**Example (illustrative):** with `.env` holding `DECIDE_MODE=apply` and `LINE_KEYING=summary`,
`get_settings().decide_mode == "apply"` and `get_settings().line_keying == "summary"`. An environment
variable wins over `.env`: the examples in this document were run with `GL_SEGMENT_COUNT=4
GL_SEGMENT_SEPARATOR=-` to match the synthetic accounts.

### `src/aap/logging.py`
structlog JSON logging. **Example (illustrative):** `log.info("stage.done", stage="map", document_id="34093db5-…", status="MAPPED")`
prints `{"event": "stage.done", "stage": "map", "document_id": "34093db5-…", "status": "MAPPED", "level": "info", …}`.

### `src/aap/schemas/fields.py`
`Field[T]` (a value with `source_value`, `page`, `bbox`, `method`, `flags`, `confidence`, `note`), and the
`Method` and `Flag` names. **Example (actual, mapped version of the running example):**

```json
{"value": "2026-09-13", "source_value": "September 13, 2026", "page": 1,
 "bbox": [225.32, 34.55, 269.95, 41.03], "method": "normalized", "flags": ["unverified_image_only"]}
```

### `src/aap/schemas/source.py`
`ExtractedInvoice` (the JSON schema the model fills: every key required and nullable, strings as
printed), `ExtractedInvoiceGrounded` (adds `evidence` boxes for image-only pages), `ExtractedTaxes`, and
`SourceInvoice` (each value wrapped in `Field[str]`). **Example (actual model answer, shortened):**

```json
{"vendor_name": "Solis PLC Inc", "vendor_tax_id": "26-7281485", "invoice_number": "INV-2026-82096",
 "invoice_date": "September 13, 2026", "payment_terms": "2% / 10 days, net 30", "currency": "USD",
 "subtotal": "2,667.67", "taxes": [{"label": "Sales Tax 8%", "rate": "8%", "amount": "213.41"}],
 "total": "2,881.08", "lines": [{"description": "SQL Database Managed Database Quarterly", "amount": "2,667.67",
 "quantity": null, "unit_price": null, …}],
 "evidence": [{"field": "invoice_number", "page": 1, "bbox": [626, 78, 750, 96]}, …]}
```

### `src/aap/schemas/canonical.py`
`CanonicalInvoice`, `CanonicalLine`, `CanonicalTax`: typed values (dates, `Decimal`) plus the Oracle values
mapping adds (`vendor_id`, `vendor_site_id`, `org_id`, `terms_id`, `dist_account`, …). `iter_fields()`
walks every field by path. **Example (actual paths from the mapped version):** `vendor_id = 30116`,
`vendor_site_code = "COLLIERSTA-HQ"`, `lines[1].category_code = "IT-CLD-DB-004"`,
`lines[2].tax_rate_code = "US SALES 8%"`.

### `src/aap/schemas/__init__.py`
Re-exports the schema classes. **Example:** `from aap.schemas import CanonicalInvoice, Field`.

### `src/aap/common/coa.py`
Chart-of-accounts layout: split an account string into segments and replace one. **Example (actual):**

```text
4-segment: split("01-510-6420-0000")            -> ["01", "510", "6420", "0000"]
           natural_account(...) -> "6420"; cost_center(...) -> "510"
           with_cost_center(..., "520")         -> "01-520-6420-0000"
8-segment: natural_account("10.20.00110.61210.00000.000.00.000")       -> "61210"
           with_cost_center(..., "00316")       -> "10.20.00316.61210.00000.000.00.000"
```

### `src/aap/common/lookups.py`
Payables lookup codes (invoice type, line type, source) and their aliases. **Example (actual):**
`resolve_code("INVOICE TYPE", "Standard") -> ("STANDARD", True)`, `resolve_code("INVOICE TYPE", "Credit Memo") -> ("CREDIT", True)`.

### `src/aap/common/taxid.py`
Tax ID and bank formats (US EIN, Indian GSTIN/PAN, EU VAT, IBAN, Canadian BN), checksums, and the
compare key for rule C7. **Example (actual):** `classify_tax_id("26-7281485") -> "EIN"`,
`is_valid_tax_id("26-7281485") -> True`, `strip_tax_label("HST/GST#891692394RT0001") -> "891692394RT0001"`,
`tax_id_key("HST/GST#891692394RT0001") -> "891692394"`.

### `src/aap/common/text.py`
Keys for exact and fuzzy matching. **Example (actual):** `name_key("SOLIS PLC INC.") -> "solis"`,
`text_key("SQL Database – Managed, Quarterly") -> "sql database managed quarterly"`,
`email_domain("billing@solis.example") -> "solis.example"`, `fold("  Énergir  Québec ") -> "energir quebec"`.

---

## 2. L1 Presentation

### `src/aap/api/main.py`
FastAPI app: upload, list, detail, file, exports (`invoice.json`, `oracle.json`, `invoice.csv`,
`export.zip`, `apload`), decision, corrections, retry, delete, agents re-run, review tasks, reference
sync, value-map proposals, health. It queues jobs and never calls the model or Oracle (except `?inline=true`).
**Example (illustrative):**

```text
POST /api/documents  (file=R0040_30116_INV-2026-82096.pdf)
-> 201 {"document_id": "34093db5-…", "created": true, "status": "RECEIVED"}     # job aap.stage.ingest(parse) queued
GET  /api/documents/34093db5-…/oracle.json   -> the JSON in §11 (pipeline/oracle_json.py)
```

### `src/aap/api/ui.py`
Server-rendered UI (Jinja2 + HTMX): dashboard (figures, upload queue, records with search, paging and
delete, breakdowns), the invoice page, approve/reject/correct, admin. Every form calls the same code as
the API. **Example (illustrative):** the approval form posts `action=approve&account_1=01-510-6420-0000`.
`_keep_changes_only` drops the account because it equals the agents' proposal, so `approve()` receives no
correction and the version is frozen as proposed.

### `src/aap/api/static/htmx.min.js`
HTMX library (vendored, no build step). **Example:** the dashboard polls `/ui/partials/figures` with `hx-get` to refresh the figure strip.

### `src/aap/api/templates/*.html`
See [§20](#20-prompts-templates-ddl-migrations).

---

## 3. L2 Orchestration

### `src/aap/worker/app.py`
The Procrastinate app on PostgreSQL (no Redis) and `defer()`. **Example (illustrative):** `defer("aap.stage.ingest", "ingest", stage="parse", document_id="34093db5-…")` inserts one `procrastinate_jobs` row and sends NOTIFY.

### `src/aap/worker/tasks.py`
The stage tasks per queue, retries (4 attempts: 10, 30, 90 s) and the periodic jobs (requeue stalled,
recheck holds, embedding backfill, nightly reference sync). **Example (illustrative):**
`enqueue_stage("extract", doc)` → queue `llm`; `enqueue_stage("result", doc)` → queue `erp` with
`schedule_in=5 s`; a document stuck in `MAPPED` for 5 minutes with no job gets `validate` again.

### `src/aap/worker/__main__.py`
Worker entry point: one worker per queue with its own concurrency, and `recover_orphaned_jobs()`.
**Example (illustrative):** after the worker was OOM-killed during `extract`, its job is `doing` forever;
at the next start it is put back to `todo` and runs again (the stage is idempotent).

### `src/aap/pipeline/stages.py`
Stages 2-8 as idempotent units of work, `run_stage`, `run_pipeline_inline`, `document_summary`.
**Example (actual status history of the running example):**

```text
RECEIVED   -> PARSED          06:23:14.117
PARSED     -> ROUTED          06:23:14.529
ROUTED     -> EXTRACTED       06:23:14.533   (the extract transaction started here; model 25,842 ms)
EXTRACTED  -> NORMALIZED      06:23:40.392
NORMALIZED -> MAPPED          06:23:40.400
MAPPED     -> VALIDATED       06:23:40.416
VALIDATED  -> AGENTS_RUNNING  06:23:40.440
AGENTS_RUNNING -> IN_REVIEW   06:23:44.058   reason "clean"
```

### `src/aap/pipeline/status.py`
The `Status` enum, `reached()` and `set_status()` (writes `document_status_history` and an audit event).
**Example (illustrative):** `reached(doc, Status.MAPPED)` is `True` for a document in `VALIDATED`.

---

## 4. L3 Pipeline: ingest (stages 1-4)

### `src/aap/ingest/filetypes.py`
File type from the content, not the extension. **Example (actual):** `detect(b"%PDF-1.7…", "x.bin") -> "pdf"`,
`detect(b"\x89PNG…", "scan.pdf") -> "png"`, `detect(b"PK\x03\x04….", "a.zip") -> "unknown"` (not a valid archive).

### `src/aap/ingest/intake.py`
Stage 1: hash, real type, store once, create the `document`. **Example (actual stored row):**

```json
{"sha256": "c8585666aa4d…3fbeb", "filename": "R0040_30116_INV-2026-82096.pdf", "file_type": "pdf",
 "mime_type": "application/pdf", "size_bytes": 231680, "status": "RECEIVED",
 "storage_path": "originals/c8/c8585666aa4d…3fbeb"}
```

Uploading the same bytes again returns the first document (`created: false`) unless `ALLOW_DUPLICATE_UPLOADS=true`.

### `src/aap/ingest/unpack.py`
Stage 2: an email becomes one child document per invoice attachment. **Example (illustrative):** an
`.eml` from `ap@unknown-vendor.example` with two PDFs → parent `UNPACKED`, two children `RECEIVED`,
both flagged `multiple_invoices` and `unknown_sender` (no supplier site has that domain); an
out-of-office reply → `NOT_INVOICE`.

### `src/aap/ingest/emailparse.py`
Parses `.eml` (stdlib) and `.msg` (extract-msg); HTML bodies are sanitised to text. **Example
(illustrative):** `parse_eml(raw).attachments[0].filename == "INV-1001.pdf"`, and `html_to_text("<p>Hi<script>x()</script></p>") == "Hi"`.

### `src/aap/ingest/parse/__init__.py`
`parse_document(file_type, data)` dispatches to the format parser; every format gives the same `ParsedPage` list.

### `src/aap/ingest/parse/common.py`
`ParsedPage`, `ParseError`, `png_bytes()`.

### `src/aap/ingest/parse/pdf.py`
pdfplumber for text, words and tables; pypdfium2 for 200 DPI page images. **Example (actual page row):**
page 1, kind `pdf`, 621.60 × 800.16 pt, image `pages/34093db5-…/1.png`, text empty (a scanned page).

### `src/aap/ingest/parse/image.py`
PNG / JPG / TIFF: EXIF orientation, multi-page TIFF, OpenCV deskew (0.3-15°). **Example (illustrative):** a phone photo rotated 3.2° is straightened before it is sent to the model.

### `src/aap/ingest/parse/sheet.py`
XLSX / XLS / CSV: each sheet is one page holding a Markdown table; macros never run. **Example
(illustrative):** a CSV `Item,Qty,Price` becomes page 1, kind `sheet`, text `| Item | Qty | Price |\n|---|---|---|\n…`.

### `src/aap/ingest/parse/text.py`
Email body or plain text / HTML to text (scripts removed).

### `src/aap/ingest/route.py`
Stage 4: text-layer quality score per page. **Example (actual):**

```text
route_page("pdf", "", [], 800.16, 0.60)
  -> ("image_only", 0.2, {"chars": 0, "tokens": 0, "valid_ratio": 0.0, "coverage": 0.0, …})   # the running example
route_page("pdf", <384 characters of real words>, <words>, 800.16, 0.60)
  -> ("text_and_image", 0.762, {"chars": 384, "tokens": 64, "valid_ratio": 0.875, …})
```

---

## 5. L3 Pipeline: extraction (stage 5)

### `src/aap/extraction/extract.py`
Builds the requests (up to 4 page images each; text layer added for good pages), asks the model, merges
chunks, and asks once more for the tax rows when they do not add up (`tax_gap`). **Example (actual):**
the running example had one image-only page, so one request with system prompt `extract_system` +
`extract_grounded` and the content `"Page 1 image:" <png> "Page 1 has no usable text layer; read the image."`.
The answer validated as `ExtractedInvoiceGrounded`. `tax_gap`: 2,667.67 + 213.41 = 2,881.08 = total → `None`,
so there was no tax re-read. Stored `extraction_run`: backend `vllm`, model `qwen2.5-vl-7b`, prompt `v5`, 1 request, 25,842 ms.

### `src/aap/extraction/source_check.py`
Rule C12's evidence: find every extracted value in the page text. **Example (actual):** the page has no
text layer, so every value is flagged `unverified_image_only` and C12 is a warning: "page has no text
layer: values read from the image only". On a text PDF, `invoice_number "INV-2026-82096"` is found as
`inv202682096` in the normalised page text and keeps no flag.

### `src/aap/extraction/heuristic.py`
Regex fallback used only by the stub model when no truth file exists. **Example (illustrative):** page text `Invoice No: A-17 … Total: 99.00` → `{"invoice_number": "A-17", "total": "99.00"}`.

### `src/aap/extraction/prompts/__init__.py`
`load_prompt(name)` from `prompts/<CURRENT_VERSION>/<name>.txt`; `CURRENT_VERSION = "v5"`. The files are in [§20](#20-prompts-templates-ddl-migrations).

---

## 6. L3 Pipeline: normalize (stage 6)

### `src/aap/normalize/normalize.py`
`SourceInvoice` → `CanonicalInvoice`: ISO dates, `Decimal` amounts, ISO currency, invoice type from the
title, credit-memo sign, tax rows summed, subtotal from lines when missing, bank fields cleaned, PO and
release split. **Example (actual, version 1 `normalized`):** `"September 13, 2026"` → `2026-09-13`;
`"2,881.08"` → `2881.08`; `"8%"` → `8`; `"Invoice"` → `invoice_type STANDARD`; `gl_date` = invoice date
(`derived`); `terms_name` keeps the free text `2% / 10 days, net 30` until stage 7; `country_hint US`.

### `src/aap/normalize/amounts.py`
**Example (actual):** `parse_amount("2,667.67") -> 2667.67`, `parse_amount("2.667,67", ",") -> 2667.67`,
`parse_amount("(12.00)") -> -12.00`, `parse_percent("8%") -> 8`, `parse_quantity("1.5") -> 1.5`. Always `Decimal`.

### `src/aap/normalize/dates.py`
**Example (actual):** `parse_date("September 13, 2026", "US") -> (2026-09-13, False)`;
`parse_date("03/04/2026", "US") -> (2026-03-04, False)`; `parse_date("03/04/2026", None) -> (2026-03-04, True)`.
The `True` (ambiguous) becomes flag `two_date_formats` and later rule C9's warning.

### `src/aap/normalize/currency.py`
**Example (actual):** `resolve_currency("USD") -> ("USD", [])`;
`resolve_currency("$", vendor_default="CAD") -> ("CAD", ["USD", "CAD", "AUD", …])`. Mapping later flags
`currency_from_vendor_default`.

### `src/aap/normalize/hints.py`
Supplier country from supplier-side fields only. **Example (actual):** address `…, NC 41169`, tax ID `26-7281485`, `USD` → `"US"`.

---

## 7. L3 Pipeline: mapping (stage 7)

### `src/aap/mapping/map.py`
Printed values → Oracle values, in order: supplier, site, OU and currency, terms, payment defaults,
lines (header tax and freight become lines; category), location → cost center, GL date, due date,
description. **Example (actual, version 2 `mapped`):**

| Field | Value | Method | Note |
|---|---|---|---|
| `vendor_id` / `vendor_number` | 30116 / 1056 | `exact` | matched on tax ID |
| `vendor_site_id` / `vendor_site_code` | 7101 / COLLIERSTA-HQ | `exact` / `derived` | only pay site |
| `org_id` / `operating_unit` | 204 / ACSE US OU | `derived` | from supplier site |
| `terms_id` / `terms_name` | 10008 / 2/10 NET 30 | `normalized` | parsed: 2% 10 days, net 30 |
| `payment_method` / `pay_group` | EFT / SUBSCRIPTION | `default` | site defaults |
| `terms_date`, `gl_date`, `due_date` | 2026-09-13, 2026-09-13, 2026-10-13 | `derived` | terms basis Invoice; period SEP-26 open |
| `description` | Solis PLC Inc invoice INV-2026-82096 | `derived` | |
| `lines[1].category_code` | IT-CLD-DB-004 | `exact` | this supplier's history for this text |
| `lines[2]` | TAX 213.41, `tax_rate_code` US SALES 8% | `derived` / `exact` | from the header tax |

`terms_family("2/10 NET 30") -> "NET"`, `terms_family("15 EOM") -> "EOM"` (actual).

### `src/aap/mapping/choose.py`
Step 3: the model picks one candidate ID or `none` from an `enum`; every call becomes an `agent_decision`.
**Example (illustrative):** printed supplier "Solis P.L.C." with fuzzy candidates `30116 Solis PLC Inc (88)`
and `30410 Solis Logistics (71)` → the model answers `{"choice": "30116", "reason": "same name and address"}`.
Method `fuzzy_llm`, flag `check_map`, review reason `CHECK_MAPPING`.

### `src/aap/mapping/reference.py`
The in-memory reference copy (`ref_*`) and value maps for one mapping run, plus `history_category`.
**Example (illustrative):** `ref.suppliers[30116].tax_id == "26-7281485"`; `history_category(s, 30116, "SQL Database Managed Database Quarterly") -> "IT-CLD-DB-004"`.

### `src/aap/mapping/defaults.py`
The first value maps, loaded once by `migrate`. **Example (illustrative):** terms `Net 30 days` → `30 NET`.

### `src/aap/mapping/locations.py`
Store → cost center table loader (`python -m aap.mapping.locations stores.csv`). **Example (actual):**
`location_key("0316") -> "316"`. A file row `store,cost_center` / `0316,00316` becomes an active
`value_map` (`location`, `316` → `00316`), so a printed "STORE 316" gets cost center `00316`.

### `src/aap/mapping/instance.py`
Translates the JSON from the source instance's values to the target instance's (`INSTANCE_MAP_FILE`).
**Example (illustrative):** a CSV row `supplier,,1056,10345` turns `header.vendor_num 1056` into `10345`.
A supplier with no row passes through unchanged and is listed as issue `not_in_instance_map`. Unset
(today) = identity: `meta.target_instance = "same values as the source instance"` (actual).

### `src/aap/mapping/proposals.py`
What the model chose and a clerk approved becomes a pending alias; the functional team approves it in
admin. **Example (illustrative):** approved invoice with printed supplier "Solis P.L.C." chosen by the
model → proposal `supplier "Solis P.L.C." → 30116`. Once approved, the next invoice maps at step 1 (`value_map`) without the model.

---

## 8. L3 Pipeline: validation (stage 8)

### `src/aap/validation/engine.py`
Rule registry (`@rule`), `RuleContext`, `run_rules`, `summarize`. **Example (actual):** 20 results for the
running example: 14 pass, 2 warning, 4 skip, 0 fail → status `VALIDATED`.

### `src/aap/validation/rules/__init__.py`
Imports every rule module, which registers the rules in this order.

### Rule modules (actual results for the running example)

| File | Rule(s) | Result | Message |
|---|---|---|---|
| `r01_required.py` | C1 Required fields present | pass | |
| `r02_maths.py` | C2 Line maths · C3 Lines add up to subtotal · C4 Tax maths · C5 Grand total | skip · pass · pass · pass | C2: "no lines with quantity and unit price" |
| `r03_taxid.py` | C6 Tax ID format · C7 Tax ID matches supplier master | pass · pass | C6: "EIN" |
| `r04_supplier.py` | C8 Supplier and site active | pass | |
| `r05_dates_period.py` | C9 Invoice date sensible · V-GL GL date in open period | pass · pass | V-GL: "SEP-26" |
| `r06_duplicate.py` | C10 Duplicate invoice (local and live in Oracle) | pass | |
| `r07_bank.py` | C11 Bank details unchanged | skip | "no bank details printed" |
| `r08_source.py` | C12 Source check | warning | "page has no text layer: values read from the image only" |
| `r09_mapping.py` | V-05 Mapping complete | pass | |
| `r10_po.py` | V-PO Purchase order | pass | "PO not required" |
| `r11_fx.py` | V-FX Exchange rate available | skip | "invoice in ledger currency" |
| `r12_reference.py` | V-REF Reference data current · V-SENDER Known sender | warning · pass | V-REF: "last reference sync was 40 day(s) ago" |
| `r13_invoice_type.py` | C13 Invoice type and amount sign | pass | "STANDARD" |
| `r14_lookups.py` | V-LOV Codes in the instance's lists | skip | "no Payables lookups in the reference data (reference sync)" |

Failing examples (illustrative): C5 "total 2,900.00 ≠ subtotal + tax 2,881.08" → triage `INVOICE_MATH`;
C11 printed account differs from `IBY_EXT_BANK_ACCOUNTS` → `BANK_CHANGE`.

---

## 9. L4 Agents

### `src/aap/agents/graph.py`
The LangGraph graph, version 5 (see [SYSTEM-ARCHITECTURE.md §8](SYSTEM-ARCHITECTURE.md#8-agent-graph-l4)).
**Example (actual path):** `triage → gl_code → decide → finalize` (the run was before `keying` existed;
today `keying` runs between `triage` and `gl_code`).

### `src/aap/agents/state.py`
`AgentState` (JSON-friendly values for the checkpointer) and the `Reason` codes. **Example:** `Reason.GL_REVIEW == "GL_REVIEW"`.

### `src/aap/agents/context.py`
`work()` opens the document and version; `decide()` writes an `agent_decision` and an `agent.<node>` audit event; `add()` appends to a state list.

### `src/aap/agents/runner.py`
Starts the graph for a document (thread ID = document ID) with the Postgres checkpointer. **Example
(illustrative):** `run_agents(UUID("34093db5-…"))` → `"IN_REVIEW"`; one `agent_run` row with `outcome`
`{"status": "IN_REVIEW", "reasons": [], "gl_lines": [...], "decide": {...}}`.

### `src/aap/agents/recheck.py`
Every 5 minutes: an `ON_HOLD` invoice whose PO receipts changed runs the agents again. **Example
(illustrative):** line 2 held `QTY REC` (invoiced 10, received 6); `aap-mock receive --po 4500123 --line 2 --qty 4`
→ received 10 → agents re-run → `finalize` releases the hold → `IN_REVIEW`.

### `src/aap/agents/nodes/triage.py`
**Example (actual):** no failures, two warnings (C12, V-REF), no flags, no PO printed, supplier does not require POs → `{"value": "non_po"}`.

### `src/aap/agents/nodes/keying.py` and `src/aap/agents/tools/keying.py`
`LINE_KEYING=summary`: the lines as this supplier's AP clerk keys them. **Example (actual, the running example's mapped version):**

```text
no keyed history:
  lines [{"line_number": 1, "line_type": "ITEM", "amount": "2881.08", "from_lines": [1]}], tax_separate false
  reason "one ITEM line for the whole amount; tax 213.41 included; from no keyed invoice of this supplier yet: the usual keying"
5 past invoices, each ITEM 2000.00 + TAX 160.00:
  lines [{"line_number": 1, "line_type": "ITEM", "amount": "2667.67"}], tax "213.41", tax_separate true
  reason "one ITEM line for the whole amount; tax 213.41 on its own line (keyed so on 5 of 5); from 5 past invoice(s) of this supplier"
```

`apply_keyed()` puts these lines on the invoice at approval and in the Oracle JSON. Tax folded into the
line leaves `tax_amount` empty, with the note "printed tax 213.41 included in the keyed line".

### `src/aap/agents/nodes/matching.py` and `src/aap/agents/tools/pairing.py`
PO path: find the PO, pair lines (score matrix: price, quantity fit, text similarity; Hungarian
assignment; the model breaks ties), three-way compare with live receipts, propose holds. **Example
(actual scores):** `price_score(12.50, 12.50) -> 1.0`, `price_score(13.00, 12.50) -> 0.6`,
`text_sim("Toner cartridge HP 26A", "HP 26A black toner") -> 0.8`. Illustrative outcome: invoice line 1
→ PO 4500123 line 1 (`score`), invoiced 10, received 6 → variance → `hold` `QTY REC` → `ON_HOLD`.

### `src/aap/agents/nodes/gl.py` and `src/aap/agents/tools/gl.py`
GL account per line. **Example (actual):**

```text
gl_code: [[1, "01-510-6420-0000", "exact_history"]]
reason: "line 1: 136 of 139 past lines with the same text coded 6420; 6450, 7910 (3) treated as past miscoding"
```

136/139 = 0.978 ≥ `GL_EXACT_AUTO` 0.90 with ≥ 3 lines → `auto: true`, no `GL_REVIEW`. `with_cost_center("01-510-6420-0000", "520", 2, "-") -> "01-520-6420-0000"`
(actual) is what a printed store with cost center 520 would do. A keyed line (no text) uses `supplier_history` and the same thresholds.

### `src/aap/agents/nodes/decide.py`
Adapter B (`DECIDE_MODE`). **Example (actual answer and comparison):**

```json
{"invoice_type_lookup_code": "STANDARD", "terms_name": "2/10 NET 30", "payment_method_code": "EFT",
 "pay_group_lookup_code": "SUBSCRIPTION", "liability_account": "01-000-2210-0000",
 "lines": [{"line_number": 1, "line_type_lookup_code": "ITEM", "account": "01-510-6420-0000",
            "distribution_set": null, "basis": "history"}],
 "basis": {"invoice_type_lookup_code": "printed", "terms_name": "site_default", "payment_method_code": "site_default",
           "pay_group_lookup_code": "site_default", "liability_account": "history"}}
```

`compare()`: no header differences; line 1 model `01-510-6420-0000` = code → `agrees: true`, decision reason "agrees with the code".
With a different account in `apply` mode the line would take the model's account, `auto: false`, reason `GL_REVIEW`.

### `src/aap/agents/nodes/finalize.py`
One review task and the final status. **Example (actual):** reason codes `[]`, suggested action `approve`,
summary `GL: line 1: 01-510-6420-0000 (exact_history)`, status `IN_REVIEW` with reason `clean`.

### `src/aap/agents/__init__.py`, `agents/nodes/__init__.py`, `agents/tools/__init__.py`
Package markers. The tools are Python functions that nodes call; the model never sees them (R-01).

---

## 10. L5 Models

### `src/aap/llm/client.py`
`LlmClient.ask(LlmRequest) -> LlmResponse`: OpenAI-compatible call to vLLM with `response_format`
`json_schema` (strict), validation of the answer, `LlmError` (with `raw`, `retryable`). `get_llm()`
picks vLLM or the stub. **Example (illustrative request):**

```json
{"model": "qwen2.5-vl-7b-kk-decide", "temperature": 0, "max_tokens": 1500,
 "messages": [{"role": "system", "content": "…"}, {"role": "user", "content": [{"type": "text", "text": "Printed values: …"}]}],
 "response_format": {"type": "json_schema", "json_schema": {"name": "decide", "strict": true, "schema": {…}}}}
```

### `src/aap/llm/stub.py`
`LLM_BACKEND=stub`: extraction from `<truth>/<sha256>.truth.json`, a choice = the first real
candidate, adapter B = site defaults and the most used account. **Example (illustrative):** a generated
PDF with a truth file is "read" in milliseconds with exactly the printed values; backend `stub`.

### `src/aap/llm/model_fetch.py`
One-shot download into the `models` volume (`--embed` for bge-m3). **Example (illustrative):** first start
downloads `Qwen/Qwen2.5-VL-7B-Instruct` to `/models/Qwen2.5-VL-7B-Instruct` and writes a marker, so later starts are offline.

### `src/aap/llm/__init__.py`
Re-exports `LlmClient`, `LlmRequest`, `get_llm`.

### `src/aap/decide/__init__.py`
Package docstring: deciding the Oracle fields with the model (adapter B).

### `src/aap/decide/history.py`
`HistoryStore` from a delivery (`from_delivery`, training) or from the application database
(`from_db`, production); `store_key`. **Example (actual):** `store_key("STORE 0316") -> "316"`,
`store_key("#0368 Dallas") -> "368"`. For the running example, `from_db(s, 30116, as_of=2026-09-13)`
read supplier 30116's site defaults and keyed lines, which became the context pack below.

### `src/aap/decide/context.py`
The context pack, "as of" the GL date. **Example (actual, shortened):**

```json
{"context_pack_version": "kk/1", "as_of": "2026-09-13", "history_scope": "supplier", "fallback": false,
 "site": {"vendor_number": "1056", "vendor_site_code": "COLLIERSTA-HQ", "operating_unit": "ACSE US OU",
          "terms": "2/10 NET 30", "pay_group": "SUBSCRIPTION", "payment_method": "EFT", "liability_account": "01-000-2210-0000"},
 "accounts": [{"account": "01-510-6420-0000", "description": "IT - Cloud and infrastructure / Cloud compute and networking",
               "share": 0.978, "last_used": "2026-09-12", "typical_text": ["SQL Database Managed Database Quarterly"]},
              {"account": "01-510-6450-0000", "share": 0.013, …}, {"account": "01-510-7910-0000", "share": 0.008, …}],
 "recent_invoices": [{"invoice_date": "2026-09-12", "amount": "2451.41", "lines": [{"line_type": "ITEM", "accounts": ["01-510-6420-0000"]}]}, …]}
```

Every date in it is before 2026-09-13; `leaks(pack, as_of, invoice_num)` returns `[]`.

### `src/aap/decide/request.py`
The request: "Printed values" + "Context pack" as user text, the schema, the model. **Example (actual
printed values):**

```json
{"printed_from": "page", "vendor_name": "Solis PLC Inc", "invoice_number": "INV-2026-82096", "invoice_date": "2026-09-13",
 "total": "2881.08", "tax": "213.41", "terms_printed": "2% / 10 days, net 30", "store": null,
 "lines": [{"line_number": 1, "description": "SQL Database Managed Database Quarterly", "amount": "2667.67", "printed_as": "ITEM"}]}
```

### `src/aap/decide/schema.py`
The answer schema, restricted to this invoice's candidates. **Example (actual, the pack above):**
`terms_name: {"enum": ["2/10 NET 30", null]}`, `lines.items.account: {"enum": ["01-510-6420-0000", "01-510-6450-0000", "01-510-7910-0000", null]}`,
`line_number: {"enum": [1]}`, `basis` per field ∈ `printed | site_default | history | distribution_set | chosen | null`,
`minItems = maxItems = 1`. The model cannot write an account that is not in the pack.

### `src/aap/embed/__init__.py`
bge-m3 on the CPU (ONNX Runtime); `get_embedder()` returns `None` until the model is downloaded.
**Example (illustrative):** `get_embedder().embed(["SQL Database Managed Database Quarterly"])` → one 1024-d vector.

### `src/aap/embed/backfill.py`
Fills `gl_history_line.embedding` (every 5 minutes, or the CLI). **Example (illustrative):** after a reference sync adds 300 lines with 40 new texts, `backfill()` embeds the 40 distinct texts and returns 40.

---

## 11. L6 Decisions and outputs

### `src/aap/submit/decision.py`
`approved_invoice()` (latest version + the agents' pairs, GL lines, keyed lines), `approve()`,
`reject()`, `apply_corrections()`, `learn_gl()`. **Example (illustrative, the running example):** approve
by `clerk` without changes → `invoice_version` 3 kind `approved`, `lines[1].dist_account = 01-510-6420-0000`
(method `derived`, note "GL agent (exact_history)"), status `APPROVED`, submit queued. `learn_gl` adds
nothing (the account was automatic). A clerk-typed account would become a `gl_history_line` with `source=review`.

### `src/aap/submit/correct.py`
Corrections of the printed values as a new `extraction_run` (backend `user`). **Example (illustrative):**
the clerk changes `h_invoice_date` from `September 13, 2026` to `September 18, 2026` → `raw_output[0].changes =
[{"path": "invoice_date", "model": "September 13, 2026", "corrected": "September 18, 2026"}]`, status `EXTRACTED`, normalize queued.

### `src/aap/submit/submit.py`
Stage 10 (approved version → interface + APXIIMPT) and stage 11 (poll). **Example (actual key):**
`idempotency_key(UUID("34093db5-…"), 3) -> "34093db5-cd2f-44aa-a72b-53015c51fbf5:3"`. Illustrative
result: submission `submitted` → poll → `created`, `oracle_invoice_id 886016`, status `CREATED`.

### `src/aap/submit/apload.py`
The client's APLOAD file. **Example (actual, the running example with the GL account set):**

```text
H|INV-2026-82096|1056|COLLIERSTA-HQ|||09132026|2881.08000|AAP|213.41000|
L|INV-2026-82096|1056|COLLIERSTA-HQ|ITEM|||1|1|2667.67||01-510-6420-0000|
```

### `src/aap/pipeline/oracle_json.py`
The Oracle-ready JSON. **Example (actual, `python -m aap.pipeline.oracle_json --document 34093db5-…`, shortened):**

```json
{"meta": {"schema_id": "aap.oracle-invoice", "schema_version": "1.0", "document_status": "IN_REVIEW",
          "invoice_version": 2, "invoice_version_kind": "proposed", "model": "qwen2.5-vl-7b", "prompt_version": "v5",
          "account_layout": {"segment_count": 4, "separator": "-"}, "target_instance": "same values as the source instance"},
 "status": {"state": "needs_review", "postable": false, "validation": "warning",
            "validation_messages": ["C12 Source check: page has no text layer: values read from the image only",
                                    "V-REF Reference data current: last reference sync was 40 day(s) ago"],
            "review_reasons": [], "missing": [],
            "issues": [{"field": "header.vendor_name", "code": "unverified_image_only", "detail": "matched on tax ID"}, …]},
 "header": {"operating_unit": "ACSE US OU", "invoice_type_lookup_code": "STANDARD", "vendor_name": "Solis PLC Inc",
            "vendor_num": "1056", "vendor_site_code": "COLLIERSTA-HQ", "invoice_num": "INV-2026-82096",
            "invoice_date": "2026-09-13", "invoice_currency_code": "USD", "invoice_amount": "2881.08", "gl_date": "2026-09-13",
            "payment_currency_code": "USD", "terms_name": "2/10 NET 30", "terms_date": "2026-09-13",
            "payment_method_code": "EFT", "pay_group_lookup_code": "SUBSCRIPTION", "source": "AAP", "due_date": "2026-10-13", …},
 "lines": [{"line_number": 1, "line_type_lookup_code": "ITEM", "amount": "2667.67", "accounting_date": "2026-09-13",
            "dist_code_concatenated": "01-510-6420-0000", "account_source": "line",
            "distributions": [{"distribution_line_number": 1, "amount": "2667.67", "dist_code_concatenated": "01-510-6420-0000", …}]},
           {"line_number": 2, "line_type_lookup_code": "TAX", "amount": "213.41", "tax_rate_code": "US SALES 8%",
            "account_source": "oracle_setup", "distributions": []}],
 "source_ids": {"org_id": 204, "vendor_id": 30116, "vendor_site_id": 7101, "terms_id": 10008}}
```

The state is `needs_review` and not `ready` only because every value carries `unverified_image_only`
(a scanned page). With `LINE_KEYING=summary` and no keyed history, the lines would be one ITEM of 2881.08.

### `src/aap/pipeline/export.py`
`invoice.json`, `invoice.csv` (one row per line, fixed columns), the per-document ZIP (README, CSV, Oracle
JSON, validation, extraction runs, raw model output) and the bulk ZIP. **Example (illustrative):**
`invoice.csv` has 2 rows for the running example. The document, header and validation columns repeat;
`Line number` is 1 and 2; `Line amount` is 2667.67 and 213.41.

### `src/aap/pipeline/delete.py`
Deletes a document and everything derived from it; audit rows and anything in Oracle stay. **Example
(illustrative):** deleting an email's last attachment deletes the email too; `audit_event`
`document.deleted` records who; the original is purged only when no other document has the same SHA-256.

### `src/aap/submit/__init__.py`, `src/aap/pipeline/__init__.py`
Package markers.

---

## 12. L7 ERP adapter and reference sync

### `src/aap/adapters/base.py`
The ports `ErpReadPort` and `ErpWritePort` and their data classes (`ReferenceData`, `PoDetail`,
`Receipt`, `CcidCheck`, `KeyedInvoice`, `InterfacePayload`, …). **Example (illustrative):**
`adapter.ccid_valid("01-510-6420-0000", date(2026, 9, 13)) -> CcidCheck(ccid=12034, exists=True, enabled=True, active_on_date=True, valid=True)`.

### `src/aap/adapters/ebs_mock.py`
`MockEbsAdapter`: reads through `apps` views as `apps_ro`; writes the interface and submits APXIIMPT as
`apps_intf`. SQL uses EBS names, so a real Oracle adapter can reuse it. **Example (illustrative):**
`get_keyed_invoices(30116, before=date(2026, 9, 13), limit=20)` → the supplier's last 20 keyed invoices
with their lines (what `keying` learns from). `submit(payload, key)` → `SubmitRef(request_id=7340001, group_id="AAP-…")`.

### `src/aap/adapters/payload.py`
`CanonicalInvoice` → `InterfacePayload`; header tax and freight become lines. **Example (actual):**
header `invoice_amount 2881.08`, `terms_id 10008`, `payment_method_code EFT`, `org_id 204`; line 1 ITEM 2667.67,
line 2 TAX 213.41 `tax_rate_code "US SALES 8%"`, both `accounting_date 2026-09-13`. Before approval
`dist_code_concatenated` is still `null`; the GL account is added by `approved_invoice()`.

### `src/aap/adapters/__init__.py`
`get_read_adapter()` / `get_write_adapter()` from `ADAPTER` (`ebs_mock`).

### `src/aap/refsync/sync.py`
Replaces every `ref_*` table in one transaction and copies new distributions into `gl_history_line`.
**Example (illustrative):** nightly at 02:00 → `ref_sync_run` with counts such as `{"suppliers": 16, "sites": 20, "terms": 73, "ccids": 140, "gl_history_added": 0}` on the client replica.

### `src/aap/refsync/__main__.py`
`python -m aap.refsync [--full]`: the same sync from the command line.

---

## 13. L8 Data

### `src/aap/db/models.py`
SQLAlchemy models of the application database (see [DATABASE-SAMPLE-ROWS.md](DATABASE-SAMPLE-ROWS.md) for
five rows of each). **Example (illustrative):** `InvoiceVersion(document_id=…, version=2, kind="mapped", canonical_invoice={…})`.

### `src/aap/db/session.py`
`get_engine()`, `session_scope()` (commit on success, rollback on error). **Example:** `with session_scope() as s: s.get(Document, doc_id)`.

### `src/aap/db/migrate.py`
The `migrate` one-shot: EBS DDL and seed if empty, Alembic, Procrastinate schema, default value maps, first
reference sync. **Example (illustrative):** first start on an empty volume → EBS schema created and seeded
(seed 42), `alembic upgrade head` to 0006, `ref_sync_run` 1.

### `src/aap/db/migrations/env.py`, `script.py.mako`
Alembic environment and the template for new revisions. Revisions are in [§20](#20-prompts-templates-ddl-migrations).

### `src/aap/filestore.py`
Atomic writes under `/data/filestore`. **Example (actual):** `sha256_bytes(b"hello") -> "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"`;
the running example's original is at `originals/c8/c8585666…3fbeb`, its page at `pages/34093db5-…/1.png`.

### `src/aap/audit.py`
`audit(session, event_type, document_id=…, actor=…, **payload)`, insert only. **Example (illustrative):**
`extract.completed` with `{"backend": "vllm", "model": "qwen2.5-vl-7b", "prompt_version": "v5", "requests": 1, …}`.

### `src/aap/audit_check.py`
`python -m aap.audit_check [--since]`: every status chain unbroken, every decision audited, every waiting
document has an open task, every approval has a named person. **Example (illustrative):** exit 0 with
"0 problems". A document in `IN_REVIEW` with no open review task would be reported under `review`, with exit 1.

---

## 14. L9 Mock Oracle EBS

### `src/aap/ebs_mock/__init__.py`
Package docstring: mock Oracle EBS in PostgreSQL.

### `src/aap/ebs_mock/ddl_loader.py`
Applies `ddl/*.sql` in order and expands the `WHO` / `DFF` placeholders. **Example (illustrative):**
`apply_ddl(conn)` creates the schemas `fnd … inv`, about 55 tables, the `apps` views, the API functions and the grants.

### `src/aap/ebs_mock/import_program.py`
The mock Payables Open Interface Import (APXIIMPT): validate with real EBS reject codes, create
invoices, lines and distributions, update PO billed quantities, place holds. **Example (illustrative):**
an interface row with `invoice_num INV-2026-82096` for a supplier that already has it → rejection
`DUPLICATE INVOICE NUMBER`. Other codes: `INVALID SUPPLIER SITE`, `INVALID TERMS`, `ACCT DATE NOT IN OPEN PD`,
`INVALID DISTRIBUTION ACCT`, `LINES AMOUNT MISMATCH`, `INVALID PO LINE NUM`; holds `QTY REC`, `QTY ORD`, `PRICE`.

### `src/aap/ebs_mock/concurrent_manager.py`
The `ebs-cm` service: LISTENs for requests and moves them P → R → C after a random 1-10 s delay. **Example
(illustrative):** request 7340001 `APXIIMPT` pending → running → completed `NORMAL`; the adapter's poll then finds the invoice.

### `src/aap/ebs_mock/cli.py`
`aap-mock`: simulate business events. **Example (illustrative):** `aap-mock receive --po 4500123 --line 1 --qty 2`
inserts an `RCV_TRANSACTIONS` receipt; `aap-mock disable-ccid --ccid 01-510-6430-0000` makes the next GL check fail.

### `src/aap/ebs_mock/scenarios.py`
The 15 golden scenarios (S1-S15), shared by the seeder and the invoice generator. **Example:** S1 PO
invoice with a quantity hold, S2 non-PO GL coding, S3 missing PO number, S14 auto-reply, S15 unknown sender.

### `src/aap/ebs_mock/client_load.py`
Fills the mock schema from client extracts (the replica). **Example (actual):** `placeholder_account(123456, <8-segment layout>)`
→ `["X", "X", "X", "123456", "X", "X", "X", "X"]`, an account known only by its CCID. `ebs_kk` today: 16 suppliers, 20 sites, 494 invoices.

### Seed modules: `src/aap/ebs_mock/seed/`
Deterministic generator (seed 42, scale `default`). Row counts below are from the synthetic `ebs` database.

| File | Generates | Example rows (synthetic) |
|---|---|---|
| `__init__.py`, `__main__.py` | Orchestration; `python -m aap.ebs_mock.seed [--force] [--scale]`; refuses a `*_kk` database | — |
| `context.py` | Seeded randomness, ID allocation, row buffer | IDs from the EBS sequences (suppliers from 30000) |
| `foundation.py` | Currencies, lookups, users, concurrent programs | 10 currencies, 51 lookups, 8 users, 3 programs |
| `org.py` | Business group, operating units, ledgers, locations, people, buyers | 5 org units, 2 ledgers, 35 people |
| `gl.py` | Chart of accounts (4 segments), code combinations, periods, daily rates | 826 combinations, 108 period rows, 25,092 rates |
| `terms_tax.py` | Payment terms, tolerance templates, tax rates | 12 terms, 3 tolerances, 15 tax rates |
| `suppliers.py` | Suppliers, parties, sites, bank accounts | 162 suppliers (e.g. 30000 "Flowers Martin and Kelly Inc"), 291 sites, 225 bank accounts |
| `items.py` | Units of measure, categories, items | 15 UOMs, 60 categories, 874 items |
| `po.py` | POs, shipments, distributions, receipts | 911 POs, 3,570 lines, 3,607 receiving transactions |
| `invoices.py` | Historical invoices, lines, distributions, holds | 6,015 invoices, 21,140 lines, 150 holds |
| `scenarios.py` | The golden scenario fixtures on top | S1-S15 master data, POs and history |
| `invariants.py` | Checks after seeding; seeding fails if one breaks | "invoice amount = sum of lines", "billed <= received for 3-way lines" |

---

## 15. L10 Offline: client data

All commands write their outputs next to the delivery (`client-data/`) or under `test-data-kk/`; both are
git-ignored. The examples use the made-up fixture delivery (`python -m aap.clientdata.fixtures`).

| File | Does | Example (illustrative, fixture delivery) |
|---|---|---|
| `clientdata/__init__.py` | Package docstring | — |
| `clientdata/fixtures.py` | Writes a made-up delivery: 3 suppliers, 1 OU, 8-segment accounts, 14 non-PO invoices with PDFs (one image-only, one cancelled); `--broken` adds errors | `python -m aap.clientdata.fixtures out/kk-fixture` |
| `clientdata/tables.py` | Which file is which EBS table, required columns, aliases | `pay_terms.xlsx` → `AP_TERMS` |
| `clientdata/readers.py` | Reads every CSV/XLSX as rows with EBS column names; `num`, `dec`, `day` | `dec("(12.00)") -> -12.00`; `num("70001.0") -> 70001` |
| `clientdata/views.py` | Splits joined extracts (supplier/site view, account segment view) into tables | One row per contact × payment method → one site with the default method |
| `clientdata/terms.py` | Term lines from names when `AP_TERMS_LINES` is missing | `derive_term_line("30 NET 2%10")` → due 30 days, 2 % within 10 (actual) |
| `clientdata/lov.py` | List-of-values workbook → `FND_LOOKUP_VALUES` rows | Sheet "Invoice Type" → rows `INVOICE TYPE` / `STANDARD`, `CREDIT` |
| `clientdata/check.py` | Checks a delivery before loading: files, shape, joins, sums, per supplier; writes `manifest.json`, `check-report.md` | `--broken` → exit 1 with "1 distribution on an unknown account: DIST 900123" |
| `clientdata/replica.py` | Creates `ebs_kk`/`aap_kk`, loads the replica, runs migrations and the reference sync | `python -m aap.clientdata.replica --local --create-databases --from client-data\kk\<delivery>` |
| `clientdata/goldset.py` | Pairs each PDF with what AP keyed; splits test/dev/train; writes `history_exclude.json` | Held-out supplier + most recent ~15 % → test |
| `clientdata/history.py` | What history alone predicts (GL by majority, site defaults vs keyed); `history-report.md` | "terms kept as the site default on 100 % of invoices" → `TERMS_SOURCE=site_default` |
| `clientdata/labels.py` | Uploads the train split, compares the reading with the keyed record, lists what to check | `label-review.md`: invoice 1007 "total 1,274.95 read 1,247.95" |

`derive_term_line("2/10 NET 30")` returns due in 10 days with no discount (actual): the leftmost "10 NET"
is taken as the net days. None of the client's term names use that wording, so the replica is not
affected, but a delivery that does would get wrong term lines.

---

## 16. L10 Offline: eval

| File | Does | Example |
|---|---|---|
| `eval/__init__.py` | Package marker | — |
| `eval/__main__.py` | CLI: `python -m aap.eval --dir <set> [--split test] [--system s0\|s1\|s2] [--agents] [--rescore <id>] [--resume <id>]` | `--system s2` = adapter B (`DECIDE_MODE=apply`, adapter model) |
| `eval/harness.py` | Runs a set with truth files through stages 1-8 (and the agents), source `eval`; records `eval_run` / `eval_result`; appends to `runs/eval-runs.jsonl` | Illustrative: 55 invoices → `eval_run` with metrics JSON; the running example was one of them |
| `eval/metrics.py` | Pure scoring: truth vs pipeline, per field and per line | An empty truth value is correct only if the pipeline left it empty (catches invented bank accounts) |
| `eval/gl.py` | GL accounts of the Oracle JSON vs the keyed distributions, by amount | Keyed 2667.67 to 6420, JSON 6420 → GL correct for 100 % of the amount |
| `eval/shadow.py` | The Oracle JSON next to what AP keyed, field by field; lists invoices marked `ready` but not equal | "ready but not equal: 0" is the figure to watch |
| `eval/report.py` | Plain-text report of a run | Per-field accuracy table |
| `eval/model_use.py` | How often each decision point asked the model | Illustrative: `agent.gl_code` asked on 16 of 2,229 GL decisions (the synthetic `agent_decision` counts) |
| `eval/determinism.py` | Same file read N times one at a time and N at once; which fields differ | Illustrative: sequential 1 distinct answer, concurrent 2 (`lines[3].quantity` "2" / "20") |

---

## 17. L10 Offline: fine-tuning datasets and adapter B tooling

| File | Does | Example |
|---|---|---|
| `finetune/__init__.py` | Package marker | — |
| `finetune/export.py` | Collected labels: `extraction.jsonl` (model reading vs corrected/approved), `choices.jsonl`, page images | A corrected invoice → one line with `label: "corrected"`, `model_output`, `target` |
| `finetune/chat.py` | Datasets in the `aap-train-chat/1` contract: `extract` (adapter A), `decide` (adapter B, from keyed records, as-of packs, optional synthetic copies), `decide-smoke` | `decide --per-supplier 200 --synthetic` → 10 suppliers × 200 train examples, the same dev and test as the real-only control set |
| `decide/synth.py` | Synthetic copies of real train invoices: new number in the same pattern, date +0-14 days, amounts × 0.6-1.4; every Oracle value the parent's | Illustrative: parent `INV-4471` → copy `INV-8302`, marked `SYNTHETIC=Y`, `PARENT_INVOICE_ID` |
| `decide/evaluate.py` | Adapter B on a dataset split without the pipeline: exact, per-field, lines by count and amount, abstain, basis | Test (2026-12-03): 81.7 % exact, lines 82.4 %, header 100 % |
| `decide/curve.py` | Learning curve: train on 25/50/100 %, serve, score on dev | 500 / 1,000 / 2,000 examples → 78.8 / 80.8 / 86.5 % dev exact |

---

## 18. L10 Offline: training project

`training/` is its own Python project (torch, transformers, peft, bitsandbytes). It never imports `aap`
and reads only the dataset contract. It runs in the `train` container through `train.bat`.

| File | Does | Example |
|---|---|---|
| `src/aap_train/__init__.py` | Package docstring | — |
| `src/aap_train/config.py` | Run config (model, method, data, train, eval, logging) and refused combinations | `configs/b-qlora.yaml` + `--set method.rank=32 --set train.learning_rate=1e-4` |
| `src/aap_train/data.py` | Reads and checks the `aap-train-chat/1` dataset (version, hashes, every example) | A dataset with a changed file → refused (hash mismatch) |
| `src/aap_train/collate.py` | Examples → model inputs; loss on the answer only; too-long examples left out, never cut | 4,300-token example with `max_seq_len` 4,096 → counted in `run.json`, not trained |
| `src/aap_train/methods.py` | `qlora`, `lora`, `lora_projector`, `full`; vision encoder frozen | `qlora`: 4-bit base, LoRA on the language model, served as a vLLM adapter |
| `src/aap_train/train.py` | Trains, scores dev at each checkpoint, keeps the best | `train.bat run configs/b-qlora.yaml` → `runs/b-qlora-<time>/best.json` |
| `src/aap_train/evaluate.py` | Scores a checkpoint on dev (loss or generation) | `train.bat eval runs/<run> --checkpoint base` gives the no-adapter baseline |
| `src/aap_train/metrics.py` | Field-by-field scoring of generated JSON | `lines` F1, invented values, valid JSON |
| `src/aap_train/package.py` | Packages the best checkpoint for vLLM; `--slot decide` installs to `training/adapters/decide` | Then `start_container.bat` serves `qwen2.5-vl-7b-kk-decide` |
| `src/aap_train/sweep.py` | HPO: grid, random or Bayesian trials, resume, report | `train.bat sweep configs/sweeps/b-bayes.yaml` |
| `src/aap_train/bayes.py` | Gaussian-process proposals (Optuna GPSampler) on log dev loss | Trial 5 proposes rank 32, lr 1.1e-4 from trials 1-4 |
| `src/aap_train/tracking.py` | Run folder, metrics, optional W&B (metrics and config only) | `runs/<name>-<UTC>/metrics.jsonl` |
| `src/aap_train/envcheck.py` | GPU sm_120, CUDA 12.8, bf16, 4-bit, free memory and disk | Fails while vLLM holds the GPU |
| `src/aap_train/probe.py` | Made-up dataset at real sequence lengths, to measure memory and speed | Median 2.8k, max 4.2k tokens (measured 2026-11-23) |
| `configs/*.yaml`, `configs/sweeps/*.yaml` | Run configs (A, B, smoke, probe, full-3b) and sweeps (screen, bayes, data, promote) | `b-qlora.yaml`: adapter B, QLoRA, 2 epochs |
| `Dockerfile`, `pyproject.toml`, `uv.lock`, `.gitignore`, `README.md` | The training image, dependencies, ignored runs and data, the how-to | — |
| `tests/test_pipeline.py`, `test_sweep.py`, `test_bayes.py` | 26 / 9 / 22 tests without a GPU | See §21 |

---

## 19. L10 Offline: tools

| File | Does | Example |
|---|---|---|
| `tools/invoicegen/__init__.py`, `__main__.py` | Synthetic invoices from the mock EBS and scenarios: PDFs in 11 layouts, scanned copies, emails, truth files, manifest | `python -m tools.invoicegen --count 500 --out /data/invoicegen` (the running example is a file of such a set) |
| `tools/invoicegen/build.py` | Builds invoice documents (PO-backed and non-PO) from the `apps` views | A non-PO invoice for supplier 30116 with one IT line from its history |
| `tools/invoicegen/model.py` | Render model and ground truth | Truth file: printed values + expected mapped values |
| `tools/invoicegen/layouts.py` | Layouts, labels, number and date styles | "September 13, 2026" vs "13.09.2026" |
| `tools/invoicegen/render.py` | WeasyPrint HTML → PDF, scan noise (image-only PDF), `.eml` packaging, truth sidecars | The running example is a scanned, image-only PDF |
| `tools/invoicegen/deliver.py` | Sends a generated set through the API or inline | `--dir /data/invoicegen --api http://api:8080` |
| `tools/invoicegen/keyed.py` | PDFs for keyed invoices (real or synthetic) in each supplier's own layout | 2,144 PDFs for the adapter B dataset (2026-11-23) |
| `tools/invoicegen/templates/*.html.j2` | Jinja layouts: base, boxed, classic, cloud, compact, gst, letterhead, macros, minimal, modern, rechnung, service, sidebar | `cloud.html.j2`: a cloud-services bill layout |
| `tools/vllm_smoke.py` | One invoice → vLLM → schema JSON, with timing | `python -m tools.vllm_smoke --backend stub` |
| `tools/db_sample_rows.py` | First 5 rows of every table as Markdown | Wrote [DATABASE-SAMPLE-ROWS.md](DATABASE-SAMPLE-ROWS.md) |
| `tools/__init__.py` | Package marker | — |

---

## 20. Prompts, templates, DDL, migrations

### Extraction prompts: `src/aap/extraction/prompts/v1` … `v5`

Each version is a folder. Only `v5` (`CURRENT_VERSION`) is used; older ones stay so stored runs can be read.

| File (v5) | Used when | Example rule from the text |
|---|---|---|
| `extract_system.txt` | Every extraction request | "Copy every value exactly as it appears on the invoice … Do not convert, calculate, translate, round or guess." |
| `extract_grounded.txt` | A chunk with an image-only page | Asks for `evidence` boxes: the running example's `invoice_number` at `[626, 78, 750, 96]` |
| `extract_lines_only.txt` | Chunks after the first (more than 4 pages) | Lines only; header from chunk 1 |
| `extract_taxes.txt` | Tax rows do not add up (new in v5) | A second look at the tax rows only |
| `choose_system.txt` | Every choice (mapping, pairing, GL) | Pick one candidate ID or "none" |

### UI templates: `src/aap/api/templates/`

| File | Renders | Example |
|---|---|---|
| `base.html` | Layout, styles (light and dark), navigation, "acting as" box | Navigation "Dashboard · Admin", acting as `clerk` |
| `dashboard.html` | Figures, upload, records, breakdown | — |
| `_figures.html`, `_stats.html`, `_documents.html` | HTMX partials of the dashboard | `_documents.html` row: Solis PLC Inc · INV-2026-82096 · 2881.08 USD · IN_REVIEW |
| `document.html` | The invoice page (traced field by field in [OUTPUT-SCREEN-PROVENANCE.md](OUTPUT-SCREEN-PROVENANCE.md)) | — |
| `admin.html` | Job queue, reference sync, GL history counts, value-map proposals, failed documents, eval runs | "Queue llm: todo 0 · doing 1 · succeeded 214" |

### Mock EBS DDL: `src/aap/ebs_mock/ddl/`

| File | Creates | Example object |
|---|---|---|
| `00_schemas.sql` | Schemas `fnd hr gl hz iby zx ap po inv apps` | `CREATE SCHEMA ap` |
| `fnd.sql` | Currencies, lookups, users, flexfield value sets, concurrent programs and requests | `fnd.fnd_concurrent_requests` (sequence from 7340000) |
| `hr.sql` | Organisation units, locations, people | `hr.hr_all_organization_units` |
| `gl.sql` | Ledgers, code combinations, periods, daily rates | `gl.gl_code_combinations` |
| `hz_iby_zx.sql` | Parties, bank accounts, payment methods, tax rates | `iby.iby_ext_bank_accounts` |
| `inv.sql` | Items, categories, units of measure | `inv.mtl_system_items_b` |
| `po.sql` | POs, lines, shipments, distributions, releases, receipts | `po.rcv_transactions` |
| `ap.sql` | Suppliers, sites, terms, invoices, lines, distributions, holds, interface tables | `ap.ap_invoices_interface` (sequence from 500000) |
| `additions.sql` | Added 2026-11-04: flexfield structure (segment delimiter), payment methods, payment defaults | `fnd.fnd_id_flex_structures.concatenated_segment_delimiter` |
| `apps_views.sql` | One `apps.<table>` view per base table | `apps.ap_invoices_all` |
| `apps_api.sql` | Public APIs the adapter may call | `apps.ap_holds_pkg_insert_single_hold`, `apps.fnd_request_submit_request` |
| `grants.sql` | `apps_ro` read, `apps_intf` interface insert + submit | `GRANT INSERT ON apps.ap_invoices_interface TO apps_intf` |

### Alembic revisions: `src/aap/db/migrations/versions/`

| Revision | Change |
|---|---|
| `0001_baseline.py` | All tables from the model metadata (2026-09-28) |
| `0002_submission_polling.py` | `submission` keeps the interface row ID and polling state |
| `0003_remove_mailbox.py` | Mailbox tables dropped; waiting documents back to review |
| `0004_coa_layout_payments.py` | `ref_ccid` with every segment; site payment defaults; `ref_payment_method` |
| `0005_ref_lookup.py` | `ref_lookup` (Payables lookups) for rule V-LOV |
| `0006_context_pack_history.py` | `gl_history_line` gets site, invoice, GL date, line and distribution set; `ref_distribution_set` |

---

## 21. Tests

`pytest` from the repository root. Unit tests need no database; integration and e2e tests use the
stack's PostgreSQL and the stub model. Every fixture is made up.

| File | Tests | Proves |
|---|---:|---|
| `tests/conftest.py` | — | Shared fixtures (databases, settings, stub) |
| `e2e/test_scenarios.py` | 4 | S1-S15 through the pipeline and agents; vendor problems go to review; recheck after a receipt; audit complete |
| `e2e/test_submit.py` | 5 | Approve → submit → APXIIMPT → result |
| `e2e/test_corrections.py` | 4 | A correction re-runs the invoice and is kept as a label; approved model mapping → proposal |
| `e2e/test_ui.py` | 5 | Every page renders; approve with correction, reject, upload queue, delete |
| `e2e/test_embeddings.py` | 3 | bge-m3 + pgvector similarity for GL |
| `e2e/test_hardening.py` | 5 | Failures end in a visible, recoverable state |
| `integration/test_ebs_mock.py` | 5 | Mock EBS invariants, views, roles, import |
| `integration/test_adapter_refsync.py` | 5 | Adapter read side and reference sync |
| `integration/test_coa_payments.py` | 2 | Chart-of-accounts structure and payment methods end to end |
| `integration/test_replica_load.py` | 5 | Replica from the fixture delivery: separate databases, 8 segments, history without test/dev |
| `unit/test_oracle_json.py` | 15 | Oracle JSON, payload, account layout, instance map |
| `unit/test_keying.py` | 8 | `LINE_KEYING=summary` |
| `unit/test_decide_schema.py`, `test_decide_context.py`, `test_decide_dataset.py`, `test_decide_synth.py` | 10 / 11 / 8 / 9 | Adapter B schema, context pack (as-of rule), dataset, synthetic copies |
| `unit/test_real_invoice_rules.py`, `test_call_followups.py`, `test_client_scope_rules.py` | 22 / 13 / 7 | Rules from the real sample invoices and the functional-team calls; `PO_NOT_FOUND`, `BANK_NOT_ON_FILE` |
| `unit/test_terms_payment_mapping.py`, `test_lookups.py`, `test_taxid.py`, `test_normalize.py` | 12 / 7 / 9 / 5 | Terms and payment defaults, lookup codes, tax IDs, normalisation |
| `unit/test_clientdata.py`, `test_clientdata_views.py`, `test_labels_export.py` | 11 / 13 / 7 | Delivery reading, checks, views, labels |
| `unit/test_invoice_export.py`, `test_apload.py`, `test_source_corrections.py` | 10 / 7 / 5 | CSV/JSON exports, APLOAD, corrections |
| `unit/test_eval_metrics.py`, `test_eval_shadow.py`, `test_determinism.py` | 5 / 10 / 2 | Eval scoring, shadow comparison, determinism report |
| `unit/test_finetune_chat.py`, `test_invoicegen_keyed.py`, `test_llm_stub.py` | 5 / 6 / 3 | Dataset contract, keyed invoice PDFs, stub answers |
| `unit/test_route_and_source_check.py`, `test_filetypes.py`, `test_seed_build.py`, `test_seed_guard.py`, `test_worker_recover.py` | 5 / 1 / 1 / 2 / 1 | Routing, file types, deterministic seed, seed never writes into `*_kk`, orphaned-job recovery |
| `training/tests/test_pipeline.py`, `test_sweep.py`, `test_bayes.py` | 26 / 9 / 22 | Training config, contract, masking, LoRA targets, HPO (no GPU) |

---

## 22. Runtime and repository files

| File | Does | Example |
|---|---|---|
| `start_container.bat` | The one startup script: GPU detection, build, start, health waits, adapters, status | `start_container.bat --no-build`; `start_container.bat status` |
| `train.bat` | Training jobs in the `train` container; stops and restarts vLLM | `train.bat run configs/b-qlora.yaml` |
| `docker-compose.yml` | The stack (§3 of the architecture) | `docker compose --profile gpu up -d` |
| `docker-compose.lora.yml` | vLLM with the two LoRA slots | Serves `qwen2.5-vl-7b-kk-read` and `-kk-decide` |
| `docker-compose.dev.yml` | Development override: source bind-mounted into api and worker for live reload | `DEV_RELOAD=1` in `.env`, then `-f docker-compose.dev.yml` |
| `docker/app.Dockerfile` | The application image (api, worker, migrate, ebs-cm; WeasyPrint) | `aap-app:dev` |
| `docker/vllm.Dockerfile` | vLLM 0.10.1.1 with the RTX 5090 (sm_120) patch | `aap-vllm:dev` |
| `docker/postgres/init/01-databases-roles.sql` | First start: databases `aap`, `ebs` and the roles `aap_owner`, `aap_app`, `ebs_owner`, `apps_ro`, `apps_intf` | `CREATE DATABASE ebs OWNER ebs_owner` |
| `docker/wslconfig.example` | WSL2 memory template (24 GB) | Copy to `%UserProfile%\.wslconfig` |
| `.env.example`, `.env.kk.example` | Settings templates (synthetic, client replica) | `.env` is git-ignored |
| `pyproject.toml`, `uv.lock`, `alembic.ini` | Application dependencies and tools; Alembic config | `uv run pytest` |
| `.gitignore`, `.gitattributes`, `.dockerignore` | Keep client data, runs and models out of git and images | `client-data/*`, `test-data-kk/`, `/runs/` |
| `client-data/README.md` | How deliveries are stored (the data itself is ignored) | `client-data/kk/<date>-<sender>/` |
| `README.md`, `CHANGELOG.md`, `PRODUCT.md`, `DESIGN.md`, `.impeccable/*` | Overview, change log, product and UI design notes | — |
| `docs/oracle-invoice.schema.json`, `docs/oracle-invoice.sample.json` | JSON Schema of the Oracle JSON and a made-up sample (`python -m aap.pipeline.oracle_json --schema`) | Sample supplier "Northwind Packaging LLC" |
| `marketing/demo-video/*` | Demo video page and render/voice-over scripts | — |
