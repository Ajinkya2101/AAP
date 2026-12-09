# Database sample rows: the first 5 rows of every table (synthetic data)

Generated 2026-12-08 18:15 from the **synthetic** databases (archived on 2026-12-08 as
`AAP-Module-archive/2026-12-08-synthetic/databases/{ebs,aap}.dump`). Every value here is made up by the
seeder (`src/aap/ebs_mock/seed/`, seed 42) or came from processing generated invoices (`tools/invoicegen`).
No client data is in this file, so it can live in the repository.

The running stack uses the **client replica** (`ebs_kk`, `aap_kk`), not these databases. The same tables
with the client's rows are in `client-data/DATABASE-SAMPLE-ROWS-CLIENT-REPLICA.md`. That file is
git-ignored and never committed. Several replica tables are empty (purchase orders, receipts, items, bank
accounts) because the client delivered non-PO data only. This file shows what those tables hold.

How to read it:

- **Mock Oracle EBS** (`ebs`): the dummy Oracle. Same schemas, table names and column names as Oracle
  EBS R12 (`ap`, `po`, `gl`, `fnd`, `hr`, `hz`, `iby`, `zx`, `inv`), created by `src/aap/ebs_mock/ddl/*.sql`.
- **Application** (`aap`): the application's own tables (`src/aap/db/models.py`), plus the job-queue tables
  (`procrastinate_*`) and the agent-graph checkpoint tables (`checkpoint*`), which their libraries create.
- Each table shows its first 5 rows in primary-key order, **transposed**: one line per column, one column
  per row, because many EBS tables are wide. Columns that are empty in all 5 rows are listed under the
  table instead. Values longer than 70 characters are cut (`…`). Binary values show their size, and
  embedding vectors show their dimension.
- Regenerate: restore the two dumps into scratch databases and run `tools/db_sample_rows.py` (usage in
  its docstring).

## Tables and row counts

### Mock Oracle EBS (synthetic, database ebs)

| Table | Rows | Columns |
|---|---:|---:|
| `ap.ap_distribution_set_lines_all` | 0 | 11 |
| `ap.ap_distribution_sets_all` | 0 | 11 |
| `ap.ap_holds_all` | 150 | 32 |
| `ap.ap_interface_rejections` | 0 | 9 |
| `ap.ap_invoice_distributions_all` | 21,140 | 43 |
| `ap.ap_invoice_lines_all` | 21,140 | 52 |
| `ap.ap_invoice_lines_interface` | 11 | 50 |
| `ap.ap_invoices_all` | 6,015 | 58 |
| `ap.ap_invoices_interface` | 4 | 53 |
| `ap.ap_supplier_sites_all` | 291 | 59 |
| `ap.ap_suppliers` | 162 | 46 |
| `ap.ap_terms_lines` | 13 | 16 |
| `ap.ap_terms_tl` | 12 | 32 |
| `ap.ap_tolerance_templates` | 3 | 16 |
| `fnd.fnd_concurrent_programs` | 3 | 11 |
| `fnd.fnd_concurrent_requests` | 4 | 29 |
| `fnd.fnd_currencies` | 10 | 31 |
| `fnd.fnd_flex_value_sets` | 4 | 11 |
| `fnd.fnd_flex_values` | 151 | 30 |
| `fnd.fnd_flex_values_tl` | 151 | 10 |
| `fnd.fnd_id_flex_segments` | 4 | 14 |
| `fnd.fnd_id_flex_structures` | 1 | 12 |
| `fnd.fnd_lookup_values` | 51 | 34 |
| `fnd.fnd_user` | 8 | 12 |
| `gl.gl_code_combinations` | 826 | 45 |
| `gl.gl_daily_rates` | 25,092 | 11 |
| `gl.gl_ledgers` | 2 | 15 |
| `gl.gl_period_statuses` | 108 | 18 |
| `hr.hr_all_organization_units` | 5 | 29 |
| `hr.hr_locations_all` | 12 | 40 |
| `hr.hr_organization_information` | 8 | 14 |
| `hr.per_all_people_f` | 35 | 31 |
| `hz.hz_parties` | 170 | 34 |
| `iby.iby_account_owners` | 225 | 10 |
| `iby.iby_ext_bank_accounts` | 225 | 33 |
| `iby.iby_payment_methods_b` | 3 | 9 |
| `iby.iby_payment_methods_tl` | 3 | 10 |
| `inv.mtl_categories_b` | 60 | 32 |
| `inv.mtl_categories_tl` | 60 | 9 |
| `inv.mtl_item_categories` | 874 | 9 |
| `inv.mtl_system_items_b` | 874 | 33 |
| `inv.mtl_units_of_measure_tl` | 15 | 30 |
| `po.po_agents` | 15 | 27 |
| `po.po_distributions_all` | 3,149 | 44 |
| `po.po_headers_all` | 911 | 47 |
| `po.po_line_locations_all` | 3,149 | 52 |
| `po.po_line_types_b` | 2 | 30 |
| `po.po_lines_all` | 3,570 | 38 |
| `po.po_releases_all` | 0 | 33 |
| `po.rcv_shipment_headers` | 613 | 30 |
| `po.rcv_shipment_lines` | 1,801 | 35 |
| `po.rcv_transactions` | 3,607 | 39 |
| `zx.zx_rates_b` | 15 | 33 |

### Application (synthetic, database aap)

| Table | Rows | Columns |
|---|---:|---:|
| `public.agent_decision` | 9,219 | 13 |
| `public.agent_run` | 2,390 | 9 |
| `public.alembic_version` | 1 | 1 |
| `public.audit_event` | 55,660 | 6 |
| `public.checkpoint_blobs` | 32,615 | 6 |
| `public.checkpoint_migrations` | 10 | 1 |
| `public.checkpoint_writes` | 74,275 | 9 |
| `public.checkpoints` | 13,721 | 7 |
| `public.document` | 4,042 | 17 |
| `public.document_status_history` | 22,680 | 6 |
| `public.email_attachment` | 1,264 | 8 |
| `public.email_message` | 1,264 | 18 |
| `public.eval_result` | 37,652 | 8 |
| `public.eval_run` | 19 | 8 |
| `public.extraction_run` | 2,771 | 13 |
| `public.field_evidence` | 137,549 | 10 |
| `public.gl_history_line` | 16,754 | 22 |
| `public.hold` | 23 | 10 |
| `public.invoice_version` | 5,538 | 9 |
| `public.page` | 2,885 | 16 |
| `public.procrastinate_events` | 116,876 | 4 |
| `public.procrastinate_jobs` | 38,953 | 10 |
| `public.procrastinate_periodic_defers` | 6 | 5 |
| `public.ref_category` | 60 | 4 |
| `public.ref_ccid` | 826 | 14 |
| `public.ref_currency` | 10 | 5 |
| `public.ref_distribution_set` | 0 | 6 |
| `public.ref_gl_period` | 54 | 5 |
| `public.ref_lookup` | 0 | 5 |
| `public.ref_operating_unit` | 2 | 10 |
| `public.ref_payment_method` | 0 | 4 |
| `public.ref_supplier` | 162 | 17 |
| `public.ref_supplier_bank` | 225 | 8 |
| `public.ref_supplier_site` | 291 | 27 |
| `public.ref_sync_run` | 5 | 7 |
| `public.ref_tax_rate` | 15 | 6 |
| `public.ref_terms` | 12 | 9 |
| `public.ref_tolerance` | 3 | 5 |
| `public.ref_uom` | 15 | 4 |
| `public.review_task` | 2,389 | 11 |
| `public.submission` | 0 | 14 |
| `public.validation_result` | 50,382 | 10 |
| `public.value_map` | 33 | 11 |
| `public.value_map_proposal` | 0 | 13 |

## Mock Oracle EBS (synthetic, database ebs)

#### `ap.ap_distribution_set_lines_all`

0 row(s) · 11 column(s)

*Empty.* Columns: `distribution_set_id`, `distribution_set_line_number`, `dist_code_combination_id`, `percent_distribution`, `description`, `org_id`, `created_by`, `creation_date`, `last_updated_by`, `last_update_date`, `last_update_login`

#### `ap.ap_distribution_sets_all`

0 row(s) · 11 column(s)

*Empty.* Columns: `distribution_set_id`, `distribution_set_name`, `description`, `total_percent_distribution`, `inactive_date`, `org_id`, `created_by`, `creation_date`, `last_updated_by`, `last_update_date`, `last_update_login`

#### `ap.ap_holds_all`

150 row(s) · 32 column(s)

Ordered by `hold_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `hold_id` | bigint | 90000 | 90001 | 90002 | 90003 | 90004 |
| `invoice_id` | bigint | 880369 | 880325 | 880531 | 880679 | 880696 |
| `line_location_id` | bigint | 331568 | 331360 | 332282 | 332948 | 333004 |
| `hold_lookup_code` | character varying(25) | QTY ORD | QTY REC | QTY REC | PRICE | QTY ORD |
| `hold_reason` | character varying(240) | Quantity billed exceeds quantity ordered | Quantity billed exceeds quantity received | Quantity billed exceeds quantity received | Invoice price exceeds purchase order price | Quantity billed exceeds quantity ordered |
| `hold_date` | timestamp(0) without time zone | 2026-06-17 00:00:00 | 2024-12-13 00:00:00 | 2026-01-01 00:00:00 | 2025-09-10 00:00:00 | 2025-08-16 00:00:00 |
| `held_by` | bigint | 5 | 5 | 5 | 5 | 5 |
| `release_lookup_code` | character varying(25) | VARIANCE CORRECTED | VARIANCE CORRECTED | VARIANCE CORRECTED | VARIANCE CORRECTED | VARIANCE CORRECTED |
| `release_reason` | character varying(240) | Variance corrected | Variance corrected | Variance corrected | Variance corrected | Variance corrected |
| `status_flag` | character varying(1) | R | R | R | R | R |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-06-17 00:00:00 | 2024-12-13 00:00:00 | 2026-01-01 00:00:00 | 2025-09-10 00:00:00 | 2025-08-16 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `ap.ap_interface_rejections`

0 row(s) · 9 column(s)

*Empty.* Columns: `parent_table`, `parent_id`, `reject_lookup_code`, `request_id`, `created_by`, `creation_date`, `last_updated_by`, `last_update_date`, `last_update_login`

#### `ap.ap_invoice_distributions_all`

21,140 row(s) · 43 column(s)

Ordered by `invoice_distribution_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `invoice_distribution_id` | bigint | 3200000 | 3200001 | 3200002 | 3200003 | 3200004 |
| `invoice_id` | bigint | 880000 | 880001 | 880001 | 880002 | 880002 |
| `invoice_line_number` | integer | 1 | 1 | 2 | 1 | 2 |
| `distribution_line_number` | integer | 1 | 1 | 1 | 1 | 1 |
| `line_type_lookup_code` | character varying(25) | ITEM | ITEM | ITEM | ITEM | ITEM |
| `amount` | numeric | 2117.33 | 2134.33 | 398.40 | 2151.33 | 121.77 |
| `description` | character varying(240) | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Simple Storage Service - US East | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | AWS Data Transfer - US East |
| `accounting_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-06-01 00:00:00 |
| `period_name` | character varying(15) | AUG-26 | JUL-26 | JUL-26 | JUN-26 | JUN-26 |
| `dist_code_combination_id` | bigint | 12579 | 12579 | 12580 | 12579 | 12579 |
| `match_status_flag` | character varying(1) | A | A | A | A | A |
| `posted_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `accrual_posted_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `set_of_books_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-06-01 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `base_amount`, `quantity_invoiced`, `unit_price`, `po_distribution_id`, `rcv_transaction_id`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`, `reversal_flag`, `parent_reversal_id`

#### `ap.ap_invoice_lines_all`

21,140 row(s) · 52 column(s)

Ordered by `invoice_id`, `line_number`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `invoice_id` | bigint | 880000 | 880001 | 880001 | 880002 | 880002 |
| `line_number` | integer | 1 | 1 | 2 | 1 | 2 |
| `line_type_lookup_code` | character varying(25) | ITEM | ITEM | ITEM | ITEM | ITEM |
| `line_source` | character varying(30) | MANUAL LINE ENTRY | MANUAL LINE ENTRY | MANUAL LINE ENTRY | MANUAL LINE ENTRY | MANUAL LINE ENTRY |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `description` | character varying(240) | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Simple Storage Service - US East | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | AWS Data Transfer - US East |
| `amount` | numeric | 2117.33 | 2134.33 | 398.40 | 2151.33 | 121.77 |
| `match_type` | character varying(25) | NOT_MATCHED | NOT_MATCHED | NOT_MATCHED | NOT_MATCHED | NOT_MATCHED |
| `accounting_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-06-01 00:00:00 |
| `period_name` | character varying(15) | AUG-26 | JUL-26 | JUL-26 | JUN-26 | JUN-26 |
| `default_dist_ccid` | bigint | 12579 | 12579 | 12580 | 12579 | 12579 |
| `generate_dists` | character varying(1) | D | D | D | D | D |
| `discarded_flag` | character varying(1) | N | N | N | N | N |
| `cancelled_flag` | character varying(1) | N | N | N | N | N |
| `set_of_books_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-06-01 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `base_amount`, `quantity_invoiced`, `unit_price`, `unit_meas_lookup_code`, `inventory_item_id`, `item_description`, `po_header_id`, `po_line_id`, `po_line_location_id`, `po_distribution_id`, `rcv_transaction_id`, `tax_classification_code`, `tax_rate_code`, `tax_rate`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`, `po_release_id`, `distribution_set_id`

#### `ap.ap_invoice_lines_interface`

11 row(s) · 50 column(s)

Ordered by `invoice_line_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `invoice_id` | bigint | 500000 | 500000 | 500000 | 500001 | 500001 |
| `invoice_line_id` | bigint | 800000 | 800001 | 800002 | 800003 | 800004 |
| `line_number` | integer | 1 | 2 | 3 | 1 | 2 |
| `line_type_lookup_code` | character varying(25) | ITEM | ITEM | TAX | ITEM | ITEM |
| `amount` | numeric | 474226.26 | 321128.61 | 143163.88 | 6407.22 | 31.75 |
| `description` | character varying(240) | Business Hours Guard Services On-Demand | Event Guard Services Reserved | Tax GST 18% | Aruba CX 9913 Switch Compact | Booklet 8572 Printed Brochure Large |
| `quantity_invoiced` | numeric |  |  |  | 3 | 25 |
| `unit_price` | numeric |  |  |  | 2135.74 | 1.27 |
| `unit_of_meas_lookup_code` | character varying(25) |  |  |  | Each | Each |
| `po_number` | character varying(20) |  |  |  | 4500364 | 4500364 |
| `po_line_number` | integer |  |  |  | 1 | 2 |
| `dist_code_concatenated` | character varying(250) | 11-320-6160-0000 | 11-320-6160-0000 |  |  |  |
| `tax_rate_code` | character varying(150) |  |  | GST 18% |  |  |
| `org_id` | bigint | 458 | 458 | 458 | 204 | 204 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-28 17:17:49 | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:48:59 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-28 17:17:49 | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:48:59 |

Empty in these rows: `inventory_item_id`, `item_description`, `po_header_id`, `po_line_id`, `po_line_location_id`, `po_shipment_num`, `po_distribution_id`, `po_distribution_num`, `receipt_number`, `rcv_transaction_id`, `dist_code_combination_id`, `accounting_date`, `tax_classification_code`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`, `po_release_id`, `release_num`

#### `ap.ap_invoices_all`

6,015 row(s) · 58 column(s)

