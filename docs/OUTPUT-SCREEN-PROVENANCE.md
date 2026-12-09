# AAP Module: Where Each Output on the Invoice Screen Comes From

| Item | Value |
|---|---|
| State described | `main`, 2026-12-08 |
| Readers | Engineers, testers and reviewers who need to know which code produced a value on the screen |
| Screen | The invoice page `GET /ui/documents/{id}` (`api/ui.py: document_page` → `templates/document.html`) and the Oracle-ready JSON it leads to (`GET /api/documents/{id}/oracle.json`) |
| Layers | As defined in [SYSTEM-ARCHITECTURE.md §2](SYSTEM-ARCHITECTURE.md#2-layers) |

The example values are those of the running example in
[FILE-BY-FILE-WORKED-EXAMPLES.md](FILE-BY-FILE-WORKED-EXAMPLES.md#the-running-example): a generated invoice
from Solis PLC Inc, INV-2026-82096, processed with adapter B on 2026-12-07. Where today's settings
(`LINE_KEYING=summary`) would show something else, the table says so.

---

## 1. The screen at a glance

```text
┌──────────────────────────────────────────────────────────────────────────────────────────────┐
│ [A] Dashboard · Admin                                              Acting as [clerk]   (base) │
├──────────────────────────────────────────────────────────────────────────────────────────────┤
│ [B] Solis PLC Inc · INV-2026-82096 — IN_REVIEW                                                │
│ [C] Document 34093db5-… · pdf · from eval · flags …                                           │
│ [D] Back to the records · Download everything (ZIP) · invoice CSV · invoice JSON · [Delete]   │
├───────────────────────────────────────┬──────────────────────────────────────────────────────┤
│ [E] Original file (PDF viewer)        │ [F] Review task: reasons · suggested action · summary│
│                                       │ [G] Decision: lines · PO · PO line · GL account      │
│                                       │     [Approve and post to Oracle] [Reject]  PO: —     │
│                                       │ [H] ▸ Correct what was read from the invoice         │
│                                       │ [I] Invoice: Field · Value · On the invoice · Method │
│                                       │              · Flags  (24 rows)                      │
│                                       │ [J] Validation: warnings and failures                │
│                                       │ [K] Agent decisions: Node · Chosen · Reason · Model  │
│                                       │ [L] Holds                                            │
│                                       │ [M] Oracle: Key · Status · Request · Invoice id      │
│                                       │ [N] History: time · status · reason                  │
└───────────────────────────────────────┴──────────────────────────────────────────────────────┘
```

How the page is assembled (`api/ui.py: document_page`, L1):

| Page variable | Read from | Produced by (layer, component) |
|---|---|---|
| `doc` | `document` row | L3 `ingest/intake.py`; status moved by every stage through L2 `pipeline/status.py: set_status` |
| `inv` | Newest `invoice_version` of kind `mapped`, `user` or `vendor_reply` (`pipeline/stages.py: document_summary`) | L3 `mapping/map.py` (kind `mapped`) on top of L3 `normalize/normalize.py` |
| `preview` | `submit/decision.py: approved_invoice()`, only in `IN_REVIEW`, `ON_HOLD`, `ORACLE_ERROR` | L6, combining `inv` with the last finished `agent_run.outcome` (L4: keyed lines, PO pairs, GL lines) |
| `source` | Newest `extraction_run` (`submit/correct.py: latest_extraction`), same statuses | L3 `extraction/extract.py` (backend `vllm`), or L6 `submit/correct.py` (backend `user`) |
| `validation` | `validation_result`, last run of the version in `inv` | L3 `validation/engine.py` + `validation/rules/*` |
| `tasks` | Open `review_task` rows | L4 `agents/nodes/finalize.py` (or L2 `pipeline/stages.py` on an error) |
| `decisions` | All `agent_decision` rows of the document | L3 `mapping/choose.py` (mapping choices) and L4 nodes (`agents/context.py: decide`) |
| `holds` | `hold` rows | L4 `agents/nodes/matching.py: hold`; L6 `submit/submit.py`; L4 `finalize` (release) |
| `submissions` | `submission` rows of the document's versions | L6 `submit/submit.py` → L7 `adapters/ebs_mock.py` → L9 `ebs_mock/import_program.py` |
| `history` | `document_status_history` rows | L2 `pipeline/status.py: set_status`, called by every stage and decision |

---

## 2. Region by region

### [A] Header bar (`templates/base.html`)

| Output | Example | Layer · component | Detail |
|---|---|---|---|
| Navigation | Dashboard · Admin | L1 · `base.html` | Static links; the current page is underlined (`nav`) |
| Acting as | clerk | L1 · `api/ui.py: _user`, `/ui/whoami` | Cookie `aap_user`; no authentication in this build. The name is stored as `uploaded_by`, `approved by`, `resolved_by` |

### [B] Title

| Output | Example | Layer · component | Detail |
|---|---|---|---|
| Supplier name | Solis PLC Inc | L3 · `mapping/map.py: map_supplier` | The **supplier master's** name (`ref_supplier`, copied from Oracle by L7 `refsync`), not the printed text. Before a match, the printed name from L3 `normalize` |
| Invoice number | INV-2026-82096 | L3 · `normalize/normalize.py` | Printed value, stripped |
| Status | IN_REVIEW | L2 · `pipeline/status.py`; set last by L4 `finalize` | Later `APPROVED` (L6 `decision.approve`), `SUBMITTED` / `CREATED` / `ORACLE_ERROR` (L6 `submit/submit.py`) |

### [C] Document line

| Output | Example | Layer · component | Detail |
|---|---|---|---|
| Document ID | 34093db5-cd2f-44aa-a72b-53015c51fbf5 | L3 · `ingest/intake.py` | New UUID per received file |
| File type | pdf | L3 · `ingest/filetypes.py: detect` | From the content, not the extension |
| Source | eval (an upload shows `upload`) | L3 · `ingest/intake.py` | `upload` (UI/API), `eval` (eval harness), `kk-train` (label upload) |
| Email link | — | L3 · `ingest/unpack.py` | `parent_id` of an attachment unpacked from an `.eml` / `.msg` |
| Flags | — | L3 · `ingest/unpack.py`, `extraction/extract.py` | Document-level flags such as `unknown_sender`, `multiple_invoices`, `multi_request`, `tax_reread` |
| Error | — | L2 · `pipeline/stages.py: run_stage` | Text of the exception on the last failed attempt (`FAILED`) |

### [D] Links and Delete

| Output | Layer · component | What it returns |
|---|---|---|
| Back to the records | L1 · `api/ui.py: dashboard` | The dashboard records table |
| Download everything (ZIP) | L6 · `pipeline/export.py: document_zip` (route `api/main.py: export_document`) | README, `invoice.csv`, `oracle_invoice.json`, `invoice.json`, `validation.json`, `extraction_runs.json`, `model_output/` |
| invoice CSV | L6 · `pipeline/export.py: invoice_csv` | One row per line in the fixed column layout |
| invoice JSON | L6 · `pipeline/export.py: invoice_json` | The newest invoice version with every field's provenance (not the Oracle JSON) |
| Delete record | L6 · `pipeline/delete.py` (route `api/ui.py: delete_document`) | Removes the document and everything derived; audit rows and anything in Oracle stay |

The **Oracle-ready JSON** has no link on the page. It is at `/api/documents/{id}/oracle.json` and in the ZIP
as `oracle_invoice.json`. Its fields are traced in [§3](#3-the-oracle-ready-json).

### [E] Original file

| Output | Layer · component | Detail |
|---|---|---|
| The PDF / image in a frame | L1 · `api/main.py: get_file` reading L8 · `filestore.py` | The bytes stored by L3 `intake` at `originals/c8/c8585666…`, served with the detected MIME type. The page images the model saw are separate (`pages/<id>/1.png`) |

### [F] Review task panel (one per open task)

| Output | Example | Layer · component | Detail |
|---|---|---|---|
| Reason codes | *(none: "Review")* | L4 · `agents/nodes/finalize.py`, from `state["reasons"]` | Added by `triage` (`BANK_CHANGE`, `UNKNOWN_SENDER`, `DUPLICATE`, `SUPPLIER_INACTIVE`, `PO_NOT_OPEN`, `INVOICE_MATH`, `DATA_MISSING`, `VALIDATION_FAILED`, `DATE_AMBIGUOUS`, `CHECK_MAPPING`), the PO nodes (`PO_MISSING`, `PO_SUGGESTED`, `RELEASE_MISSING`, `LINE_NOT_ON_PO`, `LINE_PAIRED_BY_MODEL`, `QTY_VARIANCE`, `PRICE_VARIANCE`), `gl_code` and `decide` (`GL_REVIEW`), `decide` (`MODEL_DIFFERS`). Outside the graph: `AGENTS_ERROR` (L2 `stage_agents`), `ORACLE_UNAVAILABLE` (L2 `run_stage`) |
| Suggested action | approve | L4 · `triage` sets it for a problem route; else `finalize.ACTIONS` by first reason; else `approve` | e.g. `verify_bank_details_by_phone`, `ask_vendor_for_corrected_invoice`, `confirm_gl_accounts`, `check_oracle_fields` |
| Summary | `GL: line 1: 01-510-6420-0000 (exact_history)` | L4 · `finalize` | The nodes' notes (validation messages from `triage`, "Keyed as AP keys this supplier: …" from `keying`, "Adapter B: …" from `decide`), then "PO matching: …" and "GL: …" lines |

### [G] Decision form (shown only in `IN_REVIEW`, `ON_HOLD`, `ORACLE_ERROR`)

Built from `preview = approved_invoice()` (L6). Only lines of type `ITEM` are listed.

| Column | Example | Layer · component | Detail |
|---|---|---|---|
| # | 1 | L3 `mapping/map.py: map_lines`; with `LINE_KEYING=summary` L4 `keying` via `tools/keying.py: apply_keyed` | Line number of the Oracle invoice |
| Line | SQL Database Managed Database Quarterly | L3 `extraction` → `normalize` | Printed description. **Today** (`LINE_KEYING=summary`): empty, because keyed lines have no description |
| Qty, Price | — | L3 `normalize/amounts.py` | Empty when not printed (as here) |
| Amount | 2667.67 | L3 `normalize`; with keying L4 `keying` | **Today**: 2881.08 (one ITEM line for the whole amount, tax included) for a supplier without separate tax lines |
| PO | — | L4 · `agents/nodes/matching.py` (pairs), placed by L6 `approved_invoice` | `4500123`, or `4500210-2` for a blanket release |
| PO line | — | L4 · `matching.pair_lines` (`tools/pairing.py`) | Paired PO line number |
| GL account (non-PO) | 01-510-6420-0000 | L4 · `agents/nodes/gl.py` (exact history here), replaced by L4 `decide` in `apply` mode when the model differs | The cost-center segment comes from the printed store (L3 `map_location`) when there is one. Live-checked with L7 `adapter.ccid_valid` |
| PO: … (under the buttons) | — | L3 `normalize` (printed) or L4 `find_po` (searched) | Header PO number |
| Approve and post to Oracle | — | L1 `api/ui.py: decide` → L6 `submit/decision.py: approve` → L2 enqueue `submit` | Only the values the clerk changed become corrections (method `user`) |
| Reject | — | L6 `submit/decision.py: reject` | Note required |

### [H] Correct what was read from the invoice

| Output | Layer · component | Detail |
|---|---|---|
| Header fields (`document_type` … `bank_change_notice`, 22 rows) and line fields (`description`, `item_code`, `quantity`, `uom`, `unit_price`, `amount`, `po_number`) | L3 · `extraction/extract.py` (the model's reading, `SourceInvoice`) or L6 · `submit/correct.py` (an earlier correction) | Values **as printed**, before normalising. Example: `invoice_date` = "September 13, 2026", `total` = "2,881.08" |
| Save corrections and check again | L6 · `submit/correct.py: correct_extraction` | New `extraction_run` (backend `user`); status `EXTRACTED`; stages 6-8 and the agents run again |

### [I] Invoice table (24 rows)

Columns for every row: **Value** = `Field.value`, **On the invoice** = `Field.source_value`, **Method** =
`Field.method`, **Flags** = `Field.flags`. This table shows the mapped invoice before the agents. The
agents' PO pairing, GL accounts and keyed lines appear in [G] and in the Oracle JSON, not here.

The flag `unverified_image_only` on most rows of the example comes from L3 `extraction/source_check.py`
(the page had no text layer to confirm the values against).

| Field | Example value | On the invoice | Method | Set by (layer · component) |
|---|---|---|---|---|
| `invoice_type` | STANDARD | Invoice | normalized | L3 · `normalize.py: _invoice_type` (title); `_apply_sign` makes it CREDIT for a negative total |
| `vendor_name` | Solis PLC Inc | Solis PLC Inc | exact | L3 · `map.py: map_supplier`: value map → tax ID → name key → fuzzy → model choice (`choose.py`) |
| `vendor_id` | 30116 | Solis PLC Inc | exact | L3 · `map.py: map_supplier` (`ref_supplier`, from L7 `refsync`) |
| `vendor_site_code` | COLLIERSTA-HQ | | derived | L3 · `map.py: map_site` (note "only pay site") |
| `vendor_tax_id` | 26-7281485 | 26-7281485 | normalized | L3 · `normalize.py` (upper case, no spaces); checked by C6/C7 |
| `invoice_num` | INV-2026-82096 | INV-2026-82096 | normalized | L3 · `normalize.py` |
| `invoice_date` | 2026-09-13 | September 13, 2026 | normalized | L3 · `normalize/dates.py: parse_date` with the country hint (`hints.py`) |
| `due_date` | 2026-10-13 | | derived | L3 · `normalize.py` when printed; else `map.py: map_invoice` = invoice date + term days |
| `gl_date` | 2026-09-13 | | derived | L3 · `normalize.py` (= invoice date), then `map.py` applies `GL_DATE_POLICY` and the open periods (`ref_gl_period`) |
| `currency_code` | USD | USD | normalized | L3 · `normalize/currency.py`; `map.py: map_org_currency` uses the supplier default for an ambiguous symbol |
| `terms_name` | 2/10 NET 30 | 2% / 10 days, net 30 | normalized | L3 · `normalize.py` keeps the text; `map.py: map_terms` matches it to `ref_terms` (with `TERMS_SOURCE=site_default`: the site's terms) |
| `po_number`, `po_release_num` | — | | | L3 · `normalize.py: _po_ref` (printed "4500210-2" → 4500210 / 2); `map.py` when printed on lines |
| `location_ref` | — | | | L3 · `normalize.py` (printed store / branch) |
| `cost_center` | — | | | L3 · `map.py: map_location` (`value_map` `location`, loaded by `mapping/locations.py`) |
| `subtotal` | 2667.67 | 2,667.67 | normalized | L3 · `normalize/amounts.py`; derived from lines when not printed |
| `tax_amount` | 213.41 | 213.41 | normalized | L3 · `normalize.py` (sum of the printed tax rows) |
| `freight_amount` | — | | | L3 · `normalize.py` |
| `invoice_amount` | 2881.08 | 2,881.08 | normalized | L3 · `normalize/amounts.py` (printed total) |
| `bank_account`, `bank_routing`, `iban` | — | | | L3 · `normalize.py: _bank`, `_iban` (digits, ABA check); compared by C11 |
| `bank_change_notice` | — | | | L3 · `normalize.py` (printed notice text) → C11 fails → `BANK_CHANGE` |
| `org_id` | 204 | | derived | L3 · `map.py: map_org_currency` (from the supplier site) |

### [J] Validation

| Output | Example | Layer · component | Detail |
|---|---|---|---|
| Result · rule · message (warnings and failures only) | warning · C12 · page has no text layer: values read from the image only<br>warning · V-REF · last reference sync was 40 day(s) ago | L3 · `validation/engine.py` and `validation/rules/r01`-`r14` | The last run on the version in [I]. Passes and skips are hidden; with none left the table says "All checks passed." Live rules (C10, V-PO, V-FX, V-GL) ask Oracle through L7 |

### [K] Agent decisions

One row per `agent_decision`, in the order written.

| Node (example rows) | Chosen | Reason | Model | Layer · component |
|---|---|---|---|---|
| `triage` | `{"value": "non_po"}` | | | L4 · `agents/nodes/triage.py` |
| `keying` *(today)* | the keyed lines | "one ITEM line for the whole amount; tax 213.41 included; …" | | L4 · `agents/nodes/keying.py` + `tools/keying.py` |
| `gl_code` | `[[1, "01-510-6420-0000", "exact_history"]]` | line 1: 136 of 139 past lines with the same text coded 6420; 6450, 7910 (3) treated as past miscoding | | L4 · `agents/nodes/gl.py` + `tools/gl.py` |
| `decide` | adapter B's whole answer (truncated to 80 characters on screen) | agrees with the code | qwen2.5-vl-7b-kk-decide | L4 · `agents/nodes/decide.py`, model call through L5 `llm/client.py` with the request from L5 `decide/request.py` |
| `finalize` | `{"value": "IN_REVIEW"}` | clean | | L4 · `agents/nodes/finalize.py` |
| `map.supplier`, `map.site`, `map.terms`, `map.category` *(when asked)* | the candidate the model picked | the model's reason | qwen2.5-vl-7b | L3 · `mapping/choose.py`, called by `mapping/map.py` |
| `agent.gl_code`, `agent.pair_lines` *(when asked)* | the candidate the model picked | the model's reason | qwen2.5-vl-7b | L4 · `gl.py` / `matching.py` through `mapping/choose.py` |
| `find_po`, `pair_lines`, `three_way`, `hold` *(PO invoices)* | PO, pairs, variances, holds | | | L4 · `agents/nodes/matching.py` |

`GET /api/documents/{id}/agents` adds each row's candidates and every run's `outcome` (pairs, GL lines, keyed
lines, adapter B's comparison). The inputs, the prompt and the raw model output are in the `agent_decision`
table (`inputs`, `prompt`, `raw_output`).

### [L] Holds

| Output | Layer · component | Detail |
|---|---|---|
| Hold code, line, status, summary | L4 · `matching.hold` (status `proposed`); L6 · `submit/submit.py: check_result` applies it once the import has created the invoice, through L7 `adapter.apply_hold` → L9 `ap_holds_pkg_insert_single_hold`; L4 · `finalize` or `recheck_holds` releases it (`released`) | Codes `QTY REC`, `QTY ORD`, `PRICE`. Empty for the example (non-PO) |

### [M] Oracle

| Column | Layer · component | Detail |
|---|---|---|
| Key | L6 · `submit/submit.py: idempotency_key` | Last 10 characters of `<document_id>:<version>` (e.g. `…2e3fbeb:3`); also in `AP_INVOICES_INTERFACE.ATTRIBUTE15` |
| Status | L6 · `submit/submit.py: stage_submit`, `check_result` | `submitted` → `created` or `error` |
| Request | L7 · `adapters/ebs_mock.py` (submit) / L9 `fnd_request_submit_request` | Concurrent request ID, e.g. 7340001 |
| Invoice id | L9 · `ebs_mock/import_program.py` | `AP_INVOICES_ALL.INVOICE_ID` created by the import |
| Holds / errors | L9 · `import_program.py` (reject codes, e.g. `DUPLICATE INVOICE NUMBER`, `INVALID SUPPLIER SITE`; holds) read back by L7 | An error opens a review task (`ORACLE_ERROR`) |

### [N] History

| Output | Example | Layer · component |
|---|---|---|
| Time · status · reason | 2026-12-07 06:23:14 PARSED … 06:23:44 IN_REVIEW "clean" | L2 · `pipeline/status.py: set_status`, called by every stage (L3), the agent run (L4) and decisions and submission (L6). The time is the start of the transaction that made the change |

---

## 3. The Oracle-ready JSON

`GET /api/documents/{id}/oracle.json`, built by L6 `pipeline/oracle_json.py: oracle_invoice()`. Before
approval it uses `approved_invoice()` (the proposal: newest reviewed version + the agents' keyed lines,
PO pairs and GL accounts); after approval, the `approved` version. Header and lines come from the same
`InterfacePayload` (L7 `adapters/payload.py: build_payload`) that the adapter posts to Oracle.

### `meta`

| Field | Example | Layer · component |
|---|---|---|
| `schema_id`, `schema_version` | aap.oracle-invoice, 1.0 | L6 · constants in `oracle_json.py` |
| `generated_at` | 2026-12-08T12:42:24Z | L6 · time of the request |
| `document_id`, `filename`, `document_status` | 34093db5-…, R0040_30116_INV-2026-82096.pdf, IN_REVIEW | L3 · `intake`; L2 · status |
| `invoice_version`, `invoice_version_kind` | 2, proposed | L3 · `stages._new_version`; `approved` after L6 `approve` |
| `model`, `prompt_version` | qwen2.5-vl-7b, v5 | L3 · `extraction_run` of the last model reading |
| `account_layout` | 4 segments, "-" (client replica: 8, ".") | L0 · `common/coa.py` from `GL_SEGMENT_*` |
| `target_instance` | same values as the source instance | L3 · `mapping/instance.py` (`INSTANCE_MAP_FILE`) |

### `status`

| Field | Example | Layer · component |
|---|---|---|
| `state` | needs_review | L6 · `oracle_json._state`: `ready` only in `IN_REVIEW` / `ORACLE_ERROR` with no review reasons, nothing missing, no issues and no failed rule; else `needs_review`; `on_hold`, `approved`, `submitted`, `created`, `rejected` from the document status |
| `postable` | false | L6 · `state` is `ready` or `approved` and nothing is missing |
| `validation`, `validation_messages` | warning; "C12 Source check: …", "V-REF Reference data current: …" | L3 · `validation` (last run) |
| `review_reasons` | [] | L4 · open review tasks' reason codes (`finalize`) |
| `missing` | [] | L6 · `REQUIRED_HEADER` / `REQUIRED_LINE` / `REQUIRED_DISTRIBUTION` (the Invoice Workbench mandatory fields) |
| `issues` | `header.vendor_name: unverified_image_only (matched on tax ID)`, … | L6 · `oracle_json._issues` from field flags (L3 `source_check`, `map`), `chosen_by_model` (L3 `choose`), `gl_review` (L4 `gl_code` / `decide`), `not_in_instance_map` (L3 `instance`) |

### `header`

| Field | Example | Layer · component |
|---|---|---|
| `operating_unit` | ACSE US OU | L3 · `map_org_currency` (site's OU) |
| `invoice_type_lookup_code` | STANDARD | L3 · `normalize` (title, sign) |
| `vendor_name`, `vendor_num` | Solis PLC Inc, 1056 | L3 · `map_supplier` (supplier master) |
| `vendor_site_code` | COLLIERSTA-HQ | L3 · `map_site` |
| `invoice_num`, `invoice_date` | INV-2026-82096, 2026-09-13 | L3 · `normalize` |
| `invoice_currency_code`, `payment_currency_code` | USD, USD | L3 · `normalize/currency`, `map_payment` |
| `invoice_amount` | 2881.08 | L3 · `normalize/amounts` |
| `gl_date` | 2026-09-13 | L3 · `map.py` (`GL_DATE_POLICY`, open period) |
| `terms_name`, `terms_date` | 2/10 NET 30, 2026-09-13 | L3 · `map_terms` (`TERMS_SOURCE`), `map.terms_date` (`TERMS_DATE_BASIS`) |
| `payment_method_code`, `pay_group_lookup_code` | EFT, SUBSCRIPTION | L3 · `map_payment` (site defaults, else supplier) |
| `exchange_rate_type`, `exchange_date` | null | L7 · `build_payload` (foreign currency only) |
| `po_number` | null | L3 · `normalize` (printed) or L4 · `find_po` via `approved_invoice` |
| `description` | Solis PLC Inc invoice INV-2026-82096 | L3 · `map_invoice` |
| `source` | AAP | L0 · `INVOICE_SOURCE` setting (L3 `normalize` default) |
| `due_date` | 2026-10-13 | L3 · `normalize` / `map_invoice` (information only; Oracle computes it) |

### `lines[]` and `distributions[]`

| Field | Example (line 1 / line 2) | Layer · component |
|---|---|---|
| `line_number`, `line_type_lookup_code` | 1 ITEM / 2 TAX | L3 · `map_lines` (header tax → TAX line). **Today** with `LINE_KEYING=summary`: L4 · `keying` → one ITEM 2881.08, no TAX line, unless the supplier's history keys tax apart |
| `amount` | 2667.67 / 213.41 | L3 · `normalize`; keyed amount from L4 `keying` |
| `accounting_date` | 2026-09-13 | L7 · `build_payload` (= GL date) |
| `description` | SQL Database Managed Database Quarterly / Tax US SALES 8% | L3 · `normalize`, `map_lines`; empty on keyed lines |
| `quantity_invoiced`, `unit_price`, `unit_of_meas_lookup_code` | null | L3 · `normalize`, `map_lines` (UOM) |
| `po_number`, `release_num`, `po_line_number` | null | L4 · `matching.pair_lines`, placed by L6 `approved_invoice` |
| `tax_rate_code` | — / US SALES 8% | L3 · `map_lines` (`ref_tax_rate`) |
| `dist_code_concatenated` | 01-510-6420-0000 / null | L4 · `gl_code`, replaced by L4 `decide` in `apply` mode when the model differs; a clerk's account (L6 `apply_corrections`) wins |
| `account_source` | line / oracle_setup | L6 · `oracle_json._line`: `po_match` for PO lines, `oracle_setup` for tax and freight without an account |
| `distributions[]` | one, 2667.67 to 01-510-6420-0000 / none | L6 · `oracle_json._line` (one distribution per line with its own account) |

### `source_ids`

| Field | Example | Layer · component |
|---|---|---|
| `org_id`, `vendor_id`, `vendor_site_id`, `terms_id` | 204, 30116, 7101, 10008 | L3 · `map.py`, the IDs of the instance the reference data came from (L7 `refsync` from L9). Valid only there; another instance uses the business keys in `header` |

---

## 4. What is not on the screen

| Fact | Where to see it | Layer · component |
|---|---|---|
| Adapter B's context pack and prompt | `agent_decision` row with `node = 'decide'` (`prompt`, `raw_output`); the comparison is in `GET /api/documents/{id}/agents` → `runs[].outcome.decide` | L5 · `decide/context.py`, `decide/request.py` |
| The model's raw extraction answer and evidence boxes | ZIP: `extraction_runs.json`, `model_output/` | L3 · `extraction/extract.py` |
| Field evidence per version | `field_evidence` table; `invoice.json` | L3 · `pipeline/stages.py: _write_evidence` |
| The audit trail | `audit_event` table; `python -m aap.audit_check` | L8 · `audit.py` |
| The agent graph's checkpoints | `checkpoint*` tables (thread ID = document ID) | L4 · `agents/runner.py` |
