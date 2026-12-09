# AAP Module: System Architecture (as built)

| Item | Value |
|---|---|
| State described | The code on `main` and the running configuration, 2026-12-08 |
| Readers | Engineers who run, change or review the application; technical stakeholders on the client side |
| Companion documents | [FILE-BY-FILE-WORKED-EXAMPLES.md](FILE-BY-FILE-WORKED-EXAMPLES.md) (every file, with an example) · [OUTPUT-SCREEN-PROVENANCE.md](OUTPUT-SCREEN-PROVENANCE.md) (where each value on the invoice screen comes from) · [DATABASE-SAMPLE-ROWS.md](DATABASE-SAMPLE-ROWS.md) (first 5 rows of every table) |

[ARCHITECTURE.md](ARCHITECTURE.md) is the design draft from 2026-09-25. Several of its choices were changed
in the build: a server-rendered UI instead of React, no mailbox, a fine-tuned model writing the Oracle
fields, and a client replica of Oracle EBS instead of a test instance. This document describes what is
built. Where the two documents differ, this one describes the code.

---

## 1. What the application does

An AP clerk uploads a supplier invoice (PDF, image, spreadsheet, or an email file with attachments). The
application then:

1. reads it with a vision-language model;
2. maps what it read to the client's Oracle master data (supplier, site, terms, operating unit, accounts);
3. checks it with code-only rules;
4. lets a set of agents decide the route (PO or non-PO), key the lines as the client's AP team keys them,
   and choose GL accounts. A fine-tuned model ("adapter B") writes the Oracle fields, and code checks them;
5. puts it in front of a person with the reasons;
6. produces the **Oracle-ready JSON**, one document per invoice, and on approval posts the invoice through
   the Payables Open Interface of the (mock) Oracle EBS.

Every invoice ends with a person. Nothing is posted automatically and no email is sent.

```mermaid
flowchart LR
    clerk(["AP clerk"]) -- upload --> ui["UI / API"]
    ui --> pipe["Pipeline<br/>stages 1-8"]
    pipe --> agents["Agent graph<br/>triage · keying · GL · adapter B"]
    agents --> review(["Review<br/>in the UI"])
    review -- approve --> submit["Submit<br/>(Open Interface)"]
    submit --> ebs[("Oracle EBS<br/>(mock, client replica)")]
    agents -.-> json["Oracle-ready JSON<br/>/api/documents/{id}/oracle.json"]
    review -.-> json
    pipe <-. reference data .-> ebs
    pipe <--> llm["vLLM: Qwen2.5-VL-7B<br/>+ adapter B (LoRA)"]
    agents <--> llm
```

---

## 2. Layers

The code is organised in ten layers. The other documents use these names (for example "L4 Agents").

| Layer | What it is responsible for | Packages and files |
|---|---|---|
| **L0 Shared** | The invoice data model (every value with its provenance), settings, text and account helpers | `schemas/`, `common/`, `config.py`, `logging.py` |
| **L1 Presentation** | The browser UI and the JSON API. Adds jobs; never calls the model or Oracle itself | `api/main.py`, `api/ui.py`, `api/templates/` |
| **L2 Orchestration** | The job queue, the worker, the stage runner, the document status model, periodic jobs | `worker/`, `pipeline/stages.py`, `pipeline/status.py` |
| **L3 Pipeline** | Stages 1-8: intake, unpack, parse, route, extract, normalize, map, validate | `ingest/`, `extraction/`, `normalize/`, `mapping/`, `validation/` |
| **L4 Agents** | The LangGraph graph after validation: route, PO matching, line keying, GL coding, adapter B, review task | `agents/` |
| **L5 Models** | The one call interface to the language model (vLLM or the stub), adapter B's request, embeddings | `llm/`, `decide/context.py`, `decide/history.py`, `decide/request.py`, `decide/schema.py`, `embed/` |
| **L6 Decisions and outputs** | Approve, reject, correct; the Oracle-ready JSON; exports; APLOAD file; submission | `submit/`, `pipeline/oracle_json.py`, `pipeline/export.py`, `pipeline/delete.py` |
| **L7 ERP adapter** | The only code that knows Oracle tables. Reads reference data and live facts; writes the interface | `adapters/`, `refsync/` |
| **L8 Data** | The application database, the file store, the audit log | `db/`, `filestore.py`, `audit.py`, `audit_check.py` |
| **L9 Mock Oracle EBS** | A simulated Oracle EBS R12 in PostgreSQL: schema, seed, open-interface import, concurrent manager, client replica loader | `ebs_mock/` |
| **L10 Offline tooling** | Client data checks, gold sets, eval harness, training datasets, the training project, the invoice generator | `clientdata/`, `eval/`, `finetune/`, `decide/synth.py`, `decide/curve.py`, `decide/evaluate.py`, `training/`, `tools/` |