Ordered by `invoice_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `invoice_id` | bigint | 880000 | 880001 | 880002 | 880003 | 880004 |
| `invoice_num` | character varying(50) | INV-US-2026-88011007 | INV-US-2026-88021014 | INV-US-2026-88031021 | INV-US-2026-88041028 | INV-US-2026-88051035 |
| `vendor_id` | bigint | 30300 | 30300 | 30300 | 30300 | 30300 |
| `vendor_site_id` | bigint | 7279 | 7279 | 7279 | 7279 | 7279 |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `set_of_books_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `invoice_type_lookup_code` | character varying(25) | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `invoice_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `invoice_received_date` | timestamp(0) without time zone | 2026-08-04 00:00:00 | 2026-07-04 00:00:00 | 2026-06-03 00:00:00 | 2026-05-01 00:00:00 | 2026-04-03 00:00:00 |
| `gl_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `invoice_amount` | numeric | 2117.33 | 2532.73 | 2273.10 | 2168.33 | 2562.48 |
| `amount_paid` | numeric | 2117.33 | 2532.73 | 2273.10 | 2168.33 | 2562.48 |
| `total_tax_amount` | numeric | 0 | 0 | 0 | 0 | 0 |
| `invoice_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `payment_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `terms_id` | bigint | 10000 | 10000 | 10000 | 10000 | 10000 |
| `terms_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `description` | character varying(240) | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… |
| `source` | character varying(25) | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY |
| `payment_status_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `wfapproval_status` | character varying(50) | NOT REQUIRED | NOT REQUIRED | NOT REQUIRED | NOT REQUIRED | NOT REQUIRED |
| `approval_status` | character varying(25) | APPROVED | APPROVED | APPROVED | APPROVED | APPROVED |
| `pay_group_lookup_code` | character varying(25) | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `payment_method_code` | character varying(30) | EFT | EFT | EFT | EFT | EFT |
| `accts_pay_code_combination_id` | bigint | 12027 | 12027 | 12027 | 12027 | 12027 |
| `party_id` | bigint | 1020159 | 1020159 | 1020159 | 1020159 | 1020159 |
| `doc_sequence_value` | bigint | 80000 | 80001 | 80002 | 80003 | 80004 |
| `created_by` | bigint | 1103 | 1101 | 1101 | 1102 | 1101 |
| `creation_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `last_updated_by` | bigint | 1318 | 1318 | 1318 | 1318 | 1318 |
| `last_update_date` | timestamp(0) without time zone | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |

Empty in these rows: `base_amount`, `exchange_rate`, `exchange_rate_type`, `exchange_date`, `po_header_id`, `party_site_id`, `requester_id`, `cancelled_date`, `cancelled_amount`, `request_id`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `ap.ap_invoices_interface`

4 row(s) · 53 column(s)

Ordered by `invoice_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|---|
| `invoice_id` | bigint | 500000 | 500001 | 500002 | 500003 |
| `invoice_num` | character varying(50) | INV-2026-38496 | 82094 | GBA84418 | 79923 |
| `invoice_type_lookup_code` | character varying(25) | STANDARD | STANDARD | STANDARD | STANDARD |
| `invoice_date` | timestamp(0) without time zone | 2026-09-20 00:00:00 | 2026-09-21 00:00:00 | 2026-09-15 00:00:00 | 2026-09-28 00:00:00 |
| `gl_date` | timestamp(0) without time zone | 2026-09-20 00:00:00 | 2026-09-21 00:00:00 | 2026-09-15 00:00:00 | 2026-09-28 00:00:00 |
| `po_number` | character varying(20) |  | 4500364 |  |  |
| `vendor_id` | bigint | 30091 | 30223 | 30212 | 30238 |
| `vendor_site_id` | bigint | 7083 | 7206 | 7198 | 7217 |
| `vendor_site_code` | character varying(15) | PUNE | JERRYSHIRE-HQ | HILLMOUTH | MILLERFURT-HQ |
| `invoice_amount` | numeric | 938518.75 | 6825.31 | 6060.22 | 1849.19 |
| `invoice_currency_code` | character varying(15) | INR | USD | GBP | USD |
| `exchange_rate_type` | character varying(30) |  |  | Corporate |  |
| `exchange_date` | timestamp(0) without time zone |  |  | 2026-09-15 00:00:00 |  |
| `terms_id` | bigint | 10005 | 10008 | 10004 | 10000 |
| `description` | character varying(240) | Chana LLC LLP invoice INV-2026-38496 | Riley Butler and Hernandez Inc invoice 82094 | Glover Bennett and Knowles invoice GBA84418 | Fox Ochoa and Adams Inc invoice 79923 |
| `source` | character varying(80) | AAP | AAP | AAP | AAP |
| `group_id` | character varying(80) | AAP-1000 | AAP-1001 | AAP-1002 | AAP-1003 |
| `request_id` | bigint | 7340000 | 7340001 | 7340002 | 7340003 |
| `status` | character varying(25) | PROCESSED | PROCESSED | PROCESSED | PROCESSED |
| `org_id` | bigint | 458 | 204 | 204 | 204 |
| `calc_tax_during_import_flag` | character varying(1) | N | N | N | N |
| `created_by` | bigint | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 17:17:51 | 2026-09-30 09:49:01 | 2026-09-30 09:49:38 | 2026-09-30 09:49:48 |
| `attribute15` | character varying(150) | b2d37045-236d-496f-9d96-0c0e754b9f92:3 | 4cd24c88-5bf3-45cc-a6bf-025e6dc9e9dc:3 | 437fc244-44f2-43e9-865d-bab747e37a6f:3 | af37e0d1-4925-4af2-9edd-0b1bd07f0477:3 |

Empty in these rows: `invoice_received_date`, `vendor_num`, `vendor_name`, `exchange_rate`, `terms_name`, `terms_date`, `operating_unit`, `payment_method_code`, `pay_group_lookup_code`, `add_tax_to_inv_amt_flag`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `payment_currency_code`

#### `ap.ap_supplier_sites_all`

291 row(s) · 59 column(s)

Ordered by `vendor_site_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `vendor_site_id` | bigint | 7000 | 7001 | 7002 | 7003 | 7004 |
| `vendor_id` | bigint | 30000 | 30001 | 30001 | 30004 | 30007 |
| `vendor_site_code` | character varying(15) | JACQUELINE-HQ | EAST-LYDIA-HQ | JULIECHEST | RICESIDE-HQ | TERESABURG-HQ |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `purchasing_site_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `pay_site_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `primary_pay_site_flag` | character varying(1) | Y | Y | N | Y | Y |
| `rfq_only_site_flag` | character varying(1) | N | N | N | N | N |
| `address_line1` | character varying(240) | 327 Nelson Route | 1395 Diana Locks Suite 242 | 3287 Katelyn Wall Apt. 226 | 184 Rodriguez Mews | 489 Eric Track |
| `city` | character varying(60) | Jacquelineland | East Lydiamouth | Juliechester | Riceside | Teresaburgh |
| `state` | character varying(150) | IL | MN | NY | GA | OH |
| `zip` | character varying(20) | 90699 | 32826 | 78673 | 21231 | 21675 |
| `country` | character varying(25) | US | US | US | US | US |
| `area_code` | character varying(10) | 670 | 911 | 851 | 711 | 937 |
| `phone` | character varying(15) | 425-2081 | 336-6440 | 979-6209 | 503-4309 | 427-7250 |
| `email_address` | character varying(2000) | invoices@flowers-martin-and-kelly.example | accounts@robinson-nguyen-and-tate.example | billing@robinson-nguyen-and-tate.example | ar@cruz.example | billing@smith-bowen.example |
| `remittance_email` | character varying(2000) | remit@flowers-martin-and-kelly.example | remit@robinson-nguyen-and-tate.example | remit@robinson-nguyen-and-tate.example | remit@cruz.example | remit@smith-bowen.example |
| `terms_id` | bigint | 10000 | 10003 | 10003 | 10006 | 10006 |
| `invoice_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `payment_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `pay_group_lookup_code` | character varying(25) | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `payment_method_lookup_code` | character varying(25) | EFT | EFT | EFT | EFT | EFT |
| `match_option` | character varying(25) | P | R | P | P | P |
| `tolerance_id` | bigint | 3 | 1 | 1 | 3 | 1 |
| `accts_pay_code_combination_id` | bigint | 12027 | 12027 | 12027 | 12027 | 12027 |
| `prepay_code_combination_id` | bigint | 12008 | 12008 | 12008 | 12008 | 12008 |
| `hold_all_payments_flag` | character varying(1) | N | N | N | N | N |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `vendor_site_code_alt`, `address_line2`, `address_line3`, `address_line4`, `province`, `vat_registration_num`, `location_id`, `party_site_id`, `inactive_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`, `terms_date_basis`, `distribution_set_id`

#### `ap.ap_suppliers`

162 row(s) · 46 column(s)

Ordered by `vendor_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `vendor_id` | bigint | 30000 | 30001 | 30004 | 30007 | 30008 |
| `vendor_name` | character varying(240) | Flowers Martin and Kelly Inc | Robinson Nguyen and Tate | Cruz PLC Inc | Smith-Bowen Inc | Brooks Lam and Hayes LLC |
| `segment1` | character varying(30) | 1001 | 1002 | 1003 | 1004 | 1005 |
| `party_id` | bigint | 1020008 | 1020009 | 1020010 | 1020011 | 1020012 |
| `vendor_type_lookup_code` | character varying(30) | SUBSCRIPTION | VENDOR | CONTRACTOR | VENDOR | VENDOR |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `summary_flag` | character varying(1) | N | N | N | N | N |
| `one_time_flag` | character varying(1) | N | N | N | N | N |
| `num_1099` | character varying(30) | 20-6982358 | 86-3876606 | 22-6181620 | 52-6750028 | 40-6085186 |
| `terms_id` | bigint | 10000 | 10003 | 10006 | 10006 | 10003 |
| `terms_date_basis` | character varying(25) | Invoice | Invoice | Invoice | Invoice | Invoice |
| `pay_group_lookup_code` | character varying(25) | SUBSCRIPTION | STANDARD | STANDARD | STANDARD | STANDARD |
| `invoice_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `payment_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `payment_method_lookup_code` | character varying(25) | EFT | EFT | CHECK | EFT | CHECK |
| `match_option` | character varying(25) | P | P | P | P | P |
| `receipt_required_flag` | character varying(1) | N | Y | N | Y | Y |
| `inspection_required_flag` | character varying(1) | N | N | N | N | N |
| `hold_all_payments_flag` | character varying(1) | N | N | N | N | N |
| `hold_future_payments_flag` | character varying(1) | N | N | N | N | N |
| `start_date_active` | timestamp(0) without time zone | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `attribute_category` | character varying(150) | ACSE | ACSE | ACSE | ACSE | ACSE |
| `attribute1` | character varying(150) | N | Y | Y | Y | Y |
| `attribute2` | character varying(150) | 320 |  |  |  |  |

Empty in these rows: `vendor_name_alt`, `employee_id`, `vat_registration_num`, `end_date_active`, `last_update_login`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `ap.ap_terms_lines`

13 row(s) · 16 column(s)

Ordered by `term_id`, `sequence_num`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `term_id` | bigint | 10000 | 10001 | 10002 | 10003 | 10004 |
| `sequence_num` | integer | 1 | 1 | 1 | 1 | 1 |
| `due_percent` | numeric | 100 | 100 | 100 | 100 | 100 |
| `due_days` | integer | 0 | 7 | 10 | 15 | 30 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `due_amount`, `due_day_of_month`, `due_months_forward`, `discount_percent`, `discount_days`, `discount_percent_2`, `discount_days_2`, `last_update_login`

#### `ap.ap_terms_tl`

12 row(s) · 32 column(s)

Ordered by `term_id`, `language`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `term_id` | bigint | 10000 | 10001 | 10002 | 10003 | 10004 |
| `language` | character varying(4) | US | US | US | US | US |
| `source_lang` | character varying(4) | US | US | US | US | US |
| `name` | character varying(50) | IMMEDIATE | 7 NET | 10 NET | 15 NET | 30 NET |
| `description` | character varying(240) | Due upon receipt | Net 7 days | Net 10 days | Net 15 days | Net 30 days |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `type` | character varying(15) | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `rank` | integer | 1 | 2 | 3 | 4 | 5 |
| `start_date_active` | timestamp(0) without time zone | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `due_cutoff_day`, `end_date_active`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `ap.ap_tolerance_templates`

3 row(s) · 16 column(s)

Ordered by `tolerance_id`.

| Column | Type | Row 1 | Row 2 | Row 3 |
|---|---|---|---|---|
| `tolerance_id` | bigint | 1 | 2 | 3 |
| `tolerance_name` | character varying(255) | Standard | Strict | Services |
| `tolerance_type` | character varying(30) | GOODS | GOODS | SERVICES |
| `description` | character varying(240) | Standard goods tolerance | No tolerance | Services tolerance |
| `price_tolerance` | numeric | 2 | 0 | 5 |
| `quantity_tolerance` | numeric | 0 | 0 | 10 |
| `qty_received_tolerance` | numeric | 0 | 0 | 10 |
| `created_by` | bigint | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `max_qty_ord_tolerance`, `max_qty_rec_tolerance`, `ship_amt_tolerance`, `total_amt_tolerance`, `last_update_login`

#### `fnd.fnd_concurrent_programs`

3 row(s) · 11 column(s)

Ordered by `application_id`, `concurrent_program_id`.

| Column | Type | Row 1 | Row 2 | Row 3 |
|---|---|---|---|---|
| `application_id` | bigint | 200 | 200 | 201 |
| `concurrent_program_id` | bigint | 10653 | 10708 | 32263 |
| `concurrent_program_name` | character varying(30) | APXIIMPT | APPRVL | RVCTP |
| `user_concurrent_program_name` | character varying(240) | Payables Open Interface Import | Invoice Validation | Receiving Transaction Processor |
| `enabled_flag` | character varying(1) | Y | Y | Y |
| `created_by` | bigint | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `executable_id`, `last_update_login`

#### `fnd.fnd_concurrent_requests`

4 row(s) · 29 column(s)

Ordered by `request_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|---|
| `request_id` | bigint | 7340000 | 7340001 | 7340002 | 7340003 |
| `program_application_id` | bigint | 200 | 200 | 200 | 200 |
| `concurrent_program_id` | bigint | 10653 | 10653 | 10653 | 10653 |
| `phase_code` | character varying(1) | C | C | C | C |
| `status_code` | character varying(1) | C | C | C | C |
| `description` | character varying(240) | AAP b2d37045-236d-496f-9d96-0c0e754b9f92:3 | AAP 4cd24c88-5bf3-45cc-a6bf-025e6dc9e9dc:3 | AAP 437fc244-44f2-43e9-865d-bab747e37a6f:3 | AAP af37e0d1-4925-4af2-9edd-0b1bd07f0477:3 |
| `argument_text` | character varying(240) | 458, AAP, AAP-1000 | 204, AAP, AAP-1001 | 204, AAP, AAP-1002 | 204, AAP, AAP-1003 |
| `argument1` | character varying(240) | 458 | 204 | 204 | 204 |
| `argument2` | character varying(240) | AAP | AAP | AAP | AAP |
| `argument3` | character varying(240) | AAP-1000 | AAP-1001 | AAP-1002 | AAP-1003 |
| `requested_by` | bigint | 1318 | 1318 | 1318 | 1318 |
| `request_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `requested_start_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `actual_start_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `actual_completion_date` | timestamp(0) without time zone | 2026-09-28 17:17:51 | 2026-09-30 09:49:01 | 2026-09-30 09:49:38 | 2026-09-30 09:49:48 |
| `completion_text` | character varying(240) | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 |
| `org_id` | bigint | 458 | 204 | 204 | 204 |
| `created_by` | bigint | 1318 | 1318 | 1318 | 1318 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `last_updated_by` | bigint | 1318 | 1318 | 1318 | 1318 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 17:17:51 | 2026-09-30 09:49:01 | 2026-09-30 09:49:38 | 2026-09-30 09:49:48 |

Empty in these rows: `argument4`, `argument5`, `argument6`, `argument7`, `argument8`, `argument9`, `argument10`, `last_update_login`

#### `fnd.fnd_currencies`

10 row(s) · 31 column(s)

