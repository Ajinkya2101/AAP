# Architecture

How the AAP application is built, as of December 2026.

## What it does

A clerk uploads a supplier invoice. The application reads it with an AI model, matches it to the
client's Oracle data, checks it, and decides the Oracle fields (supplier, terms, GL account, ...). A person
then approves or rejects it. Approved invoices are posted to Oracle. Every invoice also gets an
**Oracle-ready JSON**.

```mermaid
flowchart LR
    U(["Clerk uploads"]) --> P["Pipeline<br/>read · map · check"]
    P --> A["Agents<br/>route · lines · GL · adapter B"]
    A --> R(["Clerk reviews"])
    R -- approve --> O[("Oracle EBS<br/>(mock)")]
    A -.-> J["Oracle-ready JSON"]
```

## Layers

| Layer | Job | Code |
|---|---|---|
| L0 Shared | Invoice data model, settings, helpers | `schemas/`, `common/`, `config.py` |
| L1 Screens and API | Web pages and REST API | `api/` |
| L2 Jobs | Job queue, worker, document status | `worker/`, `pipeline/stages.py`, `pipeline/status.py` |
| L3 Pipeline | Read the file, normalise, map to Oracle values, validate | `ingest/`, `extraction/`, `normalize/`, `mapping/`, `validation/` |
| L4 Agents | Decide route, lines and GL accounts; open the review task | `agents/` |
| L5 Models | Talk to the AI model; build adapter B's input | `llm/`, `decide/`, `embed/` |
| L6 Outputs | Approve/reject, Oracle JSON, exports, submission | `submit/`, `pipeline/oracle_json.py`, `pipeline/export.py` |
| L7 Oracle adapter | The only code that reads or writes Oracle | `adapters/`, `refsync/` |
| L8 Storage | App database, file store, audit log | `db/`, `filestore.py`, `audit.py` |
| L9 Mock Oracle | A fake Oracle EBS in PostgreSQL | `ebs_mock/` |
| L10 Offline tools | Client data, evaluation, training | `clientdata/`, `eval/`, `finetune/`, `training/`, `tools/` |

## Containers

Started with `start_container.bat`.

| Container | Role |
|---|---|
| `api` | Web pages (`/ui`) and API (`/api`) on port 8080 |
| `worker` | Runs the pipeline and agents; the only one that calls the model |
| `vllm` | Serves the AI model (Qwen2.5-VL-7B) and adapter B |
| `postgres` | All databases and the job queue |
| `ebs-cm` | Part of the mock Oracle: runs the invoice import |
| `migrate` | One-off setup at start |

## Databases

| Database | Contents |
|---|---|
| `ebs_kk` | Mock Oracle filled with the client's data (live) |
| `aap_kk` | The application's own data (live) |
| `ebs`, `aap` | Same, with made-up data (empty now, archived) |

Sample rows: [DATABASE-SAMPLE-ROWS.md](DATABASE-SAMPLE-ROWS.md).

## The flow

**Pipeline (L3)**

| # | Step | Result |
|---|---|---|
| 1 | Intake | File stored, document created |
| 2 | Unpack | Email attachments split out |
| 3 | Parse | Page text and page images |
| 4 | Route | Each page marked "has usable text" or "image only" |
| 5 | Extract | **AI model** reads every printed value |
| 6 | Normalise | Dates, amounts, currency in standard form |
| 7 | Map | Printed values → Oracle values (supplier, site, terms, ...) |
| 8 | Validate | Rule checks (maths, tax ID, duplicates, bank details, ...) |

**Agents (L4)**

```mermaid
flowchart LR
    T[triage] -->|PO invoice| PO[find PO · pair lines · 3-way match]
    T -->|non-PO| K[keying]
    T -->|problem| F[finalize]
    K --> G[GL account] --> D[adapter B] --> F
    PO --> G
    F --> RV(["IN_REVIEW / ON_HOLD"])
```

- **triage**: picks the route from the validation results.
- **keying**: sets the lines the way the client's AP team keys them (usually one line for the whole amount).
- **GL account**: chooses from the supplier's past accounts.
- **adapter B**: a fine-tuned model writes the Oracle fields. Where it disagrees with the code, the invoice
  goes to review.
- **finalize**: creates the review task.

**After review (L6)**: approve → the invoice goes to Oracle's import → `CREATED` or `ORACLE_ERROR`.

## Where AI is used

| Step | Model |
|---|---|
| Reading the invoice | Qwen2.5-VL-7B |
| Choosing between candidates (mapping, GL) | Same model, limited to a list |
| Oracle fields | Adapter B (fine-tuned on the client's history) |
| Similar line texts | bge-m3 embeddings |

The model can only answer from options the code prepares. It never takes actions itself.

## Outputs

| Output | Where |
|---|---|
| Invoice screen | `/ui/documents/{id}`, explained in [SCREEN-OUTPUTS.md](SCREEN-OUTPUTS.md) |
| Oracle-ready JSON | `/api/documents/{id}/oracle.json` |
| CSV, JSON, ZIP downloads | Links on the invoice screen |
| Invoice in Oracle | After approval |

## Key settings (`.env`)

| Setting | Value | Meaning |
|---|---|---|
| `DECIDE_MODE` | `apply` | Adapter B's accounts are used |
| `LINE_KEYING` | `summary` | Lines keyed as AP keys them |
| `TERMS_SOURCE` | `site_default` | Terms from the supplier site |
| `GL_SEGMENT_COUNT` | 8 | Client's account format |