Dependency direction: L1 → L2 → L3/L4 → L5/L6 → L7 → L9, and everything uses L0 and L8. L9 is a
*simulated external system*. The application reaches it only through L7 and the database roles in §5.3.
L10 runs from the command line and never during an upload.

---

## 3. Runtime: containers

`start_container.bat` is the only startup script. It reads `.env`, detects the GPU, builds the images,
starts the stack, waits for vLLM, and adds `docker-compose.lora.yml` when both adapter slots
(`training/adapters/read`, `training/adapters/decide`) hold an adapter.

```mermaid
flowchart TB
    subgraph host["Windows 11 laptop · Docker Desktop (WSL2) · RTX 5090"]
        browser["Browser<br/>http://localhost:8080/ui"]
        subgraph def["compose network: default"]
            api["api<br/>FastAPI + Jinja/HTMX UI<br/>:8080"]
            worker["worker<br/>Procrastinate queues:<br/>ingest · llm · agents · erp · periodic"]
            ebscm["ebs-cm<br/>mock concurrent manager<br/>(runs APXIIMPT)"]
            pg[("postgres 16 + pgvector<br/>aap_kk · ebs_kk (live)<br/>aap · ebs (synthetic, empty)")]
            migrate["migrate (one-shot)<br/>EBS DDL/seed · Alembic ·<br/>queue · checkpoints"]
        end
        subgraph llmnet["compose network: llm (internal, no internet)"]
            vllm["vllm<br/>Qwen2.5-VL-7B FP8<br/>+ LoRA: kk-read, kk-decide<br/>host port 8100"]
        end
        vols[("volumes: pgdata · filestore · models · hf-cache")]
    end
    browser --> api
    api --> pg
    worker --> pg
    worker --> vllm
    ebscm --> pg
    migrate --> pg
    api -.-> vols
    worker -.-> vols
    vllm -.-> vols
```

| Service | Command | Role |
|---|---|---|
| `postgres` | `pgvector/pgvector:pg16` | All databases, all roles (`docker/postgres/init/`), the job queue, agent checkpoints |
| `migrate` | `python -m aap.db.migrate` | One-shot: EBS DDL and seed if empty, Alembic upgrade, Procrastinate schema, checkpoint tables, default value maps, first reference sync |
| `api` | `uvicorn aap.api.main:app` | UI at `/ui`, JSON API at `/api`, Swagger at `/docs`, health at `/health` |
| `worker` | `python -m aap.worker` | One Procrastinate worker per queue (§6); the only container that calls vLLM |
| `ebs-cm` | `python -m aap.ebs_mock.concurrent_manager` | Part of the *simulated* Oracle: picks up `FND_CONCURRENT_REQUESTS` and runs the mock Payables Open Interface Import |
| `vllm` | `aap-vllm:dev` (profile `gpu`) | vLLM 0.10.1.1 with the sm_120 patch; serves `qwen2.5-vl-7b` and, with `docker-compose.lora.yml`, the adapters `qwen2.5-vl-7b-kk-read` (A) and `qwen2.5-vl-7b-kk-decide` (B) |
| `model-fetch`, `embed-fetch` | one-shot | Download model weights into `models` on first start (offline afterwards) |
| `train` | `aap-train:dev` (profile `train`) | Fine-tuning only, through `train.bat`; stops vLLM while it uses the GPU |
| `vllm-text` | profile `gpu2` | Optional second text model (Qwen3-8B) for choices; not used in the current setup |