Ordered by `currency_code`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `currency_code` | character varying(15) | AED | AUD | CAD | CHF | EUR |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `currency_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `issuing_territory_code` | character varying(2) | AE | AU | CA | CH |  |
| `precision` | integer | 2 | 2 | 2 | 2 | 2 |
| `extended_precision` | integer | 5 | 5 | 5 | 5 | 5 |
| `symbol` | character varying(12) | AED | $ | $ | CHF | € |
| `start_date_active` | timestamp(0) without time zone | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `minimum_accountable_unit`, `end_date_active`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `fnd.fnd_flex_value_sets`

4 row(s) · 11 column(s)

Ordered by `flex_value_set_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|---|
| `flex_value_set_id` | bigint | 1002000 | 1002001 | 1002002 | 1002003 |
| `flex_value_set_name` | character varying(60) | ACSE_COMPANY | ACSE_COST_CENTRE | ACSE_ACCOUNT | ACSE_SUBACCOUNT |
| `validation_type` | character varying(1) | I | I | I | I |
| `format_type` | character varying(1) | C | C | C | C |
| `maximum_size` | integer | 2 | 3 | 4 | 4 |
| `description` | character varying(240) | ACSE_COMPANY | ACSE_COST_CENTRE | ACSE_ACCOUNT | ACSE_SUBACCOUNT |
| `created_by` | bigint | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `fnd.fnd_flex_values`

151 row(s) · 30 column(s)

Ordered by `flex_value_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `flex_value_id` | bigint | 110000 | 110001 | 110002 | 110003 | 110004 |
| `flex_value_set_id` | bigint | 1002000 | 1002000 | 1002000 | 1002001 | 1002001 |
| `flex_value` | character varying(150) | 01 | 02 | 11 | 000 | 100 |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `summary_flag` | character varying(1) | N | N | N | N | N |
| `compiled_value_attributes` | character varying(2000) | Y Y | Y Y | Y Y | Y Y | Y Y |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `start_date_active`, `end_date_active`, `parent_flex_value_low`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `fnd.fnd_flex_values_tl`

151 row(s) · 10 column(s)

Ordered by `flex_value_id`, `language`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `flex_value_id` | bigint | 110000 | 110001 | 110002 | 110003 | 110004 |
| `language` | character varying(4) | US | US | US | US | US |
| `source_lang` | character varying(4) | US | US | US | US | US |
| `description` | character varying(240) | ACSE Corp (US) | ACSE Services LLC (US) | ACSE India Pvt Ltd | No cost centre | Executive office |
| `flex_value_meaning` | character varying(150) | 01 | 02 | 11 | 000 | 100 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `fnd.fnd_id_flex_segments`

4 row(s) · 14 column(s)

Ordered by `application_id`, `id_flex_code`, `id_flex_num`, `application_column_name`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|---|
| `application_id` | bigint | 101 | 101 | 101 | 101 |
| `id_flex_code` | character varying(4) | GL# | GL# | GL# | GL# |
| `id_flex_num` | bigint | 50328 | 50328 | 50328 | 50328 |
| `application_column_name` | character varying(30) | SEGMENT1 | SEGMENT2 | SEGMENT3 | SEGMENT4 |
| `segment_name` | character varying(30) | Company | Cost Centre | Account | Sub-account |
| `segment_num` | integer | 1 | 2 | 3 | 4 |
| `flex_value_set_id` | bigint | 1002000 | 1002001 | 1002002 | 1002003 |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y |
| `display_flag` | character varying(1) | Y | Y | Y | Y |
| `created_by` | bigint | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 |

Empty in these rows: `last_update_login`

#### `fnd.fnd_id_flex_structures`

1 row(s) · 12 column(s)

Ordered by `application_id`, `id_flex_code`, `id_flex_num`.

| Column | Type | Row 1 |
|---|---|---|
| `application_id` | bigint | 101 |
| `id_flex_code` | character varying(4) | GL# |
| `id_flex_num` | bigint | 50328 |
| `id_flex_structure_code` | character varying(30) | ACSE_ACCOUNTING_FLEX |
| `id_flex_structure_name` | character varying(30) | ACSE Accounting Flex |
| `concatenated_segment_delimiter` | character varying(1) | - |
| `enabled_flag` | character varying(1) | Y |
| `created_by` | bigint | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 |
| `last_updated_by` | bigint | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 |

Empty in these rows: `last_update_login`

#### `fnd.fnd_lookup_values`

51 row(s) · 34 column(s)

Ordered by `lookup_type`, `language`, `lookup_code`, `security_group_id`, `view_application_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `lookup_type` | character varying(30) | HOLD CODE | HOLD CODE | HOLD CODE | HOLD CODE | HOLD CODE |
| `language` | character varying(30) | US | US | US | US | US |
| `lookup_code` | character varying(30) | AMOUNT | AWAITING RECEIPT | DIST VARIANCE | MAX SHIP AMOUNT | PRICE |
| `meaning` | character varying(80) | Amount | Awaiting Receipt | Dist Variance | Max Ship Amount | Price |
| `description` | character varying(240) | Invoice amount exceeds the hold limit | Held until goods are received | Distribution total does not equal line amount | Shipment amount over tolerance | Invoice price exceeds purchase order price |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `start_date_active` | timestamp(0) without time zone | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 |
| `source_lang` | character varying(4) | US | US | US | US | US |
| `security_group_id` | bigint | 0 | 0 | 0 | 0 | 0 |
| `view_application_id` | bigint | 200 | 200 | 200 | 200 | 200 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `end_date_active`, `territory_code`, `tag`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `fnd.fnd_user`

8 row(s) · 12 column(s)

Ordered by `user_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `user_id` | bigint | 0 | 1100 | 1101 | 1102 | 1103 |
| `user_name` | character varying(100) | SYSADMIN | DJOHNSON | JWALKER | JRHODES | PMILLER |
| `description` | character varying(240) | System Administrator | AP Clerk Danielle Johnson | AP Clerk Joshua Walker | AP Clerk Jill Rhodes | AP Clerk Patricia Miller |
| `email_address` | character varying(240) |  | danielle.johnson@acse.local | joshua.walker@acse.local | jill.rhodes@acse.local | patricia.miller@acse.local |
| `start_date` | timestamp(0) without time zone | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `employee_id`, `end_date`, `last_update_login`

#### `gl.gl_code_combinations`

826 row(s) · 45 column(s)

Ordered by `code_combination_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `code_combination_id` | bigint | 12000 | 12001 | 12002 | 12003 | 12004 |
| `chart_of_accounts_id` | bigint | 50328 | 50328 | 50328 | 50328 | 50328 |
| `account_type` | character varying(1) | A | A | A | A | A |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `summary_flag` | character varying(1) | N | N | N | N | N |
| `detail_posting_allowed_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `detail_budgeting_allowed_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `start_date_active` | timestamp(0) without time zone | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `segment1` | character varying(25) | 01 | 01 | 01 | 01 | 01 |
| `segment2` | character varying(25) | 000 | 000 | 000 | 000 | 000 |
| `segment3` | character varying(25) | 1010 | 1020 | 1030 | 1110 | 1210 |
| `segment4` | character varying(25) | 0000 | 0000 | 0000 | 0000 | 0000 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `end_date_active`, `template_id`, `segment5`, `segment6`, `segment7`, `segment8`, `segment9`, `segment10`, `segment11`, `segment12`, `segment13`, `segment14`, `segment15`, `segment16`, `segment17`, `segment18`, `segment19`, `segment20`, `segment21`, `segment22`, `segment23`, `segment24`, `segment25`, `segment26`, `segment27`, `segment28`, `segment29`, `segment30`, `last_update_login`

#### `gl.gl_daily_rates`

25,092 row(s) · 11 column(s)

Ordered by `from_currency`, `to_currency`, `conversion_date`, `conversion_type`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `from_currency` | character varying(15) | AED | AED | AED | AED | AED |
| `to_currency` | character varying(15) | INR | INR | INR | INR | INR |
| `conversion_date` | timestamp(0) without time zone | 2024-09-28 00:00:00 | 2024-09-29 00:00:00 | 2024-09-30 00:00:00 | 2024-10-01 00:00:00 | 2024-10-02 00:00:00 |
| `conversion_type` | character varying(30) | Corporate | Corporate | Corporate | Corporate | Corporate |
| `conversion_rate` | numeric | 22.681141 | 22.706725 | 22.752828 | 22.874704 | 22.987647 |
| `status_code` | character varying(1) | C | C | C | C | C |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `gl.gl_ledgers`

2 row(s) · 15 column(s)

Ordered by `ledger_id`.

| Column | Type | Row 1 | Row 2 |
|---|---|---|---|
| `ledger_id` | bigint | 2021 | 2022 |
| `name` | character varying(30) | ACSE US Primary | ACSE India Primary |
| `short_name` | character varying(20) | ACSE_US | ACSE_IN |
| `description` | character varying(240) | ACSE US Primary ledger | ACSE India Primary ledger |
| `ledger_category_code` | character varying(30) | PRIMARY | PRIMARY |
| `object_type_code` | character varying(1) | L | L |
| `chart_of_accounts_id` | bigint | 50328 | 50328 |
| `currency_code` | character varying(15) | USD | INR |
| `period_set_name` | character varying(15) | ACSE Calendar | ACSE Calendar |
| `accounted_period_type` | character varying(15) | Month | Month |
| `created_by` | bigint | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `gl.gl_period_statuses`

108 row(s) · 18 column(s)

Ordered by `application_id`, `ledger_id`, `period_name`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `application_id` | bigint | 101 | 101 | 101 | 101 | 101 |
| `ledger_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `set_of_books_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `period_name` | character varying(15) | APR-25 | APR-26 | AUG-25 | AUG-26 | DEC-24 |
| `closing_status` | character varying(1) | C | C | C | O | C |
| `start_date` | timestamp(0) without time zone | 2025-04-01 00:00:00 | 2026-04-01 00:00:00 | 2025-08-01 00:00:00 | 2026-08-01 00:00:00 | 2024-12-01 00:00:00 |
| `end_date` | timestamp(0) without time zone | 2025-04-30 00:00:00 | 2026-04-30 00:00:00 | 2025-08-31 00:00:00 | 2026-08-31 00:00:00 | 2024-12-31 00:00:00 |
| `period_type` | character varying(15) | Month | Month | Month | Month | Month |
| `period_year` | integer | 2025 | 2026 | 2025 | 2026 | 2024 |
| `period_num` | integer | 4 | 4 | 8 | 8 | 12 |
| `quarter_num` | integer | 2 | 2 | 3 | 3 | 4 |
| `adjustment_period_flag` | character varying(1) | N | N | N | N | N |
| `effective_period_num` | bigint | 20250004 | 20260004 | 20250008 | 20260008 | 20240012 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `hr.hr_all_organization_units`

5 row(s) · 29 column(s)

Ordered by `organization_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `organization_id` | bigint | 81 | 204 | 207 | 458 | 609 |
| `business_group_id` | bigint | 81 | 81 | 81 | 81 | 81 |
| `name` | character varying(240) | ACSE Business Group | ACSE US OU | ACSE US Main Warehouse | ACSE India OU | ACSE Pune Warehouse |
| `type` | character varying(30) | BG | OU | INV | OU | INV |
| `date_from` | timestamp(0) without time zone | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `location_id` | bigint | 14000 | 14000 | 14000 | 14006 | 14006 |
| `internal_external_flag` | character varying(30) | INT | INT | INT | INT | INT |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `date_to`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `hr.hr_locations_all`

12 row(s) · 40 column(s)

Ordered by `location_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `location_id` | bigint | 14000 | 14001 | 14002 | 14003 | 14004 |
| `location_code` | character varying(60) | ACSE-DALLAS-HQ | ACSE-AUSTIN | ACSE-CHICAGO-DC | ACSE-NEW-YORK | ACSE-SAN-JOSE |
| `description` | character varying(240) | ACSE Dallas | ACSE Austin | ACSE Chicago | ACSE New York | ACSE San Jose |
| `address_line_1` | character varying(240) | 2500 Ross Ave | 600 Congress Ave | 4800 S Kildare Ave | 350 5th Ave | 170 W Tasman Dr |
| `town_or_city` | character varying(30) | Dallas | Austin | Chicago | New York | San Jose |
| `region_2` | character varying(120) | TX | TX | IL | NY | CA |
| `postal_code` | character varying(30) | 75201 | 78701 | 60632 | 10118 | 95134 |
| `country` | character varying(60) | US | US | US | US | US |
| `ship_to_site_flag` | character varying(30) | Y | Y | Y | Y | Y |
| `bill_to_site_flag` | character varying(30) | Y | N | N | N | N |
| `receiving_site_flag` | character varying(30) | Y | Y | Y | Y | Y |
| `office_site_flag` | character varying(30) | Y | Y | Y | Y | Y |
| `inventory_organization_id` | bigint | 207 | 207 | 207 | 207 | 207 |
| `business_group_id` | bigint | 81 | 81 | 81 | 81 | 81 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `address_line_2`, `address_line_3`, `region_1`, `telephone_number_1`, `inactive_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `hr.hr_organization_information`

8 row(s) · 14 column(s)

Ordered by `org_information_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `org_information_id` | bigint | 30000 | 30001 | 30002 | 30003 | 30004 |
| `organization_id` | bigint | 204 | 204 | 458 | 458 | 207 |
| `org_information_context` | character varying(40) | CLASS | Operating Unit Information | CLASS | Operating Unit Information | CLASS |
| `org_information1` | character varying(150) | OPERATING_UNIT |  | OPERATING_UNIT |  | INV |
| `org_information2` | character varying(150) | Y | 23273 | Y | 23274 | Y |
| `org_information3` | character varying(150) |  | 2021 |  | 2022 |  |
| `org_information5` | character varying(150) |  | US |  | IN |  |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `org_information4`, `org_information6`, `last_update_login`

#### `hr.per_all_people_f`

35 row(s) · 31 column(s)

Ordered by `person_id`, `effective_start_date`, `effective_end_date`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `person_id` | bigint | 25000 | 25001 | 25002 | 25003 | 25004 |
| `effective_start_date` | timestamp(0) without time zone | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `effective_end_date` | timestamp(0) without time zone | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 |
| `business_group_id` | bigint | 81 | 81 | 81 | 81 | 81 |
| `person_type_id` | bigint | 6 | 6 | 6 | 6 | 6 |
| `employee_number` | character varying(30) | 1000 | 1001 | 1002 | 1003 | 1004 |
| `full_name` | character varying(240) | Gonzalez, Anthony | Mangal, Balvan | Gardner, Debra | Shere, Maanas | Lawrence, Jeffrey |
| `first_name` | character varying(150) | Anthony | Balvan | Debra | Maanas | Jeffrey |
| `last_name` | character varying(150) | Gonzalez | Mangal | Gardner | Shere | Lawrence |
| `email_address` | character varying(240) | anthony.gonzalez@acse.local | balvan.mangal@acse.local | debra.gardner@acse.local | maanas.shere@acse.local | jeffrey.lawrence@acse.local |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `hz.hz_parties`

170 row(s) · 34 column(s)

