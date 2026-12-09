# Demo: invoice to Oracle-ready JSON on the client's data

For Siva and the client team. About 15 minutes live, then questions. Everything runs on one laptop: the
application, a copy of the client's Oracle reference data (the "replica"), and the AI model with its
fine-tuned adapter. No client data leaves the machine.

## What it shows

1. An invoice PDF goes in; the application reads it, maps it to the client's supplier, site, terms and
   accounts, checks it, and produces the Oracle-ready JSON.
2. **Adapter B**, the model fine-tuned on the client's keyed invoices, fills in the Oracle fields (GL account
   per line, invoice type, terms, payment method, pay group, liability account) the way the client's AP
   team keys them.
3. What it is not sure about goes to a person, with the reason: a changed bank account, invoice maths that
   do not add up, the model disagreeing with the rules.

## Before the demo (15 minutes ahead)

1. The laptop on **AC power** (on battery the GPU runs at a quarter of its power), Windows power mode
   "Best performance", other GPU applications closed.
2. Start the stack and check it:
   ```powershell
   .\start_container.bat --no-build   # 3-5 minutes: databases, application, model with both adapters
   .\start_container.bat status        # Data: client replica · Adapter B DECIDE_MODE=apply · three models listed
   ```
3. Open http://localhost:8080 in the browser. The record list should be empty or hold only earlier demo
   invoices (delete those on their page).
4. Have the demo invoices in one local folder (git-ignored, not in this repository): the test-split
   invoices chosen below, none of which the adapter was trained on.
5. Process one invoice once as a warm-up (the first request after a start loads the model's caches).

## The flow

| Step | Do | Say |
|---|---|---|
| 1 | Upload a test invoice on the dashboard | Upload or a mailbox would feed the same pipeline; for the pilot it is upload. |
| 2 | Watch the status move: received, parsed, extracted, mapped, validated | One invoice takes 15-30 seconds on this laptop. |
| 3 | Open the record: the PDF on the left, the panel on the right | Every value shows what was printed and how it was resolved (method column). |
| 4 | **Invoice** table | Supplier and site matched to the client's master data; terms from the supplier site, as AP keys them. |
| 4b | **Agent decisions**: the `keying` row | The Oracle invoice gets one line for the whole amount, as AP keys this supplier; the printed lines stay on the record. |
| 5 | **Agent decisions**: the `decide` row, model `qwen2.5-vl-7b-kk-decide` | Adapter B: the Oracle fields from the printed invoice plus this supplier's history before the invoice date. |
| 6 | Open `/api/documents/<id>/oracle.json` | The JSON per invoice, shaped like the Oracle interface, with review status and reasons. |
| 7 | Upload the invoice with the bank-change notice | A bank-change request goes to review with "confirm by phone on a number on file": the classic fraud. |
| 8 | Upload an invoice that goes to review for maths or a model disagreement | The reviewer sees the reason, corrects or approves; corrections become training data. |

## Results

Measured on invoices the adapter never saw (the test split: the most recent invoices and one supplier held
out entirely). Real and generated invoices are reported apart.

**Adapter B, the Oracle fields** (scored by the application from the keyed printed values, 2026-12-03):

| | Invoices fully right | Lines right |
|---|---|---|
| Rules and supplier defaults only (floor) | 62.4 % | 74.7 % |
| Base model without the adapter (dev) | 21.2 % | 27.1 % |
| **Adapter B** | **81.7 %** | **82.4 %** |

Header fields (invoice type, terms, payment method, pay group, liability account): 100 % on test.

**More data still helps.** Trained on 500, 1,000 and 2,000 examples, the adapter got 78.8 %, 80.8 % and
86.5 % of the dev invoices fully right: still rising, so the 12 months of history asked for would improve it.

**The whole pipeline** (reading the PDF, mapping, checks, keying, GL coding, adapter B), on the 92 test
invoices rendered in the suppliers' layouts. The 17 real test invoices come in multi-invoice PDFs, which the
scoring cannot split yet. The Oracle invoice is keyed the way AP keys it: one line for the whole amount,
with tax on its own line only for a supplier keyed that way.

| | Adapter B off | Adapter B on |
|---|---|---|
| Header fields read right | 97.8 % | 97.8 % |
| Invoice amount on the right account (full account / natural account) | 81.0 % / 88.6 % | 80.9 % / 87.8 % |
| Invoices with all their amount on the right account | 66.3 % | 66.3 % |
| Lines coded with no one checking | 70.5 % | 42.1 % |
| ... and right (full account / natural account) | 84.8 % / 100 % | 94.9 % / 100 % |

The natural account is always right on the lines that go through unchecked. What goes wrong is the store
(cost center), when the store printed on the invoice is read or matched wrongly. Adapter B catches most of
those: where it disagrees with the code, the line goes to a person. Before the invoices were keyed like AP,
only 3 % of the amount landed on the right account.

No invoice is "ready to post" yet. 51 of the 92 have invoice maths that does not add up, almost always a
printed line read wrongly; the total is right on all 92. The clean ones are held back by the currency: the
invoice prints "$", and the code does not yet take USD from the supplier site.

## Open points (say them)

- **Oracle setup (Vikram).** Which values the JSON carries in the target instance, the 8 account segments
  and their meanings, payment methods in use, how tax and freight are keyed, the push method, a test import
  of 10-20 JSONs (B-0 to B-10).
- **Keying like AP (to confirm with Vikram, B-7).** One line for the whole amount, learnt from each
  supplier's keyed invoices (`LINE_KEYING=summary`). A supplier keyed with tax on its own line keeps it
  there. The printed lines stay on the document for the review screen.
- **Two provisional settings** for data the client has not sent: a printed PO number that is not a PO in
  Oracle is treated as the buyer's reference (the scope is non-PO invoices), and a printed bank account is a
  warning while no supplier bank accounts are on file. A bank-change notice still stops the invoice.
- **Reading image-only pages.** The extraction model is not fine-tuned on the client's invoices (no real
  pages to train on that are not also the test); most review cases on generated invoices are reading
  errors in quantity and price columns.
- **Same file, several reads at once.** Read one at a time, the model gives the same answer every time; when
  several invoices are read at once (the worker reads up to 4), the same page can come out differently
  (measured 2026-11-12, E1). Not fixed yet: either one at a time (slower), or accepted with the checks
  catching the differences. In the demo, upload one invoice at a time.

## If something goes wrong

| Problem | Do |
|---|---|
| `start_container.bat status` lists no `kk-decide` model | vLLM is still loading: wait a minute and check again |
| An invoice stays at ROUTED | vLLM was not ready when it arrived: delete the record, upload again |
| The adapter should not change anything | `.env`: `DECIDE_MODE=shadow` (notes only), `start_container.bat --no-build` |
| Back to the code's values | `.env`: `DECIDE_MODE=off`, `start_container.bat --no-build` |