The `llm` network is `internal: true`. The model server has no route to the internet, and only the
worker can reach it.

---

## 4. The invoice data model (L0)

Every value travels with where it came from (`schemas/fields.py`, `Field[T]`):

| Property | Meaning | Example (the running example invoice) |
|---|---|---|
| `value` | What the next step uses | `2026-09-13` |
| `source_value` | As printed | `September 13, 2026` |
| `page`, `bbox` | Where on the page | `1`, `[225.32, 34.55, 269.95, 41.03]` |
| `method` | How it was obtained: `extracted`, `normalized`, `value_map`, `exact`, `fuzzy`, `fuzzy_llm`, `derived`, `default`, `user`, ... | `normalized` |
| `flags` | Why it may need a look: `unverified_image_only`, `check_map`, `no_map`, `two_date_formats`, ... | `["unverified_image_only"]` |
| `confidence`, `note` | Optional score and explanation | note `matched on tax ID` |

Three shapes of the invoice:

```mermaid
flowchart LR
    ex["ExtractedInvoice<br/>(the JSON the model fills,<br/>strings as printed)"] --> src["SourceInvoice<br/>Field[str] per value<br/>stage 5"]
    src -- "normalize (stage 6)" --> can1["CanonicalInvoice<br/>ISO dates, Decimal, ISO currency"]
    can1 -- "map (stage 7)" --> can2["CanonicalInvoice<br/>+ vendor_id, site, OU,<br/>terms, payment, lines"]
    can2 -- "agents + approval" --> can3["CanonicalInvoice<br/>kind = approved<br/>(PO lines, GL accounts)"]
    can3 -- "build_payload" --> pay["InterfacePayload<br/>AP_INVOICES_INTERFACE<br/>+ lines"]
    pay --> oj["Oracle-ready JSON"]
    pay --> oi["Open Interface rows"]
```