Ordered by `party_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `party_id` | bigint | 1020000 | 1020001 | 1020002 | 1020003 | 1020004 |
| `party_number` | character varying(30) | 1020000 | 1020001 | 1020002 | 1020003 | 1020004 |
| `party_name` | character varying(360) | First Meridian Bank | Lone Star Commerce Bank | Pacific Crest Bank | Bharat Mercantile Bank | Deccan Co-operative Bank |
| `party_type` | character varying(30) | ORGANIZATION | ORGANIZATION | ORGANIZATION | ORGANIZATION | ORGANIZATION |
| `status` | character varying(1) | A | A | A | A | A |
| `country` | character varying(60) | US | US | US | IN | IN |
| `category_code` | character varying(30) | BANK | BANK | BANK | BANK | BANK |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `jgzz_fiscal_code`, `address1`, `city`, `postal_code`, `state`, `email_address`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `iby.iby_account_owners`

225 row(s) · 10 column(s)

Ordered by `account_owner_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `account_owner_id` | bigint | 60000 | 60001 | 60002 | 60003 | 60004 |
| `ext_bank_account_id` | bigint | 50000 | 50001 | 50002 | 50003 | 50004 |
| `account_owner_party_id` | bigint | 1020008 | 1020009 | 1020010 | 1020010 | 1020011 |
| `primary_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `end_date`, `last_update_login`

#### `iby.iby_ext_bank_accounts`

225 row(s) · 33 column(s)

Ordered by `ext_bank_account_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `ext_bank_account_id` | bigint | 50000 | 50001 | 50002 | 50003 | 50004 |
| `bank_id` | bigint | 1020000 | 1020002 | 1020000 | 1020001 | 1020000 |
| `branch_id` | bigint | 1020000 | 1020002 | 1020000 | 1020001 | 1020000 |
| `bank_account_num` | character varying(100) | 971951794469 | 815500140444 | 661245172234 | 966247753058 | 556065725448 |
| `bank_account_name` | character varying(80) | Flowers Martin and Kelly Inc | Robinson Nguyen and Tate | Cruz PLC Inc | Cruz PLC Inc | Smith-Bowen Inc |
| `bank_account_type` | character varying(25) | CHECKING | CHECKING | CHECKING | CHECKING | CHECKING |
| `currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `country_code` | character varying(2) | US | US | US | US | US |
| `start_date` | timestamp(0) without time zone | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `iban`, `check_digits`, `end_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `iby.iby_payment_methods_b`

3 row(s) · 9 column(s)

Ordered by `payment_method_code`.

| Column | Type | Row 1 | Row 2 | Row 3 |
|---|---|---|---|---|
| `payment_method_code` | character varying(30) | CHECK | EFT | WIRE |
| `support_bills_payable_flag` | character varying(1) | N | N | N |
| `seeded_flag` | character varying(1) | Y | Y | Y |
| `created_by` | bigint | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 |
| `last_updated_by` | bigint | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 |

Empty in these rows: `inactive_date`, `last_update_login`

#### `iby.iby_payment_methods_tl`

3 row(s) · 10 column(s)

Ordered by `payment_method_code`, `language`.

| Column | Type | Row 1 | Row 2 | Row 3 |
|---|---|---|---|---|
| `payment_method_code` | character varying(30) | CHECK | EFT | WIRE |
| `language` | character varying(4) | US | US | US |
| `source_lang` | character varying(4) | US | US | US |
| `payment_method_name` | character varying(100) | Check | Electronic | Wire |
| `created_by` | bigint | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 |
| `last_updated_by` | bigint | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 | 2026-12-07 05:48:25 |

Empty in these rows: `description`, `last_update_login`

#### `inv.mtl_categories_b`

60 row(s) · 32 column(s)

Ordered by `category_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `category_id` | bigint | 5000 | 5001 | 5002 | 5003 | 5004 |
| `structure_id` | bigint | 201 | 201 | 201 | 201 | 201 |
| `segment1` | character varying(40) | IT | IT | IT | IT | IT |
| `segment2` | character varying(40) | HW | HW | HW | HW | HW |
| `segment3` | character varying(40) | LAP | DSK | MON | DCK | PER |
| `segment4` | character varying(40) | 001 | 002 | 003 | 004 | 005 |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `summary_flag` | character varying(1) | N | N | N | N | N |
| `start_date_active` | timestamp(0) without time zone | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `end_date_active`, `disable_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `inv.mtl_categories_tl`

60 row(s) · 9 column(s)

Ordered by `category_id`, `language`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `category_id` | bigint | 5000 | 5001 | 5002 | 5003 | 5004 |
| `language` | character varying(4) | US | US | US | US | US |
| `source_lang` | character varying(4) | US | US | US | US | US |
| `description` | character varying(240) | Laptops | Desktops and workstations | Monitors | Docking stations | Keyboards and mice |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `inv.mtl_item_categories`

874 row(s) · 9 column(s)

Ordered by `inventory_item_id`, `organization_id`, `category_set_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `inventory_item_id` | bigint | 150000 | 150000 | 150001 | 150001 | 150002 |
| `organization_id` | bigint | 207 | 609 | 207 | 609 | 207 |
| `category_set_id` | bigint | 1100000041 | 1100000041 | 1100000041 | 1100000041 | 1100000041 |
| `category_id` | bigint | 5000 | 5000 | 5000 | 5000 | 5000 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`

#### `inv.mtl_system_items_b`

874 row(s) · 33 column(s)

Ordered by `inventory_item_id`, `organization_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `inventory_item_id` | bigint | 150000 | 150000 | 150001 | 150001 | 150002 |
| `organization_id` | bigint | 207 | 609 | 207 | 609 | 207 |
| `segment1` | character varying(40) | IT-HW--50000 | IT-HW--50000 | IT-HW--50001 | IT-HW--50001 | IT-HW--50002 |
| `description` | character varying(240) | LAPTOP, ECO | LAPTOP, ECO | LAPTOP, PRO | LAPTOP, PRO | LAPTOP, SMALL |
| `primary_uom_code` | character varying(3) | Ea | Ea | Ea | Ea | Ea |
| `primary_unit_of_measure` | character varying(25) | Each | Each | Each | Each | Each |
| `item_type` | character varying(30) | P | P | P | P | P |
| `purchasing_item_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `inventory_item_flag` | character varying(1) | N | N | N | N | N |
| `list_price_per_unit` | numeric | 902.02 | 902.02 | 1702.15 | 1702.15 | 843.33 |
| `enabled_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `attribute1` | character varying(150) | Dell Latitude 9116 Notebook Eco | Dell Latitude 9116 Notebook Eco | Lenovo ThinkPad 8283 Notebook Pro | Lenovo ThinkPad 8283 Notebook Pro | HP EliteBook 7146 Notebook Small |

Empty in these rows: `expense_account`, `last_update_login`, `attribute_category`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `inv.mtl_units_of_measure_tl`

15 row(s) · 30 column(s)

Ordered by `unit_of_measure`, `language`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `unit_of_measure` | character varying(25) | Box | Day | Dozen | Each | Gram |
| `uom_code` | character varying(3) | BX | DAY | DZ | Ea | G |
| `uom_class` | character varying(10) | Quantity | Time | Quantity | Quantity | Weight |
| `base_uom_flag` | character varying(1) | N | N | N | Y | N |
| `unit_of_measure_tl` | character varying(25) | Box | Day | Dozen | Each | Gram |
| `description` | character varying(50) | Box | Day | Dozen | Each | Gram |
| `language` | character varying(4) | US | US | US | US | US |
| `source_lang` | character varying(4) | US | US | US | US | US |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `disable_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.po_agents`

15 row(s) · 27 column(s)

Ordered by `agent_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `agent_id` | bigint | 25000 | 25001 | 25002 | 25003 | 25004 |
| `location_id` | bigint | 14005 | 14006 | 14001 | 14007 | 14005 |
| `authorization_limit` | numeric | 50000 | 250000 | 100000 | 50000 | 50000 |
| `start_date_active` | timestamp(0) without time zone | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `category_id`, `end_date_active`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.po_distributions_all`

3,149 row(s) · 44 column(s)

Ordered by `po_distribution_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `po_distribution_id` | bigint | 440000 | 440001 | 440002 | 440003 | 440004 |
| `po_header_id` | bigint | 110000 | 110000 | 110000 | 110000 | 110001 |
| `po_line_id` | bigint | 220000 | 220001 | 220002 | 220003 | 220004 |
| `line_location_id` | bigint | 330000 | 330001 | 330002 | 330003 | 330004 |
| `distribution_num` | integer | 1 | 1 | 1 | 1 | 1 |
| `set_of_books_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `code_combination_id` | bigint | 12017 | 12570 | 12571 | 12017 | 12572 |
| `accrual_account_id` | bigint | 12029 | 12029 | 12029 | 12029 | 12219 |
| `variance_account_id` | bigint | 12186 | 12186 | 12186 | 12186 | 12376 |
| `budget_account_id` | bigint | 12017 | 12570 | 12571 | 12017 | 12572 |
| `quantity_ordered` | numeric | 10 | 10 | 1 | 5 | 10 |
| `quantity_delivered` | numeric | 8 | 10 | 1 | 0 | 10 |
| `quantity_billed` | numeric | 0 | 0 | 0 | 0 | 0 |
| `quantity_cancelled` | numeric | 0 | 0 | 0 | 0 | 0 |
| `amount_billed` | numeric | 0 | 0 | 0 | 0 | 0 |
| `destination_type_code` | character varying(25) | EXPENSE | EXPENSE | EXPENSE | EXPENSE | EXPENSE |
| `deliver_to_location_id` | bigint | 14002 | 14002 | 14002 | 14002 | 14000 |
| `deliver_to_person_id` | bigint | 25022 | 25032 | 25018 | 25026 | 25030 |
| `accrue_on_receipt_flag` | character varying(1) | Y | Y | N | Y | Y |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-25 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `project_id`, `task_id`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`, `po_release_id`

#### `po.po_headers_all`

911 row(s) · 47 column(s)

Ordered by `po_header_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `po_header_id` | bigint | 110000 | 110001 | 110002 | 110003 | 110004 |
| `segment1` | character varying(20) | 4500123 | 4500187 | 4500188 | 4500130 | 4500145 |
| `type_lookup_code` | character varying(25) | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `vendor_id` | bigint | 30418 | 30418 | 30418 | 30303 | 30305 |
| `vendor_site_id` | bigint | 7276 | 7276 | 7277 | 7280 | 7281 |
| `agent_id` | bigint | 25010 | 25004 | 25006 | 25014 | 25000 |
| `ship_to_location_id` | bigint | 14002 | 14000 | 14005 | 14004 | 14002 |
| `bill_to_location_id` | bigint | 14000 | 14000 | 14000 | 14000 | 14000 |
| `terms_id` | bigint | 10004 | 10004 | 10004 | 10004 | 10004 |
| `currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `authorization_status` | character varying(25) | APPROVED | APPROVED | APPROVED | APPROVED | APPROVED |
| `approved_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `approved_date` | timestamp(0) without time zone | 2026-08-21 00:00:00 | 2026-08-26 00:00:00 | 2026-09-02 00:00:00 | 2026-07-29 00:00:00 | 2026-08-13 00:00:00 |
| `closed_code` | character varying(25) | OPEN | OPEN | OPEN | OPEN | OPEN |
| `cancel_flag` | character varying(1) | N | N | N | N | N |
| `comments` | character varying(240) | Northwind IT Supplies Inc order | Northwind IT Supplies Inc order | Northwind IT Supplies Inc order | Contoso Office Products LLC order | Fabrikam Industrial Supply Co order |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-08-20 00:00:00 | 2026-08-25 00:00:00 | 2026-09-01 00:00:00 | 2026-07-28 00:00:00 | 2026-08-12 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-08-20 00:00:00 | 2026-08-25 00:00:00 | 2026-09-01 00:00:00 | 2026-07-28 00:00:00 | 2026-08-12 00:00:00 |

Empty in these rows: `vendor_contact_id`, `rate_type`, `rate_date`, `rate`, `closed_date`, `start_date`, `end_date`, `blanket_total_amount`, `amount_limit`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.po_line_locations_all`

3,149 row(s) · 52 column(s)

Ordered by `line_location_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `line_location_id` | bigint | 330000 | 330001 | 330002 | 330003 | 330004 |
| `po_header_id` | bigint | 110000 | 110000 | 110000 | 110000 | 110001 |
| `po_line_id` | bigint | 220000 | 220001 | 220002 | 220003 | 220004 |
| `shipment_num` | integer | 1 | 1 | 1 | 1 | 1 |
| `shipment_type` | character varying(25) | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `quantity` | numeric | 10 | 10 | 1 | 5 | 10 |
| `quantity_received` | numeric | 8 | 10 | 1 | 0 | 10 |
| `quantity_accepted` | numeric | 8 | 10 | 1 | 0 | 10 |
| `quantity_rejected` | numeric | 0 | 0 | 0 | 0 | 0 |
| `quantity_billed` | numeric | 0 | 0 | 0 | 0 | 0 |
| `quantity_cancelled` | numeric | 0 | 0 | 0 | 0 | 0 |
| `price_override` | numeric | 1150.00 | 180.00 | 500.00 | 1150.00 | 250.00 |
| `need_by_date` | timestamp(0) without time zone | 2026-09-22 00:00:00 | 2026-09-19 00:00:00 | 2026-09-21 00:00:00 | 2026-09-07 00:00:00 | 2026-10-06 00:00:00 |
| `promised_date` | timestamp(0) without time zone | 2026-09-22 00:00:00 | 2026-09-19 00:00:00 | 2026-09-21 00:00:00 | 2026-09-07 00:00:00 | 2026-10-06 00:00:00 |
| `ship_to_location_id` | bigint | 14002 | 14002 | 14002 | 14002 | 14000 |
| `ship_to_organization_id` | bigint | 207 | 207 | 207 | 207 | 207 |
| `receipt_required_flag` | character varying(1) | Y | Y | N | Y | Y |
| `inspection_required_flag` | character varying(1) | N | N | N | N | N |
| `match_option` | character varying(25) | P | P | P | P | P |
| `qty_rcv_tolerance` | numeric | 0 | 0 | 0 | 0 | 0 |
| `invoice_close_tolerance` | numeric | 0 | 0 | 0 | 0 | 0 |
| `receive_close_tolerance` | numeric | 0 | 0 | 0 | 0 | 0 |
| `taxable_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `closed_code` | character varying(25) | OPEN | OPEN | OPEN | OPEN | OPEN |
| `approved_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `cancel_flag` | character varying(1) | N | N | N | N | N |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-25 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `amount`, `amount_received`, `amount_billed`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`, `po_release_id`

#### `po.po_line_types_b`

2 row(s) · 30 column(s)

Ordered by `line_type_id`.

| Column | Type | Row 1 | Row 2 |
|---|---|---|---|
| `line_type_id` | bigint | 1 | 1020 |
| `line_type` | character varying(25) | Goods | Services |
| `order_type_lookup_code` | character varying(25) | QUANTITY | QUANTITY |
| `purchase_basis` | character varying(30) | GOODS | SERVICES |
| `matching_basis` | character varying(30) | QUANTITY | QUANTITY |
| `receiving_flag` | character varying(1) | Y | N |
| `created_by` | bigint | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `category_id`, `unit_of_measure`, `inactive_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.po_lines_all`

3,570 row(s) · 38 column(s)

Ordered by `po_line_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `po_line_id` | bigint | 220000 | 220001 | 220002 | 220003 | 220004 |
| `po_header_id` | bigint | 110000 | 110000 | 110000 | 110000 | 110001 |
| `line_num` | integer | 1 | 2 | 3 | 4 | 1 |
| `line_type_id` | bigint | 1 | 1 | 1020 | 1 | 1 |
| `item_id` | bigint | 150420 | 150422 | 150423 | 150421 | 150424 |
| `item_description` | character varying(240) | LAPTOP, 14 IN, STANDARD ISSUE | DOCKING STATION, USB-C | DEVICE IMAGING SERVICE | LAPTOP, 16 IN, ENGINEERING | MONITOR, 24 IN |
| `category_id` | bigint | 5000 | 5003 | 5021 | 5000 | 5002 |
| `unit_meas_lookup_code` | character varying(25) | Each | Each | Each | Each | Each |
| `unit_price` | numeric | 1150.00 | 180.00 | 500.00 | 1150.00 | 250.00 |
| `quantity` | numeric | 10 | 10 | 1 | 5 | 10 |
| `vendor_product_num` | character varying(25) | SC-L14 | SC-DOCK | SC-IMG | SC-L16 | SC-MON |
| `matching_basis` | character varying(30) | QUANTITY | QUANTITY | QUANTITY | QUANTITY | QUANTITY |
| `order_type_lookup_code` | character varying(25) | QUANTITY | QUANTITY | QUANTITY | QUANTITY | QUANTITY |
| `closed_code` | character varying(25) | OPEN | OPEN | OPEN | OPEN | OPEN |
| `cancel_flag` | character varying(1) | N | N | N | N | N |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-20 00:00:00 | 2026-08-25 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `amount`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.po_releases_all`