A stored result is never changed. Each change adds a new `invoice_version` (`normalized`, `mapped`,
`user`, `approved`) or a new `extraction_run` (a clerk's correction is a run with backend `user`).

---

## 5. Data (L8, L9)

### 5.1 Databases

All databases are in the one `postgres` container. They are separate databases, not schemas, so
application SQL cannot join into Oracle tables by mistake.

| Database | What it is | State on 2026-12-08 |
|---|---|---|
| `ebs_kk` | **Mock Oracle EBS, client replica.** The EBS R12 schema (`ap`, `po`, `gl`, `fnd`, `hr`, `hz`, `iby`, `zx`, `inv`, `apps` views) filled from the client's extracts | **Live.** 16 suppliers, 20 sites, 494 keyed invoices, 140 code combinations. No POs, items or bank accounts (non-PO scope) |
| `aap_kk` | **The application database** for the replica: documents, versions, agent runs, review tasks, reference copy, GL history, eval, audit, job queue, checkpoints | **Live** |
| `ebs`, `aap` | The same two, filled with generated data (seed 42, generated invoices) | Empty. Archived on 2026-12-08 as `AAP-Module-archive/2026-12-08-synthetic/databases/*.dump` |

The application uses the databases named by the DSNs in `.env` (`AAP_DSN`, `EBS_RO_DSN`, `EBS_INTF_DSN`, ...).
The first 5 rows of every table are in [DATABASE-SAMPLE-ROWS.md](DATABASE-SAMPLE-ROWS.md) (synthetic data,
safe to share). The client replica's rows are in `client-data/DATABASE-SAMPLE-ROWS-CLIENT-REPLICA.md`,
which is git-ignored and never committed.

### 5.2 Application tables (`db/models.py`)

```mermaid
erDiagram
    DOCUMENT ||--o{ PAGE : has
    DOCUMENT ||--o{ EXTRACTION_RUN : "read by model / corrected by clerk"
    DOCUMENT ||--o{ INVOICE_VERSION : "normalized, mapped, user, approved"
    INVOICE_VERSION ||--o{ FIELD_EVIDENCE : "value, as printed, method, flags"
    INVOICE_VERSION ||--o{ VALIDATION_RESULT : "rule results per run"
    INVOICE_VERSION ||--o{ SUBMISSION : "posted as"
    DOCUMENT ||--o{ DOCUMENT_STATUS_HISTORY : has
    DOCUMENT ||--o{ AGENT_RUN : has
    AGENT_RUN ||--o{ AGENT_DECISION : "one row per node"
    DOCUMENT ||--o{ REVIEW_TASK : "reasons + suggested action"
    DOCUMENT ||--o{ HOLD : "proposed / active / released"
    DOCUMENT ||--o{ AUDIT_EVENT : "insert-only"
    EVAL_RUN ||--o{ EVAL_RESULT : has
```

| Group | Tables |
|---|---|
| Documents | `document`, `page`, `extraction_run`, `invoice_version`, `field_evidence`, `validation_result`, `document_status_history`, `submission`, `email_message`, `email_attachment` |
| Agents | `agent_run` (its `outcome` JSON holds pairs, GL lines, keyed lines and adapter B's answer), `agent_decision`, `review_task`, `hold` |
| Reference copy of Oracle | `ref_supplier`, `ref_supplier_site`, `ref_supplier_bank`, `ref_terms`, `ref_payment_method`, `ref_distribution_set`, `ref_lookup`, `ref_currency`, `ref_operating_unit`, `ref_ccid`, `ref_category`, `ref_uom`, `ref_tax_rate`, `ref_tolerance`, `ref_gl_period`, `ref_sync_run` |
| Mapping | `value_map`, `value_map_proposal` (store → cost center rows are `value_map` with `map_type = location`) |
| GL history | `gl_history_line`: every keyed distribution per supplier and site, with a bge-m3 `vector(1024)` embedding |
| Eval | `eval_run`, `eval_result` |
| Audit | `audit_event`: the application role can insert, not update or delete |
| Libraries | `procrastinate_*` (job queue), `checkpoint*` (LangGraph state per document) |

Schema changes are Alembic revisions `0001`-`0006` in `db/migrations/versions/`.

### 5.3 Database roles

| Role | Database | Can do |
|---|---|---|
| `aap_app` | `aap_kk` | The application's reads and writes; `audit_event` insert only |
| `aap_owner` | `aap_kk` | Migrations |
| `apps_ro` | `ebs_kk` | `SELECT` on the `apps` views: reference data, PO and receipt facts, history |
| `apps_intf` | `ebs_kk` | `INSERT` into `AP_INVOICES_INTERFACE` / `AP_INVOICE_LINES_INTERFACE`, submit the import, the hold API. No base tables |
| `ebs_owner` | `ebs_kk` | The mock's own programs (seed, import). Not used by the application |

### 5.4 File store

`filestore.py` writes to the `filestore` volume (`/data/filestore`): `originals/<sha[:2]>/<sha256>` (each
received file once, by content hash), `pages/<document id>/<n>.png` (200 DPI page images), and `truth/`
(ground truth of generated invoices, used by the stub model and the eval only).

---

## 6. Orchestration (L2)

One job is one stage for one document. A job carries only `(stage, document_id)`. Everything else is
read from the database, so a job can be retried or run again at any time.

| Queue | Concurrency | Stages and jobs |
|---|---|---|
| `ingest` | 8 | parse, route, normalize, validate (CPU) |
| `llm` | 4 | extract, map (call the model) |
| `agents` | 4 | agents (the whole graph) |
| `erp` | 2 | submit; result (polled with a 5 s delay, never a sleep) |
| `periodic` | 1 | `requeue_stalled` (every minute), `recheck_holds` and `embed_backfill` (every 5 minutes), nightly reference sync (02:00) |

Every stage locks the document row, checks it is in the expected status (`_expect`), does its work,
writes new rows, moves the status, commits, and only then queues the next stage. A second delivery of
the same job is a no-op (`StageSkipped`). Retries: 4 attempts (waits of 10, 30 and 90 s), then `FAILED`,
or `ORACLE_ERROR` for the ERP stages.

### Document statuses

```mermaid
stateDiagram-v2
    [*] --> RECEIVED : upload (intake)
    RECEIVED --> UNPACKED : email file (attachments become documents)
    RECEIVED --> PARSED
    PARSED --> ROUTED
    ROUTED --> EXTRACTED : model read the pages
    EXTRACTED --> NORMALIZED
    NORMALIZED --> MAPPED
    MAPPED --> VALIDATED
    VALIDATED --> AGENTS_RUNNING
    AGENTS_RUNNING --> IN_REVIEW
    AGENTS_RUNNING --> ON_HOLD : quantity / price variance (PO)
    IN_REVIEW --> EXTRACTED : clerk corrects what was read
    IN_REVIEW --> APPROVED
    IN_REVIEW --> REJECTED
    ON_HOLD --> APPROVED
    APPROVED --> SUBMITTED : stage 10
    SUBMITTED --> CREATED : Oracle created it
    SUBMITTED --> ORACLE_ERROR : rejected / unreachable
    ORACLE_ERROR --> APPROVED
    CREATED --> [*]
    REJECTED --> [*]
```

Measured on the running example (an image-only PDF, adapter B on): intake → `EXTRACTED` 0.4 s of parsing
and routing plus 25.8 s of model reading; normalize, map and validate together 0.05 s; the agent graph
3.6 s.

---

## 7. Pipeline stages (L3)

| # | Stage | Module | Input → output | Model? |
|---|---|---|---|---|
| 1 | Intake | `ingest/intake.py`, `ingest/filetypes.py` | Bytes → `document` row (SHA-256, real file type from content, stored original). A repeated file is not processed twice | No |
| 2 | Unpack | `ingest/unpack.py`, `ingest/emailparse.py` | `.eml` / `.msg` → one child document per invoice attachment; auto-replies → `NOT_INVOICE`; unknown sender flagged | No |
| 3 | Parse | `ingest/parse/` | File → `page` rows: text layer, words with boxes, tables, 200 DPI PNG | No |
| 4 | Route | `ingest/route.py` | Text-layer quality score per page → `text_and_image`, `image_only` or `text_only` | No |
| 5 | Extract | `extraction/extract.py`, `extraction/prompts/v5/`, `extraction/source_check.py` | Page images + text → `ExtractedInvoice` (JSON constrained by a schema) → `SourceInvoice`; each value searched for on the page | **Yes**: Qwen2.5-VL-7B (`EXTRACT_MODEL`) |
| 6 | Normalize | `normalize/` | Strings → ISO dates, `Decimal` amounts, ISO currency, country hint, credit-memo sign; `invoice_version` kind `normalized` | No |
| 7 | Map | `mapping/map.py` (+ `choose.py`, `reference.py`, `locations.py`) | Printed values → Oracle values: supplier, site, OU, currency, terms, payment method, pay group, terms date, GL date, tax and freight lines, store → cost center; kind `mapped` | Only to choose among candidates found by code (enum schema) |
| 8 | Validate | `validation/engine.py`, `validation/rules/r01-r14` | Rules C1-C13, V-* → `validation_result` rows (pass, warning, fail, skip) | No |

Mapping works in three steps for every value. First, an exact match through a value map or the
reference copy. Then fuzzy candidates (RapidFuzz). If still unclear, the model picks one of the
candidates or "none". It can never type a value of its own: the schema is an `enum` of candidate IDs.

---

## 8. Agent graph (L4)

`agents/graph.py`, version 5. One run per document (thread ID = document ID), state checkpointed in
PostgreSQL after every node. Every node writes an `agent_decision` row and an audit event.

```mermaid
flowchart TD
    S((start)) --> triage
    triage -- "review<br/>(bank change, duplicate,<br/>inactive supplier, maths, data)" --> finalize
    triage -- "po" --> find_po
    triage -- "non_po" --> keying
    find_po -- "PO found" --> pair_lines
    find_po -- "no PO" --> finalize
    pair_lines -- "pairs" --> three_way
    pair_lines -- "none" --> finalize
    three_way -- "variance" --> hold --> finalize
    three_way -- "ok" --> gl_code
    keying --> gl_code
    gl_code --> decide
    decide --> finalize
    finalize --> E((IN_REVIEW / ON_HOLD))
```

| Node | Does | Writes to state |
|---|---|---|
| `triage` | Reads the latest validation results. In this order: bank change or unknown sender, duplicate, inactive supplier, PO not open, invoice maths, other failures → `review`; otherwise `po` (printed PO, or supplier requires POs) or `non_po` | `route`, `reasons`, `notes`, `suggested_action` |
| `find_po`, `pair_lines`, `three_way`, `hold` | PO path: find the PO (printed or searched), pair invoice lines with PO lines (score matrix + Hungarian assignment; the model only breaks ties), compare quantity and price with receipts read live, propose `QTY REC` / `PRICE` holds | `po_refs`, `pairs`, `variances` |
| `keying` | With `LINE_KEYING=summary`: the lines as this supplier's AP clerk keys them, learnt from its last 20 keyed invoices before the invoice date. Usually one `ITEM` line for the whole amount | `keyed` |
| `gl_code` | Per line: PO distribution account; else exact history of the text; else similar history (bge-m3 vectors) when all top hits agree; else the model chooses among past accounts. A keyed line takes the supplier's most used account. The printed store's cost center replaces the cost-center segment. Every account is checked live (`ccid_valid`) | `gl_lines` |
| `decide` | With `DECIDE_MODE` `shadow` or `apply`: adapter B writes the Oracle fields from the printed values and a context pack (§9.2). `apply` uses its line accounts; any disagreement with the code goes to review | `decide`, more `reasons` (`GL_REVIEW`, `MODEL_DIFFERS`) |
| `finalize` | Closes earlier tasks, releases holds that no longer apply, writes one `review_task` (reasons, summary, suggested action), sets `IN_REVIEW` or `ON_HOLD`, stores the run's `outcome` | `outcome` |

---

## 9. Models (L5)

### 9.1 Where a model is used

| Decision point | Model served as | Input → output | Guard rails |
|---|---|---|---|
| Read the invoice (stage 5) | `qwen2.5-vl-7b` (base). Adapter A slot `qwen2.5-vl-7b-kk-read` exists but is not selected | Page images + text layer → every printed value as a string | Schema-constrained JSON; prompt v5 says "copy, never compute"; source check C12; a second look at tax rows when they do not add up |
| Choose a candidate (stage 7, PO line pairing, GL) | `qwen2.5-vl-7b` (`CHOICE_MODEL`) | Question + candidates → one candidate ID or `none` | `enum` schema of candidate IDs; every choice recorded; a model choice always goes to review |
| Write the Oracle fields (`decide`) | `qwen2.5-vl-7b-kk-decide` (**adapter B**, LoRA rank 32) | Printed values + context pack → invoice type, terms, payment method, pay group, liability account, account or distribution set per line, and the basis of each | Each field is an `enum` of this invoice's candidates only; code compares with its own values; disagreements → review |
| Similar line texts (GL) | bge-m3, ONNX on the CPU | Line text → 1024-d vector (pgvector HNSW) | Falls back to RapidFuzz while embeddings are missing |

`llm/client.py` is the only call interface. It sends `messages` and a `response_format` JSON schema and
never tool definitions (rule R-01), then validates the answer again. Temperature 0. `LLM_BACKEND=stub`
replaces the model with `llm/stub.py` (ground truth or first candidate), so everything runs without a GPU.

### 9.2 Adapter B's request

`decide/request.py` builds one request from two parts:

- **Printed values** (`printed_from_invoice`): what stage 5 read (number, dates, total, tax, terms as
  printed, store, line texts and amounts), or the keyed lines when `LINE_KEYING=summary`.
- **Context pack** (`decide/context.py`, version `kk/1`): the supplier site's defaults, the accounts and
  distribution sets used before the invoice's GL date (top 15 by amount, with share and typical texts),
  the last 5 keyed invoices, the instance's lists, and store-table rows matching the printed store.
  **As-of rule:** only history dated strictly before the invoice, and never the invoice itself.

The same function builds production requests and training examples (`finetune/chat.py decide`), so the
model is trained on exactly what it is sent. Results (2026-12-03, test split): 81.7 % of invoices fully
right, 82.4 % of lines, header fields 100 %. Rules and site defaults alone give 62.4 %.

---

## 10. Outputs (L6)

| Output | Where | Built by | What it is |
|---|---|---|---|
| Invoice screen | `GET /ui/documents/{id}` | `api/ui.py` + `templates/document.html` | The PDF beside the review panel. Every element is traced in [OUTPUT-SCREEN-PROVENANCE.md](OUTPUT-SCREEN-PROVENANCE.md) |
| **Oracle-ready JSON** | `GET /api/documents/{id}/oracle.json`, schema `GET /api/schemas/oracle-invoice.json` | `pipeline/oracle_json.py` | `meta`, `status` (state, postable, missing, issues), `header` and `lines` by business key, `source_ids`. Built from the same `InterfacePayload` the adapter posts, so the two cannot differ. See [ORACLE-JSON.md](ORACLE-JSON.md) |
| Invoice JSON | `GET /api/documents/{id}/invoice.json` | `pipeline/export.py` | The newest invoice version with every field's provenance |
| Invoice CSV, ZIP | `.../invoice.csv`, `.../export.zip`, `GET /api/export.zip` | `pipeline/export.py` | One row per line in a fixed layout; the ZIP adds the Oracle JSON, validation runs, extraction runs and raw model output |
| APLOAD file | `GET /api/documents/{id}/apload`, `python -m aap.submit.apload` | `submit/apload.py` | The client's pipe-delimited AP interface format (H and L rows) |
| Oracle invoice | `AP_INVOICES_ALL` in `ebs_kk` | `submit/submit.py` → `adapters/ebs_mock.py` → `ebs_mock/import_program.py` | After approval: interface rows (idempotency key in `ATTRIBUTE15`), the import runs, then `CREATED` or `ORACLE_ERROR` with the reject codes |

---

## 11. Review, approval and submission (L6, L7, L9)

```mermaid
sequenceDiagram
    actor Clerk
    participant UI as api (UI)
    participant DB as aap_kk
    participant W as worker (erp queue)
    participant AD as adapter (apps_intf)
    participant EBS as ebs_kk + ebs-cm
    Clerk->>UI: Approve (optional per-line PO / account changes)
    UI->>DB: approved_invoice(): latest version + agents' pairs, GL lines, keyed lines
    UI->>DB: new invoice_version kind=approved, learn_gl, value-map proposals, status APPROVED
    UI->>W: enqueue submit
    W->>AD: build_payload(approved version)
    AD->>EBS: INSERT AP_INVOICES_INTERFACE (+ lines), ATTRIBUTE15 = document_id:version
    AD->>EBS: fnd_request_submit_request('APXIIMPT')
    W->>DB: status SUBMITTED, enqueue result (+5 s)
    EBS->>EBS: concurrent manager runs the import: validate, create AP_INVOICES_ALL, holds
    W->>AD: poll the request
    AD-->>W: created (invoice id) or rejected (codes)
    W->>DB: CREATED or ORACLE_ERROR + review task
```

Corrections of what was read (the "Correct what was read from the invoice" form) add an
`extraction_run` with backend `user`. The document goes back to `EXTRACTED`, and stages 6-8 and the
agents run again. The model run and the user run together are a training label (`finetune/export.py`).

---

## 12. Offline paths (L10)

These run from the command line and feed the live stack through files, the replica databases and the
model adapters.

```mermaid
flowchart LR
    del["Client delivery<br/>client-data/kk/*<br/>(extracts + PDFs)"] --> chk["clientdata.check<br/>report + manifest"]
    chk --> rep["clientdata.replica<br/>→ ebs_kk, aap_kk"]
    del --> gold["clientdata.goldset<br/>test / dev / train split"]
    del --> ds["finetune.chat decide<br/>(+ decide.synth copies)"]
    gold --> ds
    ds --> pdf["tools.invoicegen.keyed<br/>invoice PDFs in supplier layouts"]
    ds --> tr["training/ (train.bat)<br/>QLoRA, HPO sweeps"]
    tr --> pkg["aap_train.package<br/>→ training/adapters/decide"]
    pkg --> vllm["vLLM serves<br/>qwen2.5-vl-7b-kk-decide"]
    gold --> ev["aap.eval --system s0|s1|s2<br/>decide.evaluate · decide.curve"]
    vllm --> ev
```

Client data stays outside git: `client-data/`, `test-data-kk/` and `training/chat-data` holding client
examples are all ignored. The repository is public.

---

## 13. Configuration that shapes behaviour

Values as running on 2026-12-08 (`.env`). Defaults are in `config.py`.

| Setting | Running value | Effect |
|---|---|---|
| `AAP_DSN`, `EBS_RO_DSN`, `EBS_INTF_DSN` | `.../aap_kk`, `.../ebs_kk` | The client replica |
| `LLM_BACKEND` | `vllm` (set by `start_container.bat` when a GPU is found; `stub` otherwise) | Real model or stub |
| `EXTRACT_MODEL` | `qwen2.5-vl-7b` | Base model reads the invoices (adapter A not in use) |
| `DECIDE_MODE`, `DECIDE_MODEL` | `apply`, `qwen2.5-vl-7b-kk-decide` | Adapter B writes the line accounts; disagreements → review (`off` = code only, `shadow` = notes only) |
| `LINE_KEYING` | `summary` | Non-PO invoices keyed as AP keys them (usually one ITEM line) |
| `TERMS_SOURCE` | `site_default` | Payment terms from the supplier site, as the client's AP keys them |
| `PO_NOT_FOUND` | `reference` | A printed PO number that is not a PO is the buyer's reference, not a failure |
| `BANK_NOT_ON_FILE` | `warn` | Printed bank details with no account on file is a warning (bank accounts not delivered) |
| `GL_SEGMENT_*` | 8 segments, `.`, company 1, cost center 3, natural account 4 | The client's chart of accounts layout |
| `GL_DATE_POLICY`, `TERMS_DATE_BASIS` | `invoice_date`, `Invoice` | GL date and terms date rules |
| `GL_EXACT_AUTO`, `GL_EXACT_MIN`, `GL_SIM_AUTO` | 0.90, 3, 0.90 | When a GL account is taken without review |
| `INSTANCE_MAP_FILE` | unset | Target instance uses the same values; set it to translate the JSON |

---

## 14. Rules the code enforces

| Rule | Meaning | Where |
|---|---|---|
| R-01 | The model has no tools | `llm/client.py` sends no tool definitions; agent tools are plain Python functions |
| R-02 | Model output is JSON that matches a schema | vLLM structured output; choices and adapter B fields are `enum`s of candidates |
| R-03 | Every value has its source | `Field[T]`, `field_evidence`, source check C12 |
| R-04 | Each stage stores its result before the next starts | `pipeline/stages.py`: one transaction per stage |
| R-05 | Stored results are never changed | New `invoice_version` / `extraction_run` rows; `audit_event` insert-only |
| R-06 | Only the adapter knows Oracle | `adapters/`; separate database and roles |
| R-07 | Submission is idempotent | Key `<document_id>:<version>` unique on `submission`, stored in `ATTRIBUTE15` |
| — | Money is `Decimal`, never `float` | `normalize/amounts.py` |
| — | A person approves every invoice | `agents/nodes/finalize.py` always opens a review task |

---

## 15. Other documents

| Topic | Document |
|---|---|
| Stage-by-stage behaviour in depth | [HOW-IT-WORKS.md](HOW-IT-WORKS.md) (2026-11; before keying and adapter B) |
| Agent layer, step by step | [AGENT-LAYER.md](AGENT-LAYER.md) |
| Oracle-ready JSON fields and open points | [ORACLE-JSON.md](ORACLE-JSON.md), [oracle-invoice.schema.json](oracle-invoice.schema.json) |
| Adapter B plan and results | [PLAN-MODEL-JSON.md](PLAN-MODEL-JSON.md), [PLAN-TRAINING-PIPELINE.md](PLAN-TRAINING-PIPELINE.md), [../training/README.md](../training/README.md) |
| Demo script | [DEMO.md](DEMO.md) |
| Original design (superseded where it differs) | [ARCHITECTURE.md](ARCHITECTURE.md), [TECH-STACK.md](TECH-STACK.md) |