0 row(s) · 33 column(s)

*Empty.* Columns: `po_release_id`, `po_header_id`, `release_num`, `agent_id`, `release_date`, `release_type`, `authorization_status`, `approved_flag`, `approved_date`, `closed_code`, `cancel_flag`, `org_id`, `created_by`, `creation_date`, `last_updated_by`, `last_update_date`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.rcv_shipment_headers`

613 row(s) · 30 column(s)

Ordered by `shipment_header_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `shipment_header_id` | bigint | 900000 | 900001 | 900002 | 900003 | 900004 |
| `receipt_num` | character varying(30) | 17000 | 17001 | 17002 | 17003 | 17004 |
| `receipt_source_code` | character varying(25) | VENDOR | VENDOR | VENDOR | VENDOR | VENDOR |
| `vendor_id` | bigint | 30418 | 30418 | 30418 | 30303 | 30305 |
| `vendor_site_id` | bigint | 7276 | 7276 | 7277 | 7280 | 7281 |
| `shipment_num` | character varying(30) | ASN900000 | ASN900001 | ASN900002 | ASN900003 | ASN900004 |
| `packing_slip` | character varying(25) | PS-42361 | PS-23737 | PS-85269 | PS-83394 | PS-46187 |
| `shipped_date` | timestamp(0) without time zone | 2026-08-31 00:00:00 | 2026-09-05 00:00:00 | 2026-09-14 00:00:00 | 2026-07-31 00:00:00 | 2026-08-25 00:00:00 |
| `ship_to_org_id` | bigint | 207 | 207 | 207 | 207 | 207 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-05 00:00:00 | 2026-09-10 00:00:00 | 2026-09-15 00:00:00 | 2026-08-04 00:00:00 | 2026-08-30 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.rcv_shipment_lines`

1,801 row(s) · 35 column(s)

Ordered by `shipment_line_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `shipment_line_id` | bigint | 1900000 | 1900001 | 1900002 | 1900003 | 1900004 |
| `shipment_header_id` | bigint | 900000 | 900000 | 900000 | 900001 | 900001 |
| `line_num` | integer | 1 | 2 | 3 | 1 | 2 |
| `item_id` | bigint | 150420 | 150422 | 150423 | 150424 | 150425 |
| `item_description` | character varying(240) | LAPTOP, 14 IN, STANDARD ISSUE | DOCKING STATION, USB-C | DEVICE IMAGING SERVICE | MONITOR, 24 IN | KEYBOARD AND MOUSE SET, WIRELESS |
| `quantity_shipped` | numeric | 8 | 10 | 1 | 10 | 10 |
| `quantity_received` | numeric | 8 | 10 | 1 | 10 | 10 |
| `unit_of_measure` | character varying(25) | Each | Each | Each | Each | Each |
| `po_header_id` | bigint | 110000 | 110000 | 110000 | 110001 | 110001 |
| `po_line_id` | bigint | 220000 | 220001 | 220002 | 220004 | 220005 |
| `po_line_location_id` | bigint | 330000 | 330001 | 330002 | 330004 | 330005 |
| `po_distribution_id` | bigint | 440000 | 440001 | 440002 | 440004 | 440005 |
| `shipment_line_status_code` | character varying(25) | FULLY RECEIVED | FULLY RECEIVED | FULLY RECEIVED | FULLY RECEIVED | FULLY RECEIVED |
| `to_organization_id` | bigint | 207 | 207 | 207 | 207 | 207 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-10 00:00:00 | 2026-09-10 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `po.rcv_transactions`

3,607 row(s) · 39 column(s)

Ordered by `transaction_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `transaction_id` | bigint | 2900000 | 2900001 | 2900002 | 2900003 | 2900004 |
| `parent_transaction_id` | bigint | -1 | 2900000 | -1 | 2900002 | -1 |
| `transaction_type` | character varying(25) | RECEIVE | DELIVER | RECEIVE | DELIVER | RECEIVE |
| `transaction_date` | timestamp(0) without time zone | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 |
| `quantity` | numeric | 8 | 8 | 10 | 10 | 1 |
| `unit_of_measure` | character varying(25) | Each | Each | Each | Each | Each |
| `shipment_header_id` | bigint | 900000 | 900000 | 900000 | 900000 | 900000 |
| `shipment_line_id` | bigint | 1900000 | 1900000 | 1900001 | 1900001 | 1900002 |
| `po_header_id` | bigint | 110000 | 110000 | 110000 | 110000 | 110000 |
| `po_line_id` | bigint | 220000 | 220000 | 220001 | 220001 | 220002 |
| `po_line_location_id` | bigint | 330000 | 330000 | 330001 | 330001 | 330002 |
| `po_distribution_id` | bigint | 440000 | 440000 | 440001 | 440001 | 440002 |
| `vendor_id` | bigint | 30418 | 30418 | 30418 | 30418 | 30418 |
| `vendor_site_id` | bigint | 7276 | 7276 | 7276 | 7276 | 7276 |
| `po_unit_price` | numeric | 1150.00 | 1150.00 | 180.00 | 180.00 | 500.00 |
| `currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `destination_type_code` | character varying(25) | EXPENSE | EXPENSE | EXPENSE | EXPENSE | EXPENSE |
| `organization_id` | bigint | 207 | 207 | 207 | 207 | 207 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

#### `zx.zx_rates_b`

15 row(s) · 33 column(s)

Ordered by `tax_rate_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `tax_rate_id` | bigint | 10000 | 10001 | 10002 | 10003 | 10004 |
| `tax_rate_code` | character varying(150) | US SALES EXEMPT | US SALES 6% | US SALES 7.25% | US SALES 8% | US SALES 8.25% |
| `tax_regime_code` | character varying(30) | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX |
| `tax` | character varying(30) | SALES TAX | SALES TAX | SALES TAX | SALES TAX | SALES TAX |
| `tax_status_code` | character varying(30) | EXEMPT | STANDARD | STANDARD | STANDARD | STANDARD |
| `content_owner_id` | bigint | -99 | -99 | -99 | -99 | -99 |
| `rate_type_code` | character varying(30) | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE |
| `percentage_rate` | numeric | 0 | 6 | 7.25 | 8 | 8.25 |
| `active_flag` | character varying(1) | Y | Y | Y | Y | Y |
| `default_rate_flag` | character varying(1) | N | N | N | N | N |
| `effective_from` | timestamp(0) without time zone | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 |
| `created_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `creation_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |
| `last_updated_by` | bigint | -1 | -1 | -1 | -1 | -1 |
| `last_update_date` | timestamp(0) without time zone | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 | 2026-09-28 14:07:34 |

Empty in these rows: `effective_to`, `last_update_login`, `attribute_category`, `attribute1`, `attribute2`, `attribute3`, `attribute4`, `attribute5`, `attribute6`, `attribute7`, `attribute8`, `attribute9`, `attribute10`, `attribute11`, `attribute12`, `attribute13`, `attribute14`, `attribute15`

## Application (synthetic, database aap)

#### `public.agent_decision`

9,219 row(s) · 13 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `document_id` | uuid | fa1f4857-dfe8-4baa-bfd4-c2f5f725fd86 | 3d32b2f7-6174-420e-9c19-beb3d3775982 | 3d32b2f7-6174-420e-9c19-beb3d3775982 | 5fd22cd9-597e-496c-81ec-2d3d3c11807a | 5fd22cd9-597e-496c-81ec-2d3d3c11807a |
| `node` | character varying(50) | map.category | map.category | map.category | map.category | map.category |
| `inputs` | jsonb | {"value": "Nightly janitorial service - September 2026", "context": "… | {"value": "Amazon Elastic Compute Cloud - US East (N. Virginia) - Lin… | {"value": "Amazon Simple Storage Service - US East (N. Virginia)", "c… | {"value": "Dell P2425H 24in Monitor", "context": "supplier: Northwind… | {"value": "Logitech MK540 Keyboard/Mouse", "context": "supplier: Nort… |
| `candidates` | jsonb | [{"id": "5022", "label": "IT-SVC-MSP-002: Managed IT services", "scor… | [{"id": "5013", "label": "IT-CLD-INF-001: Cloud compute", "score": 40… | [{"id": "5014", "label": "IT-CLD-STO-002: Cloud storage", "score": 40… | [{"id": "5002", "label": "IT-HW-MON-003: Monitors", "score": 30}, {"i… | [{"id": "5004", "label": "IT-HW-PER-005: Keyboards and mice", "score"… |
| `prompt` | text | Which purchasing category fits this invoice line? Invoice value: "Nig… | Which purchasing category fits this invoice line? Invoice value: "Ama… | Which purchasing category fits this invoice line? Invoice value: "Ama… | Which purchasing category fits this invoice line? Invoice value: "Del… | Which purchasing category fits this invoice line? Invoice value: "Log… |
| `raw_output` | text | {"choice": "5022", "reason": "stub backend: first candidate"} | {"choice": "5013", "reason": "stub backend: first candidate"} | {"choice": "5014", "reason": "stub backend: first candidate"} | {"choice": "5002", "reason": "stub backend: first candidate"} | {"choice": "5004", "reason": "stub backend: first candidate"} |
| `chosen` | jsonb | {"choice": "5022"} | {"choice": "5013"} | {"choice": "5014"} | {"choice": "5002"} | {"choice": "5004"} |
| `reason` | text | stub backend: first candidate | stub backend: first candidate | stub backend: first candidate | stub backend: first candidate | stub backend: first candidate |
| `model` | character varying(200) | stub:choose | stub:choose | stub:choose | stub:choose | stub:choose |
| `created_at` | timestamp with time zone | 2026-09-28 14:11:54+00:00 | 2026-09-28 14:11:55+00:00 | 2026-09-28 14:11:55+00:00 | 2026-09-28 14:11:55+00:00 | 2026-09-28 14:11:55+00:00 |

Empty in these rows: `agent_run_id`, `confidence`

#### `public.agent_run`

2,390 row(s) · 9 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 000bb8b7-1926-4a0b-ba34-def2294f3e22 | 000fb115-1007-4859-a68f-4ea0621d5d31 | 00321ff8-2cab-4b4c-acb8-590fd486b337 | 003ba5b7-f3b0-43cd-843b-3401465b7a5e | 004f91f6-0937-45a5-ba49-62199b6bac60 |
| `document_id` | uuid | 798461a3-e03a-4f34-b810-6dd010165d7e | d1b871c8-ecaa-4b61-a054-52b202c7b564 | 7c67a494-e30f-4889-b7dd-7bf7e99801e7 | 852c2cc8-78dd-456a-9a1b-89f1768784f2 | 5141eacc-6fe4-4465-adcb-2a4486a18ba2 |
| `thread_id` | character varying(100) | 798461a3-e03a-4f34-b810-6dd010165d7e | d1b871c8-ecaa-4b61-a054-52b202c7b564 | 7c67a494-e30f-4889-b7dd-7bf7e99801e7 | 852c2cc8-78dd-456a-9a1b-89f1768784f2 | 5141eacc-6fe4-4465-adcb-2a4486a18ba2 |
| `invoice_version_id` | uuid | 22ae11b2-d9d3-44ca-ae17-a7e77723f845 | 96b8f012-4b0c-4a27-b7c3-c6231b1b3cea | 134d5702-0c7a-46dd-a142-b7bb9414a01c | c927e58b-4885-4957-913d-6dc89a49f5f8 | 0805cd68-c905-4b22-b9d8-6cd1904aadcc |
| `graph_version` | character varying(20) | 3 | 1 | 3 | 1 | 2 |
| `status` | character varying(30) | done | done | done | done | done |
| `outcome` | jsonb | {"pairs": [{"po": "4500622", "ref": "4500622", "line": 1, "score": 0.… | {"pairs": [], "status": "IN_REVIEW", "reasons": ["GL_REVIEW"], "gl_li… | {"pairs": [{"po": "4500123", "ref": "4500123", "line": 2, "score": 0.… | {"pairs": [{"line": 1, "score": 0.883, "method": "score", "reason": "… | {"pairs": [], "status": "IN_REVIEW", "reasons": [], "gl_lines": [{"au… |
| `created_at` | timestamp with time zone | 2026-10-28 10:35:09+00:00 | 2026-09-29 06:10:57+00:00 | 2026-10-28 10:30:50+00:00 | 2026-09-29 06:10:25+00:00 | 2026-10-12 07:05:04+00:00 |
| `finished_at` | timestamp with time zone | 2026-10-28 10:35:09+00:00 | 2026-09-29 06:10:57+00:00 | 2026-10-28 10:30:51+00:00 | 2026-09-29 06:10:25+00:00 | 2026-10-12 07:05:04+00:00 |

#### `public.alembic_version`

1 row(s) · 1 column(s)

Ordered by `version_num`.

| Column | Type | Row 1 |
|---|---|---|
| `version_num` | character varying(32) | 0006 |

#### `public.audit_event`

55,660 row(s) · 6 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `document_id` | uuid |  |  | 0ad2f131-6353-4927-995f-bb02e06f3ecd | 0ad2f131-6353-4927-995f-bb02e06f3ecd | 3d32b2f7-6174-420e-9c19-beb3d3775982 |
| `actor` | character varying(100) | migrate | cli | api | api | api |
| `event_type` | character varying(60) | ref_sync.completed | ref_sync.completed | intake.received | intake.duplicate_file | intake.received |
| `payload` | jsonb | {"counts": {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_cat… | {"counts": {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_cat… | {"size": 14750, "sha256": "bd2b04751b231b8350750bf06acdb21b4161ca80f1… | {"sha256": "bd2b04751b231b8350750bf06acdb21b4161ca80f16b95a4e01178ef6… | {"size": 12741, "sha256": "8a5a81d0c1af0eb2be391e636498eaab7bd7528b3c… |
| `created_at` | timestamp with time zone | 2026-09-28 13:52:57+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:40+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 |

#### `public.checkpoint_blobs`

32,615 row(s) · 6 column(s)

Ordered by `thread_id`, `checkpoint_ns`, `channel`, `version`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `thread_id` | text | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 |
| `channel` | text | gl_lines | gl_lines | gl_lines | gl_lines | notes |
| `version` | text | 00000000000000000000000000000002.0.735520094204921 | 00000000000000000000000000000004.0.06459186083698132 | 00000000000000000000000000000007.0.5343955476886426 | 00000000000000000000000000000009.0.30617173764747063 | 00000000000000000000000000000002.0.735520094204921 |
| `type` | text | msgpack | msgpack | msgpack | msgpack | msgpack |
| `blob` | bytea | <1 bytes> | <201 bytes> | <1 bytes> | <261 bytes> | <1 bytes> |

Empty in these rows: `checkpoint_ns`

#### `public.checkpoint_migrations`

10 row(s) · 1 column(s)

Ordered by `v`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `v` | integer | 0 | 1 | 2 | 3 | 4 |

#### `public.checkpoint_writes`

74,275 row(s) · 9 column(s)

Ordered by `thread_id`, `checkpoint_ns`, `checkpoint_id`, `task_id`, `idx`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `thread_id` | text | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 |
| `checkpoint_id` | text | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 |
| `task_id` | text | 07b4ba96-2154-34c8-37eb-3899b292d32c | 07b4ba96-2154-34c8-37eb-3899b292d32c | 07b4ba96-2154-34c8-37eb-3899b292d32c | 07b4ba96-2154-34c8-37eb-3899b292d32c | 07b4ba96-2154-34c8-37eb-3899b292d32c |
| `idx` | integer | 0 | 1 | 2 | 3 | 4 |
| `channel` | text | document_id | version_id | run_id | loops | reasons |
| `type` | text | msgpack | msgpack | msgpack | msgpack | msgpack |
| `blob` | bytea | <38 bytes> | <38 bytes> | <38 bytes> | <1 bytes> | <1 bytes> |
| `task_path` | text | ~__pregel_pull, __start__ | ~__pregel_pull, __start__ | ~__pregel_pull, __start__ | ~__pregel_pull, __start__ | ~__pregel_pull, __start__ |

Empty in these rows: `checkpoint_ns`

#### `public.checkpoints`

13,721 row(s) · 7 column(s)

Ordered by `thread_id`, `checkpoint_ns`, `checkpoint_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `thread_id` | text | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 | 0040d842-fa8e-4124-82ae-867388141087 |
| `checkpoint_id` | text | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 | 1f1bbcc8-cef3-668d-8000-ddff595bac5d | 1f1bbcc8-cf29-62f0-8001-c98b1cfbc114 | 1f1bbcc8-cf8e-69f5-8002-535af7fa6536 | 1f1bbcc8-cfdb-6030-8003-7ea1284e2b55 |
| `parent_checkpoint_id` | text |  | 1f1bbcc8-ceed-622f-bfff-46433ab35b62 | 1f1bbcc8-cef3-668d-8000-ddff595bac5d | 1f1bbcc8-cf29-62f0-8001-c98b1cfbc114 | 1f1bbcc8-cf8e-69f5-8002-535af7fa6536 |
| `checkpoint` | jsonb | {"v": 4, "id": "1f1bbcc8-ceed-622f-bfff-46433ab35b62", "ts": "2026-09… | {"v": 4, "id": "1f1bbcc8-cef3-668d-8000-ddff595bac5d", "ts": "2026-09… | {"v": 4, "id": "1f1bbcc8-cf29-62f0-8001-c98b1cfbc114", "ts": "2026-09… | {"v": 4, "id": "1f1bbcc8-cf8e-69f5-8002-535af7fa6536", "ts": "2026-09… | {"v": 4, "id": "1f1bbcc8-cfdb-6030-8003-7ea1284e2b55", "ts": "2026-09… |
| `metadata` | jsonb | {"step": -1, "source": "input", "parents": {}} | {"step": 0, "source": "loop", "parents": {}} | {"step": 1, "source": "loop", "parents": {}} | {"step": 2, "source": "loop", "parents": {}} | {"step": 3, "source": "loop", "parents": {}} |

Empty in these rows: `checkpoint_ns`, `type`

#### `public.document`

4,042 row(s) · 17 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 0021fedc-486f-4c77-92b0-2c5b9ea4c1da | 0033b9b0-9e25-4963-a864-03315846bfbe | 0040d842-fa8e-4124-82ae-867388141087 | 004e33dd-54ae-42cb-8592-81f4a714ad34 | 005505b5-3983-4b14-8d8c-4a00bd9c164f |
| `sha256` | character varying(64) | e3da76e3ca02295e022f774f143877cc30176258472169fe5ca5f901d9fef5e3 | 1f2856337b1582f9a208ab3172176a564481a0cd6dc9bb8e8b1535faa080ca63 | 166ea6a67a7149a3e97875e09964349b9d029eeb041399a0c5fc612c586223b0 | 47a788e900aff0e7c3d570f73bc9b1a200708d91b17ba9aef814a7cd3dd0fc53 | 2d16edfc4a529377f83b097284a68bfe452c82a253c923e388b08fe5defcaff4 |
| `file_type` | character varying(20) | pdf | pdf | pdf | pdf | pdf |
| `mime_type` | character varying(100) | application/pdf | application/pdf | application/pdf | application/pdf | application/pdf |
| `filename` | character varying(500) | R0492_30124_NLL-26-27-61396.pdf | R0050_30252_RSG63840.pdf | R0279_30085_SBA-INV-40718.pdf | R0800_30173_53997.pdf | R0325_30121_INV-2026-50581.pdf |
| `size_bytes` | bigint | 14118 | 14692 | 12949 | 15423 | 14562 |
| `storage_path` | character varying(500) | originals/e3/e3da76e3ca02295e022f774f143877cc30176258472169fe5ca5f901… | originals/1f/1f2856337b1582f9a208ab3172176a564481a0cd6dc9bb8e8b1535fa… | originals/16/166ea6a67a7149a3e97875e09964349b9d029eeb041399a0c5fc612c… | originals/47/47a788e900aff0e7c3d570f73bc9b1a200708d91b17ba9aef814a7cd… | originals/2d/2d16edfc4a529377f83b097284a68bfe452c82a253c923e388b08fe5… |
| `source` | character varying(20) | eval | eval | unpack | unpack | eval |
| `status` | character varying(30) | VALIDATED | VALIDATED | IN_REVIEW | IN_REVIEW | IN_REVIEW |
| `parent_id` | uuid |  |  | 8dfc0d7f-ebae-4662-8de4-c1f780535199 | d9f652e3-572e-4b75-a547-1579f0de6184 |  |
| `email_message_id` | uuid |  |  | 05decdd0-926e-4ffe-89f8-592d4f5088b6 | 249d3497-1405-43fb-8d83-a79a57e0d24b |  |
| `role` | character varying(20) |  |  | attachment | attachment |  |
| `flags` | jsonb | [] | [] | [] | [] | [] |
| `uploaded_by` | character varying(100) | eval:a97daaed-e5da-4007-90f8-44b0840387de | eval:a97daaed-e5da-4007-90f8-44b0840387de |  |  | eval:518c3e5d-eb7d-4857-86a9-152875256123 |
| `created_at` | timestamp with time zone | 2026-09-29 10:01:08+00:00 | 2026-09-29 07:04:53+00:00 | 2026-09-29 06:10:53+00:00 | 2026-09-29 06:12:42+00:00 | 2026-10-12 08:27:12+00:00 |
| `updated_at` | timestamp with time zone | 2026-09-29 10:01:19+00:00 | 2026-09-29 07:05:14+00:00 | 2026-09-29 06:16:39+00:00 | 2026-09-29 06:16:39+00:00 | 2026-10-12 08:27:21+00:00 |

Empty in these rows: `error`

#### `public.document_status_history`

22,680 row(s) · 6 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `document_id` | uuid | 3f45f751-ad19-47ec-9a1b-b5209b879ec4 | fa1f4857-dfe8-4baa-bfd4-c2f5f725fd86 | 4d3a826e-0218-4fc7-b223-1f66c06a954a | d13350f5-c20f-469e-8bf0-b3c635c1f63f | 5fd22cd9-597e-496c-81ec-2d3d3c11807a |
| `from_status` | character varying(30) | RECEIVED | RECEIVED | RECEIVED | RECEIVED | RECEIVED |
| `to_status` | character varying(30) | PARSED | PARSED | PARSED | PARSED | PARSED |
| `created_at` | timestamp with time zone | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 |

Empty in these rows: `reason`

#### `public.email_attachment`

1,264 row(s) · 8 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 007401df-e788-4b1a-b1db-48d3e669da6a | 00b16c4c-2c70-4633-a6cb-a4b6e6625374 | 00ed0ce6-c5a3-4033-b858-705c00a9c418 | 00faa170-d4bb-42a3-833c-6a8315a380b0 | 011b0a98-8cc9-4fc9-9645-9cbadb4e0232 |
| `email_message_id` | uuid | 73cb265b-0f49-460b-b126-98ee35e1e764 | 1ef40f15-96b0-455d-bf80-83265d7100bf | 6a617542-a306-4ade-a461-c127be69ef8d | c05e4ced-3bc4-4232-8000-d384e4e823e5 | 32cdf811-596d-4713-9b74-10e75c4eb591 |
| `filename` | character varying(500) | R0788_30081_INV-2026-38489.pdf | R0438_30287_L19141.pdf | R0975_30066_INV-2026-77842.pdf | R0915_30081_INV-2026-15294.pdf | R0132_30123_13464.pdf |
| `content_type` | character varying(200) | application/pdf | application/pdf | application/pdf | application/pdf | application/pdf |
| `size_bytes` | bigint | 12942 | 12561 | 13419 | 13559 | 13281 |
| `sha256` | character varying(64) | 061e95936e5255b71eaafa26e7a588bf25b244cc097441e983be7400b035c717 | 7a360caab04c58fead21b338e88a1410fba95abb703cab7d531de485875981f5 | 1f6319fbe9be1f9001687847b94fd092ccd683eaa69119ec4eff249e2c0ce15f | 2021faba960a56097ce4e832e0d7cefe73756998d668848f7b2012b9f1610c0d | 0640c181c5eab924ce7aa3715826ab9d4612840a312833e029feeaeb756a874c |
| `document_id` | uuid | c0f03409-c8a9-4446-962e-e1e92c6187e3 | ccce2aba-9cb2-4f7b-ae84-5d54e28bf3de | 76b60314-9a7e-4439-9bcf-55e977c5df5f | fc84082d-5932-49c3-9f4a-084ca0f3d487 | 7be0f4fd-7e0a-4775-8418-a9babda9abbf |

Empty in these rows: `skipped_reason`

#### `public.email_message`

1,264 row(s) · 18 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 001f3b51-3dad-4c74-82a5-8cdcfff15e8e | 0020bc1f-cdc3-4a9d-b5ba-5d74152e11dd | 003e7f85-b5f6-4e4a-9007-5e47c1b9c7c1 | 00436160-ed6f-433a-9453-4471c468a2b3 | 010df355-d62b-4698-83f3-56d9da751752 |
| `direction` | character varying(10) | inbound | inbound | inbound | inbound | inbound |
| `message_id` | character varying(998) | <179066218048.19.12475082871567922437@khalsa.example> | <179066221814.19.16419637458252412401@white-saunders-and-johnson.exam… | <179060669191.1.8564435929415673263@simmons-ortega-corp.example> | <179060451933.13.12145781233893649171@herrera-chen-and-andrews-corp.e… | <179066228285.19.1268962399484121286@andrews-haney.example> |
| `references` | text[] | [] | [] | [] | [] | [] |
| `from_addr` | character varying(500) | accounts@khalsa.example | billing@white-saunders-and-johnson.example | billing@simmons-ortega-corp.example | invoices@herrera-chen-and-andrews-corp.example | billing@andrews-haney.example |
| `to_addrs` | text[] | ["ap@acse.local"] | ["ap@acse.local"] | ["ap@acse.local"] | ["ap@acse.local"] | ["ap@acse.local"] |
| `cc_addrs` | text[] | [] | [] | [] | [] | [] |
| `subject` | text | Invoice R0024_30143_47632 | Invoice R0218_30260_WSA-INV-98011 | Invoice 65942 from Simmons-Ortega Corp | Invoice HCA91779 from Herrera Chen and Andrews Corp | Invoice R0549_30081_INV-2026-24002 |
| `sent_at` | timestamp with time zone | 2026-09-29 06:09:40+00:00 | 2026-09-29 06:10:18+00:00 | 2026-09-28 14:44:51+00:00 | 2026-09-28 14:08:39+00:00 | 2026-09-29 06:11:22+00:00 |
| `raw_sha256` | character varying(64) | 7d425fc0e1b8ec4ecec15004cc5515e89ff9d7cd14c948cf2f478519ec9488df | 9d665b944d68abdbbe1742422ea265d96ea4990a9f78720deb3ffac9f03a0c70 | 6464d11593d49b4bba14ec3465ef15f96da9b0f8812df0fadf6617275c5c9a31 | d9a4f8972d4ee3b28ad541dfcfe5ac5b3a22ce5c59e317d6239462976b7c633e | 7fec59d57bb551c12d752cc27378e12592c65d8983ce135f25a923b559c1ba6f |
| `raw_path` | character varying(500) | originals/7d/7d425fc0e1b8ec4ecec15004cc5515e89ff9d7cd14c948cf2f478519… | originals/9d/9d665b944d68abdbbe1742422ea265d96ea4990a9f78720deb3ffac9… | originals/64/6464d11593d49b4bba14ec3465ef15f96da9b0f8812df0fadf661727… | originals/d9/d9a4f8972d4ee3b28ad541dfcfe5ac5b3a22ce5c59e317d623946297… | originals/7f/7fec59d57bb551c12d752cc27378e12592c65d8983ce135f25a923b5… |
| `classification` | character varying(30) | invoice | invoice | invoice | invoice | invoice |
| `document_id` | uuid | 14753033-e61a-41f8-a9e9-b867c9aef756 | e1c2ba20-5125-4512-b490-32761d869603 | 44699028-a400-44f5-ab7d-dece87fb25ce | fb19138d-4534-4430-a4bf-a2fee5543d37 | 190123ce-9512-42f1-a2c2-cc6a16247315 |
| `imap_uid` | bigint | 22 | 185 |  |  | 466 |
| `headers` | jsonb | {"to": "ap@acse.local", "date": "Tue, 29 Sep 2026 06:09:40 +0000", "f… | {"to": "ap@acse.local", "date": "Tue, 29 Sep 2026 06:10:18 +0000", "f… | {"to": "ap@acse.local", "date": "Mon, 28 Sep 2026 14:44:51 +0000", "f… | {"to": "ap@acse.local", "date": "Mon, 28 Sep 2026 14:08:39 +0000", "f… | {"to": "ap@acse.local", "date": "Tue, 29 Sep 2026 06:11:22 +0000", "f… |
| `created_at` | timestamp with time zone | 2026-09-29 06:10:06+00:00 | 2026-09-29 06:10:44+00:00 | 2026-10-12 09:15:34+00:00 | 2026-10-12 07:05:43+00:00 | 2026-09-29 06:11:47+00:00 |

Empty in these rows: `in_reply_to`, `thread_key`

#### `public.eval_result`

37,652 row(s) · 8 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `eval_run_id` | uuid | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 |
| `document_id` | uuid | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b |
| `tier` | character varying(20) | digital | digital | digital | digital | digital |
| `field_path` | character varying(200) | extract.vendor_name | extract.vendor_tax_id | extract.vendor_email | extract.invoice_number | extract.po_number |
| `expected` | text | Northwind IT Supplies Inc | 84-1234567 | billing@northwind.example | NW-INV-20457 | 4500123 |
| `actual` | text | Northwind IT Supplies Inc | 84-1234567 | billing@northwind.example | NW-INV-20457 | 4500123 |
| `correct` | boolean | True | True | True | True | True |

#### `public.eval_run`

19 row(s) · 8 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 04791b62-be69-4ce5-aa5e-178211877690 | 07f44bff-6ec9-4001-a2b6-f5bb3c8ff38d | 0b02c3a7-fd7f-408f-8361-de6166a7d096 | 26a5fdff-fd08-4026-8aa1-e380b07a1f6a | 46bff69a-34cd-484d-861b-894c91a06232 |
| `name` | character varying(200) | prompt-v4-final-dev55-agents | stub-sanity | regression-s2 | prompt-v4-dev55-agents | prompt-v5-dev55-agents |
| `backend` | character varying(20) | vllm | stub | vllm | vllm | vllm |
| `model` | character varying(200) | qwen2.5-vl-7b | stub | qwen2.5-vl-7b | qwen2.5-vl-7b | qwen2.5-vl-7b |
| `prompt_version` | character varying(20) | v4 | v1 | v5 | v4 | v5 |
| `dataset` | character varying(200) | test-data/invoices-dev-55 | test-data/invoices-dev-55 | test-data/invoices-dev-55 | test-data/invoices-dev-55 | test-data/invoices-dev-55 |
| `metrics` | jsonb | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… | {"all": {"gl": null, "decide": {"lines": 31, "invoices": 17, "agree_l… | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… |
| `created_at` | timestamp with time zone | 2026-10-26 10:25:26+00:00 | 2026-09-28 18:20:35+00:00 | 2026-12-07 06:09:00+00:00 | 2026-10-26 09:33:58+00:00 | 2026-10-28 10:30:33+00:00 |

#### `public.extraction_run`

2,771 row(s) · 13 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 002dcff7-8a59-4793-b1cf-a288f6dad052 | 00663e15-c6f4-4ca3-ae3c-c186076a304e | 007e17f2-ae2e-464f-a628-36256b2bc6ef | 007e279e-6f44-47d4-9c75-faec34d2492c | 0081a4be-f6d5-4e6c-98b1-33153b1b9867 |
| `document_id` | uuid | 6b363e02-00f4-42cd-93bc-75d7ff04d98b | fc84082d-5932-49c3-9f4a-084ca0f3d487 | 22e667f1-238e-4a4c-a3ca-3d4f1bb91364 | 7d45bb1c-3664-40ca-a0d3-802df2f94c5b | 5d05b8b0-ba5f-4d42-911d-b91846da9f10 |
| `backend` | character varying(20) | vllm | stub | vllm | vllm | vllm |
| `model` | character varying(200) | qwen2.5-vl-7b | stub:extract | qwen2.5-vl-7b | qwen2.5-vl-7b | qwen2.5-vl-7b |
| `prompt_version` | character varying(20) | v3 | v1 | v2 | v2 | v4 |
| `route_summary` | jsonb | {"1": "text_and_image"} | {"1": "text_and_image"} | {"1": "text_and_image"} | {"1": "text_and_image"} | {"1": "text_and_image"} |
| `requests` | integer | 1 | 1 | 1 | 1 | 1 |
| `raw_output` | jsonb | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… | [{"chunk": 0, "model": "stub:extract", "pages": [1], "usage": null, "… | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… |
| `source_invoice` | jsonb | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… |
| `status` | character varying(20) | ok | ok | ok | ok | ok |
| `duration_ms` | integer | 12529 | 5 | 15684 | 9624 | 11706 |
| `created_at` | timestamp with time zone | 2026-10-12 07:18:56+00:00 | 2026-09-29 06:13:09+00:00 | 2026-09-29 06:43:14+00:00 | 2026-09-29 09:50:28+00:00 | 2026-10-26 10:17:45+00:00 |

Empty in these rows: `error`

#### `public.field_evidence`

137,549 row(s) · 10 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `invoice_version_id` | uuid | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 |
| `field_path` | character varying(200) | invoice_type | source | org_id | operating_unit | ledger_currency |
| `value` | text | STANDARD | AAP | 204 | ACSE US OU | USD |
| `method` | character varying(20) | default | default | derived | derived | derived |
| `flags` | jsonb | [] | [] | [] | [] | [] |

Empty in these rows: `source_value`, `page`, `bbox`, `confidence`

#### `public.gl_history_line`

16,754 row(s) · 22 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 16745 | 16746 | 16747 | 16748 | 16749 |
| `invoice_distribution_id` | bigint | 3200000 | 3200001 | 3200002 | 3200003 | 3200004 |
| `vendor_id` | bigint | 30300 | 30300 | 30300 | 30300 | 30300 |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `description` | text | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Simple Storage Service - US East | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | AWS Data Transfer - US East |
| `ccid` | bigint | 12579 | 12579 | 12580 | 12579 | 12579 |
| `concatenated` | character varying(100) | 01-510-6420-0000 | 01-510-6420-0000 | 01-510-6430-0000 | 01-510-6420-0000 | 01-510-6420-0000 |
| `natural_account` | character varying(25) | 6420 | 6420 | 6430 | 6420 | 6420 |
| `amount` | numeric | 2117.33 | 2134.33 | 398.40 | 2151.33 | 121.77 |
| `invoice_date` | date | 2026-08-01 | 2026-07-01 | 2026-07-01 | 2026-06-01 | 2026-06-01 |
| `source` | character varying(20) | ebs | ebs | ebs | ebs | ebs |
| `embedding` | vector(1024) | <vector 1024> | <vector 1024> | <vector 1024> | <vector 1024> | <vector 1024> |
| `created_at` | timestamp with time zone | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 |

Empty in these rows: `category_code`, `vendor_site_id`, `invoice_id`, `invoice_num`, `invoice_type`, `gl_date`, `line_number`, `line_type`, `distribution_set_id`

#### `public.hold`

23 row(s) · 10 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 0844cd55-4161-40e3-9c1a-2f1113d3594f | 0bd38cbb-9589-47c8-8ca1-5a89b2f19a59 | 301d86cb-0550-41e4-b83c-037f09a9e12e | 31f6508e-9d0b-4b81-8e51-873216f8b36b | 3f8ab2f3-0d2e-4fea-a126-50b906fd0a4b |
| `document_id` | uuid | 7c67a494-e30f-4889-b7dd-7bf7e99801e7 | c0d94ade-f893-42df-b513-a15aef1010df | d63d17ad-8178-48e3-be61-7d943af05b0f | 432974ad-4786-48e4-92e8-90b98701adbe | 628edf4f-6672-4c0b-a137-b68a98e9c1e1 |
| `invoice_version_id` | uuid | 134d5702-0c7a-46dd-a142-b7bb9414a01c | e689797b-ab03-4cc1-8c99-a140dd3396e3 | 676303ec-1a81-4841-b416-4168178b3b3d | fc364231-7973-461e-b352-d3efb2898106 | 4ff57fef-c1ee-44e1-8575-b310033677a8 |
| `hold_lookup_code` | character varying(25) | QTY REC | PRICE | QTY REC | PRICE | PRICE |
| `line_number` | integer | 1 | 1 | 1 | 1 | 1 |
| `summary` | text | Line 1 (Dell Latitude 5440 14" i7/16GB/512GB): billed 10, received 8 … | Line 1 (DeWalt DCD791D2 20V Drill Kit): unit price 156.00 vs PO 150.0… | Line 1 (Dell Latitude 5440 14" i7/16GB/512GB): billed 10, received 8 … | Line 1 (DeWalt DCD791D2 20V Drill Kit): unit price 156.00 vs PO 150.0… | Line 1 (DeWalt DCD791D2 20V Drill Kit): unit price 156.00 vs PO 150.0… |
| `status` | character varying(20) | proposed | proposed | proposed | proposed | proposed |
| `created_at` | timestamp with time zone | 2026-10-28 10:30:51+00:00 | 2026-10-26 09:53:00+00:00 | 2026-10-12 07:16:27+00:00 | 2026-10-26 10:09:09+00:00 | 2026-10-28 10:31:49+00:00 |

Empty in these rows: `po_line_location_id`, `released_at`

#### `public.invoice_version`

5,538 row(s) · 9 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 0018a824-6a8f-4077-bb1c-aacee90bbbc5 | 0028ffef-34c6-4f07-a890-4e9255c9fdd7 | 00290ec5-470d-4001-a37a-ddc5bbaedd4f | 0043d66b-5360-4c63-98e4-a9a3c4441d83 | 00456a97-a117-4af9-a869-7e79722371da |
| `document_id` | uuid | aed0eba2-41f8-4e1d-8b80-783381842f33 | 89a2beb5-5d0f-43ea-a4f9-969d98b5faf6 | ed95f812-97d7-47b9-b156-e8bc4cd12b15 | af308004-d38c-4470-98d2-bdae4cd51f9d | e4fb785a-7183-4c81-829e-35e8009d55bb |
| `version` | integer | 1 | 1 | 1 | 2 | 1 |
| `kind` | character varying(20) | normalized | normalized | normalized | mapped | normalized |
| `parent_version_id` | uuid |  |  |  | 820c9da0-dc88-4cd0-b0d4-44bc06e1e6c0 |  |
| `extraction_run_id` | uuid | 8e44eb2a-278e-4c1c-9f06-84d0c076cf6b | a710f76e-773d-41ad-8822-c329a5ed10a8 | b940abde-ce2c-4062-9f2f-7691db97372a | b136c8f6-2d3a-4118-a60c-1d115ab3f072 | 48f27403-7512-46ea-abad-774b6bf28599 |
| `canonical_invoice` | jsonb | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": [74.83, 286.27, 187.33, 295.76], "note": null, "pag… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": [68.7, 317.67, 174.61, 325.17], "note": null, "page… |
| `created_by` | character varying(100) | pipeline | pipeline | pipeline | pipeline | pipeline |
| `created_at` | timestamp with time zone | 2026-10-26 10:19:17+00:00 | 2026-09-29 07:29:10+00:00 | 2026-09-29 06:11:44+00:00 | 2026-09-29 09:50:28+00:00 | 2026-09-29 10:06:20+00:00 |

#### `public.page`

2,885 row(s) · 16 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 0000a6e3-34c7-43fd-a072-80da075de28d | 002a3723-0a1e-4e40-b747-d70fe40a3564 | 002e050b-2358-420d-a0b7-e161edb53ec7 | 004bcf56-5f56-4bc0-967b-5bd4800d6766 | 009838a7-e441-44c2-b19f-b285a7ce20f0 |
| `document_id` | uuid | 56b0cc24-6036-460d-916c-621c6bf5fec1 | c484c9e5-1683-4b0b-83ce-411ae9b99ee3 | 53ec9ed9-b069-4463-b10e-00e5c8812e0d | e2281e08-a793-438e-93d3-0f07e38568bf | 46e2bc87-45f4-412e-9ada-a18b405bf275 |
| `page_no` | integer | 1 | 1 | 1 | 1 | 1 |
| `kind` | character varying(20) | pdf | pdf | pdf | pdf | pdf |
| `route` | character varying(20) | text_and_image | text_and_image | text_and_image | text_and_image | text_and_image |
| `text_quality_score` | numeric(5,3) | 0.986 | 0.992 | 0.994 | 0.992 | 0.991 |
| `quality_details` | jsonb | {"chars": 376, "tokens": 64, "cid_hits": 0, "coverage": 1.0, "bad_gly… | {"chars": 471, "tokens": 80, "cid_hits": 0, "coverage": 1.0, "bad_gly… | {"chars": 569, "tokens": 103, "cid_hits": 0, "coverage": 1.0, "bad_gl… | {"chars": 590, "tokens": 116, "cid_hits": 0, "coverage": 1.0, "bad_gl… | {"chars": 377, "tokens": 66, "cid_hits": 0, "coverage": 1.0, "bad_gly… |
| `text` | text | Lopez Davidson and Reynolds Corp Invoice #: LDA-INV-95285 Date: 09/12… | Krishnamurthy Thakkar and Invoice No. KTA-INV-77068 Viswanathan Ltd D… | Alvarez Joseph and West Bill to TAX INVOICE 9578 Coleman Summit ACSE … | Jones and Sons Inc INVOICE 977 Adam Plaza East Williamstad, GA 54415 … | Simmons-Ortega Corp 11615 Angela Radial Stephaniefort, NC 74109 Tel: … |
| `words` | jsonb | [{"x0": 50.19, "x1": 99.69, "top": 56.82, "text": "Lopez", "bottom": … | [{"x0": 60.69, "x1": 178.2, "top": 65.65, "text": "Krishnamurthy", "b… | [{"x0": 50.56, "x1": 86.23, "top": 56.13, "text": "Alvarez", "bottom"… | [{"x0": 50.19, "x1": 79.1, "top": 55.91, "text": "Jones", "bottom": 6… | [{"x0": 57.69, "x1": 147.42, "top": 52.91, "text": "Simmons-Ortega", … |
| `tables` | jsonb | [] | ["\| # \| Description \| Amount \|\n\|---\|---\|---\|", "\| Total Amo… | ["\| Alvarez Joseph and West 9578 Coleman Summit North Kellyfurt, AZ … | [] | ["\|  \| Simmons-Ortega Corp 11615 Angela Radial Stephaniefort, NC 74… |
| `image_path` | character varying(500) | pages/56b0cc24-6036-460d-916c-621c6bf5fec1/1.png | pages/c484c9e5-1683-4b0b-83ce-411ae9b99ee3/1.png | pages/53ec9ed9-b069-4463-b10e-00e5c8812e0d/1.png | pages/e2281e08-a793-438e-93d3-0f07e38568bf/1.png | pages/46e2bc87-45f4-412e-9ada-a18b405bf275/1.png |
| `width` | numeric(10,2) | 612.00 | 612.00 | 612.00 | 612.00 | 612.00 |
| `height` | numeric(10,2) | 792.00 | 792.00 | 792.00 | 792.00 | 792.00 |
| `image_width` | integer | 1700 | 1700 | 1700 | 1700 | 1700 |
| `image_height` | integer | 2200 | 2200 | 2200 | 2200 | 2200 |
| `created_at` | timestamp with time zone | 2026-09-29 09:33:25+00:00 | 2026-09-29 06:12:48+00:00 | 2026-10-26 09:39:21+00:00 | 2026-09-29 06:13:24+00:00 | 2026-09-29 10:18:13+00:00 |

#### `public.procrastinate_events`

116,876 row(s) · 4 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `job_id` | bigint | 1 | 1 | 2 | 2 | 3 |
| `type` | procrastinate_job_event_type | deferred | started | deferred | started | deferred |
| `at` | timestamp with time zone | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 |

#### `public.procrastinate_jobs`

38,953 row(s) · 10 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `queue_name` | character varying(128) | ingest | ingest | ingest | ingest | ingest |
| `task_name` | character varying(128) | aap.stage.ingest | aap.stage.ingest | aap.stage.ingest | aap.stage.ingest | aap.stage.ingest |
| `priority` | integer | 0 | 0 | 0 | 0 | 0 |
| `args` | jsonb | {"stage": "parse", "document_id": "3d32b2f7-6174-420e-9c19-beb3d37759… | {"stage": "parse", "document_id": "5fd22cd9-597e-496c-81ec-2d3d3c1180… | {"stage": "parse", "document_id": "d13350f5-c20f-469e-8bf0-b3c635c1f6… | {"stage": "parse", "document_id": "0bf49291-080f-4b19-b96e-88e47d977b… | {"stage": "parse", "document_id": "4d3a826e-0218-4fc7-b223-1f66c06a95… |
| `status` | procrastinate_job_status | succeeded | succeeded | succeeded | succeeded | succeeded |
| `attempts` | integer | 1 | 1 | 1 | 1 | 1 |

Empty in these rows: `lock`, `queueing_lock`, `scheduled_at`

#### `public.procrastinate_periodic_defers`

6 row(s) · 5 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 21118 | 21703 | 56852 | 120500 | 120505 |
| `task_name` | character varying(128) | aap.agents.vendor_followups | aap.mailbox.poll | aap.refsync.nightly | aap.agents.recheck_holds | aap.embed.backfill |
| `defer_timestamp` | bigint | 1791022620 | 1791024690 | 1793152800 | 1796648700 | 1796648700 |
| `job_id` | bigint | 15005 | 15122 | 23733 | 40509 | 40510 |
| `periodic_id` | character varying(128) | vendor-followups | mailbox-poll | nightly-refsync | recheck-holds | embed-backfill |

#### `public.ref_category`

60 row(s) · 4 column(s)

Ordered by `category_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `category_id` | bigint | 5000 | 5001 | 5002 | 5003 | 5004 |
| `code` | character varying(160) | IT-HW-LAP-001 | IT-HW-DSK-002 | IT-HW-MON-003 | IT-HW-DCK-004 | IT-HW-PER-005 |
| `description` | character varying(240) | Laptops | Desktops and workstations | Monitors | Docking stations | Keyboards and mice |
| `enabled` | boolean | True | True | True | True | True |

#### `public.ref_ccid`

826 row(s) · 14 column(s)

Ordered by `ccid`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `ccid` | bigint | 12000 | 12001 | 12002 | 12003 | 12004 |
| `concatenated` | character varying(100) | 01-000-1010-0000 | 01-000-1020-0000 | 01-000-1030-0000 | 01-000-1110-0000 | 01-000-1210-0000 |
| `segment1` | character varying(25) | 01 | 01 | 01 | 01 | 01 |
| `segment2` | character varying(25) | 000 | 000 | 000 | 000 | 000 |
| `segment3` | character varying(25) | 1010 | 1020 | 1030 | 1110 | 1210 |
| `segment4` | character varying(25) | 0000 | 0000 | 0000 | 0000 | 0000 |
| `account_type` | character varying(1) | A | A | A | A | A |
| `enabled` | boolean | True | True | True | True | True |
| `company_desc` | character varying(240) | ACSE Corp (US) | ACSE Corp (US) | ACSE Corp (US) | ACSE Corp (US) | ACSE Corp (US) |
| `cost_centre_desc` | character varying(240) | No cost centre | No cost centre | No cost centre | No cost centre | No cost centre |
| `account_desc` | character varying(240) | Cash - operating | Cash - payroll | Petty cash | Short-term investments | Trade receivables |
| `segments` | character varying(25)[] | ["01", "000", "1010", "0000"] | ["01", "000", "1020", "0000"] | ["01", "000", "1030", "0000"] | ["01", "000", "1110", "0000"] | ["01", "000", "1210", "0000"] |
| `natural_account` | character varying(25) | 1010 | 1020 | 1030 | 1110 | 1210 |

Empty in these rows: `end_date_active`

#### `public.ref_currency`

10 row(s) · 5 column(s)

Ordered by `currency_code`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `currency_code` | character varying(15) | AED | AUD | CAD | CHF | EUR |
| `symbol` | character varying(12) | AED | $ | $ | CHF | € |
| `precision` | integer | 2 | 2 | 2 | 2 | 2 |
| `territory` | character varying(2) | AE | AU | CA | CH |  |
| `enabled` | boolean | True | True | True | True | True |

#### `public.ref_distribution_set`

0 row(s) · 6 column(s)

*Empty.* Columns: `distribution_set_id`, `name`, `description`, `org_id`, `enabled`, `lines`

#### `public.ref_gl_period`

54 row(s) · 5 column(s)

Ordered by `ledger_id`, `period_name`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `ledger_id` | bigint | 2021 | 2021 | 2021 | 2021 | 2021 |
| `period_name` | character varying(15) | APR-25 | APR-26 | AUG-25 | AUG-26 | DEC-24 |
| `start_date` | date | 2025-04-01 | 2026-04-01 | 2025-08-01 | 2026-08-01 | 2024-12-01 |
| `end_date` | date | 2025-04-30 | 2026-04-30 | 2025-08-31 | 2026-08-31 | 2024-12-31 |
| `closing_status` | character varying(1) | C | C | C | O | C |

#### `public.ref_lookup`

0 row(s) · 5 column(s)

*Empty.* Columns: `lookup_type`, `lookup_code`, `meaning`, `description`, `enabled`

#### `public.ref_operating_unit`

2 row(s) · 10 column(s)

Ordered by `org_id`.

| Column | Type | Row 1 | Row 2 |
|---|---|---|---|
| `org_id` | bigint | 204 | 458 |
| `name` | character varying(240) | ACSE US OU | ACSE India OU |
| `short_code` | character varying(30) | US | IN |
| `ledger_id` | bigint | 2021 | 2022 |
| `ledger_name` | character varying(100) | ACSE US Primary | ACSE India Primary |
| `currency_code` | character varying(15) | USD | INR |
| `chart_of_accounts_id` | bigint | 50328 | 50328 |
| `country` | character varying(60) | US | IN |
| `bill_to_text` | text | 2500 Ross Ave, Dallas, TX, 75201, US | Survey No 12, Hinjewadi Phase 1, Pune, Maharashtra, 411057, IN |

Empty in these rows: `date_to`

#### `public.ref_payment_method`

0 row(s) · 4 column(s)

*Empty.* Columns: `payment_method_code`, `name`, `description`, `enabled`

#### `public.ref_supplier`

162 row(s) · 17 column(s)

Ordered by `vendor_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `vendor_id` | bigint | 30000 | 30001 | 30004 | 30007 | 30008 |
| `vendor_name` | character varying(240) | Flowers Martin and Kelly Inc | Robinson Nguyen and Tate | Cruz PLC Inc | Smith-Bowen Inc | Brooks Lam and Hayes LLC |
| `name_key` | character varying(240) | flowers martin and kelly | robinson nguyen and tate | cruz | smith bowen | brooks lam and hayes |
| `vendor_number` | character varying(30) | 1001 | 1002 | 1003 | 1004 | 1005 |
| `party_id` | bigint | 1020008 | 1020009 | 1020010 | 1020011 | 1020012 |
| `vendor_type` | character varying(30) | SUBSCRIPTION | VENDOR | CONTRACTOR | VENDOR | VENDOR |
| `tax_id` | character varying(30) | 20-6982358 | 86-3876606 | 22-6181620 | 52-6750028 | 40-6085186 |
| `enabled` | boolean | True | True | True | True | True |
| `terms_id` | bigint | 10000 | 10003 | 10006 | 10006 | 10003 |
| `invoice_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `payment_method` | character varying(25) | EFT | EFT | CHECK | EFT | CHECK |
| `pay_group` | character varying(25) | SUBSCRIPTION | STANDARD | STANDARD | STANDARD | STANDARD |
| `po_required` | boolean | False | True | True | True | True |
| `default_cost_centre` | character varying(25) | 320 |  |  |  |  |
| `hold_all_payments` | boolean | False | False | False | False | False |

Empty in these rows: `vendor_name_alt`, `end_date_active`

#### `public.ref_supplier_bank`

225 row(s) · 8 column(s)

Ordered by `ext_bank_account_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `ext_bank_account_id` | bigint | 50000 | 50001 | 50002 | 50003 | 50004 |
| `vendor_id` | bigint | 30000 | 30001 | 30004 | 30004 | 30007 |
| `bank_account_num` | character varying(100) | 971951794469 | 815500140444 | 661245172234 | 966247753058 | 556065725448 |
| `currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `country_code` | character varying(2) | US | US | US | US | US |
| `bank_name` | character varying(360) | First Meridian Bank | Pacific Crest Bank | First Meridian Bank | Lone Star Commerce Bank | First Meridian Bank |

Empty in these rows: `iban`, `end_date`

#### `public.ref_supplier_site`

291 row(s) · 27 column(s)

Ordered by `vendor_site_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `vendor_site_id` | bigint | 7000 | 7001 | 7002 | 7003 | 7004 |
| `vendor_id` | bigint | 30000 | 30001 | 30001 | 30004 | 30007 |
| `vendor_site_code` | character varying(15) | JACQUELINE-HQ | EAST-LYDIA-HQ | JULIECHEST | RICESIDE-HQ | TERESABURG-HQ |
| `org_id` | bigint | 204 | 204 | 204 | 204 | 204 |
| `address` | text | 327 Nelson Route, Jacquelineland, IL, 90699, US | 1395 Diana Locks Suite 242, East Lydiamouth, MN, 32826, US | 3287 Katelyn Wall Apt. 226, Juliechester, NY, 78673, US | 184 Rodriguez Mews, Riceside, GA, 21231, US | 489 Eric Track, Teresaburgh, OH, 21675, US |
| `address_line1` | character varying(240) | 327 Nelson Route | 1395 Diana Locks Suite 242 | 3287 Katelyn Wall Apt. 226 | 184 Rodriguez Mews | 489 Eric Track |
| `city` | character varying(60) | Jacquelineland | East Lydiamouth | Juliechester | Riceside | Teresaburgh |
| `state` | character varying(150) | IL | MN | NY | GA | OH |
| `zip` | character varying(20) | 90699 | 32826 | 78673 | 21231 | 21675 |
| `country` | character varying(25) | US | US | US | US | US |
| `email_address` | text | invoices@flowers-martin-and-kelly.example | accounts@robinson-nguyen-and-tate.example | billing@robinson-nguyen-and-tate.example | ar@cruz.example | billing@smith-bowen.example |
| `remittance_email` | text | remit@flowers-martin-and-kelly.example | remit@robinson-nguyen-and-tate.example | remit@robinson-nguyen-and-tate.example | remit@cruz.example | remit@smith-bowen.example |
| `email_domains` | text[] | ["flowers-martin-and-kelly.example"] | ["robinson-nguyen-and-tate.example"] | ["robinson-nguyen-and-tate.example"] | ["cruz.example"] | ["smith-bowen.example"] |
| `pay_site` | boolean | True | True | True | True | True |
| `purchasing_site` | boolean | True | True | True | True | True |
| `primary_pay_site` | boolean | True | True | False | True | True |
| `terms_id` | bigint | 10000 | 10003 | 10003 | 10006 | 10006 |
| `invoice_currency_code` | character varying(15) | USD | USD | USD | USD | USD |
| `tolerance_id` | bigint | 3 | 1 | 1 | 3 | 1 |
| `match_option` | character varying(25) | P | R | P | P | P |
| `liability_ccid` | bigint | 12027 | 12027 | 12027 | 12027 | 12027 |

Empty in these rows: `inactive_date`, `payment_method`, `pay_group`, `payment_currency_code`, `terms_date_basis`, `distribution_set_id`

#### `public.ref_sync_run`

5 row(s) · 7 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `started_at` | timestamp with time zone | 2026-09-28 13:52:57+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-30 07:23:25+00:00 | 2026-10-03 11:34:10+00:00 | 2026-10-28 02:00:00+00:00 |
| `finished_at` | timestamp with time zone | 2026-09-28 13:52:58+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-30 07:23:25+00:00 | 2026-10-03 11:34:10+00:00 | 2026-10-28 02:00:00+00:00 |
| `status` | character varying(20) | ok | ok | ok | ok | ok |
| `counts` | jsonb | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… |
| `triggered_by` | character varying(100) | migrate | cli | admin-ui | admin-ui | nightly |

Empty in these rows: `error`

#### `public.ref_tax_rate`

15 row(s) · 6 column(s)

Ordered by `tax_rate_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `tax_rate_id` | bigint | 10000 | 10001 | 10002 | 10003 | 10004 |
| `tax_rate_code` | character varying(150) | US SALES EXEMPT | US SALES 6% | US SALES 7.25% | US SALES 8% | US SALES 8.25% |
| `tax_regime_code` | character varying(30) | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX |
| `tax` | character varying(30) | SALES TAX | SALES TAX | SALES TAX | SALES TAX | SALES TAX |
| `percentage_rate` | numeric | 0 | 6 | 7.25 | 8 | 8.25 |
| `active` | boolean | True | True | True | True | True |

#### `public.ref_terms`

12 row(s) · 9 column(s)

Ordered by `term_id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `term_id` | bigint | 10000 | 10001 | 10002 | 10003 | 10004 |
| `name` | character varying(50) | IMMEDIATE | 7 NET | 10 NET | 15 NET | 30 NET |
| `description` | character varying(240) | Due upon receipt | Net 7 days | Net 10 days | Net 15 days | Net 30 days |
| `enabled` | boolean | True | True | True | True | True |
| `due_days` | integer | 0 | 7 | 10 | 15 | 30 |
| `installments` | integer | 1 | 1 | 1 | 1 | 1 |

Empty in these rows: `due_day_of_month`, `discount_percent`, `discount_days`

#### `public.ref_tolerance`

3 row(s) · 5 column(s)

Ordered by `tolerance_id`.

| Column | Type | Row 1 | Row 2 | Row 3 |
|---|---|---|---|---|
| `tolerance_id` | bigint | 1 | 2 | 3 |
| `name` | character varying(255) | Standard | Strict | Services |
| `price_tolerance` | numeric | 2 | 0 | 5 |
| `quantity_tolerance` | numeric | 0 | 0 | 10 |
| `qty_received_tolerance` | numeric | 0 | 0 | 10 |

#### `public.ref_uom`

15 row(s) · 4 column(s)

Ordered by `unit_of_measure`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `unit_of_measure` | character varying(25) | Box | Day | Dozen | Each | Gram |
| `uom_code` | character varying(3) | BX | DAY | DZ | Ea | G |
| `uom_class` | character varying(10) | Quantity | Time | Quantity | Quantity | Weight |

Empty in these rows: `disable_date`

#### `public.review_task`

2,389 row(s) · 11 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | uuid | 0029807a-b0ac-45b0-93b2-d74b9a309630 | 0060fd47-8f92-4f5b-982a-a01114ba6ee4 | 00652efb-946b-496e-9cd3-48ca42f642ea | 0074d510-4f53-4130-bc02-d2b652ed36a3 | 0075a15a-ada2-4c77-9bd8-feeeaf8cdbab |
| `document_id` | uuid | 42dcbc01-d61e-42c5-a961-15cce326ac2d | 3786777a-2be5-49ec-896b-64f85fe23c09 | c43d010a-31be-493d-bb69-32672bcbe50c | 30500710-b517-4d8b-b6eb-2dae70618227 | 37b6e20f-b36a-4ce3-bf35-62d199585279 |
| `reason_codes` | jsonb | ["GL_REVIEW"] | ["GL_REVIEW"] | [] | ["GL_REVIEW"] | ["GL_REVIEW"] |
| `summary` | text | GL line 1 (1 Gbps Dedicated Internet Reserved): 11-520-6470-0000 - 13… | GL line 1 (Load Balancing Data Transfer Standard): 11-510-6420-0000 -… | PO 4500162: line 1 -> PO line 1 (score) GL: line 1: 01-000-1670-0000 … | GL line 1 (500 Mbps Dedicated Internet On-Demand): 01-520-6470-0000 -… | GL line 1 (Event Guard Services Annual): 01-320-6160-0000 - 127 of 13… |
| `suggested_action` | character varying(50) | confirm_gl_accounts | confirm_gl_accounts | approve | confirm_gl_accounts | confirm_gl_accounts |
| `status` | character varying(20) | done | done | open | done | done |
| `resolved_by` | character varying(100) | agents | agents |  | agents | agents |
| `created_at` | timestamp with time zone | 2026-09-29 06:12:27+00:00 | 2026-09-29 06:12:37+00:00 | 2026-10-11 11:04:15+00:00 | 2026-09-29 06:11:21+00:00 | 2026-09-29 06:13:06+00:00 |
| `resolved_at` | timestamp with time zone | 2026-09-29 06:17:02+00:00 | 2026-09-29 06:16:58+00:00 |  | 2026-09-29 06:16:54+00:00 | 2026-09-29 06:16:58+00:00 |

Empty in these rows: `email_message_id`, `resolution`

#### `public.submission`

0 row(s) · 14 column(s)

*Empty.* Columns: `id`, `invoice_version_id`, `idempotency_key`, `method`, `group_id`, `oracle_request_id`, `oracle_invoice_id`, `status`, `oracle_errors`, `created_at`, `updated_at`, `interface_invoice_id`, `oracle_holds`, `polls`

#### `public.validation_result`

50,382 row(s) · 10 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `invoice_version_id` | uuid | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 |
| `run_no` | integer | 1 | 1 | 1 | 1 | 1 |
| `rule_id` | character varying(20) | C1 | C2 | C3 | C4 | C5 |
| `rule_name` | character varying(100) | Required fields present | Line maths | Lines add up to subtotal | Tax maths | Grand total |
| `result` | character varying(10) | pass | pass | pass | pass | pass |
| `message` | text |  | 2 line(s) checked |  |  |  |
| `field_paths` | jsonb | [] | [] | [] | [] | [] |
| `created_at` | timestamp with time zone | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 |

Empty in these rows: `details`

#### `public.value_map`

33 row(s) · 11 column(s)

Ordered by `id`.

| Column | Type | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|---|
| `id` | bigint | 1 | 2 | 3 | 4 | 5 |
| `map_type` | character varying(30) | terms | terms | terms | terms | terms |
| `source_value` | text | Due upon receipt | Due on receipt | Payable on receipt | Immediate | Cash on delivery |
| `source_key` | text | due upon receipt | due on receipt | payable on receipt | immediate | cash on delivery |
| `oracle_value` | text | IMMEDIATE | IMMEDIATE | IMMEDIATE | IMMEDIATE | IMMEDIATE |
| `status` | character varying(20) | active | active | active | active | active |
| `created_by` | character varying(100) | seed | seed | seed | seed | seed |
| `approved_by` | character varying(100) | seed | seed | seed | seed | seed |
| `created_at` | timestamp with time zone | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 |

Empty in these rows: `vendor_id`, `oracle_id`

#### `public.value_map_proposal`

0 row(s) · 13 column(s)

*Empty.* Columns: `id`, `map_type`, `source_value`, `source_key`, `vendor_id`, `oracle_value`, `oracle_id`, `document_id`, `status`, `proposed_by`, `decided_by`, `created_at`, `decided_at`
