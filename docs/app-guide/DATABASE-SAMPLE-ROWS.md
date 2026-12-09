# Database Sample Rows

The first 5 rows of every table, from the **synthetic** databases (generated 2026-12-09 12:25). All values are made
up, so this file is safe to share. The running app uses the client replica instead; its rows are in the
git-ignored `client-data/` folder.

- **Mock Oracle EBS**: the dummy Oracle, same tables and columns as Oracle EBS R12.
- **Application**: the app's own tables.

Each table is shown sideways: one line per column, one column per row. Left out to keep it short: Oracle's
standard WHO columns (`created_by`, `creation_date`, ...), columns that are empty in all 5 rows, empty
tables, and the job-queue and checkpoint tables that libraries create. Long values are cut at 70
characters. Regenerate with `tools/db_sample_rows.py`.

## Tables and row counts

### Mock Oracle EBS

| Table | Rows |
|---|---:|
| `ap.ap_distribution_set_lines_all` | 0 |
| `ap.ap_distribution_sets_all` | 0 |
| `ap.ap_holds_all` | 150 |
| `ap.ap_interface_rejections` | 0 |
| `ap.ap_invoice_distributions_all` | 21,140 |
| `ap.ap_invoice_lines_all` | 21,140 |
| `ap.ap_invoice_lines_interface` | 11 |
| `ap.ap_invoices_all` | 6,015 |
| `ap.ap_invoices_interface` | 4 |
| `ap.ap_supplier_sites_all` | 291 |
| `ap.ap_suppliers` | 162 |
| `ap.ap_terms_lines` | 13 |
| `ap.ap_terms_tl` | 12 |
| `ap.ap_tolerance_templates` | 3 |
| `fnd.fnd_concurrent_programs` | 3 |
| `fnd.fnd_concurrent_requests` | 4 |
| `fnd.fnd_currencies` | 10 |
| `fnd.fnd_flex_value_sets` | 4 |
| `fnd.fnd_flex_values` | 151 |
| `fnd.fnd_flex_values_tl` | 151 |
| `fnd.fnd_id_flex_segments` | 4 |
| `fnd.fnd_id_flex_structures` | 1 |
| `fnd.fnd_lookup_values` | 51 |
| `fnd.fnd_user` | 8 |
| `gl.gl_code_combinations` | 826 |
| `gl.gl_daily_rates` | 25,092 |
| `gl.gl_ledgers` | 2 |
| `gl.gl_period_statuses` | 108 |
| `hr.hr_all_organization_units` | 5 |
| `hr.hr_locations_all` | 12 |
| `hr.hr_organization_information` | 8 |
| `hr.per_all_people_f` | 35 |
| `hz.hz_parties` | 170 |
| `iby.iby_account_owners` | 225 |
| `iby.iby_ext_bank_accounts` | 225 |
| `iby.iby_payment_methods_b` | 3 |
| `iby.iby_payment_methods_tl` | 3 |
| `inv.mtl_categories_b` | 60 |
| `inv.mtl_categories_tl` | 60 |
| `inv.mtl_item_categories` | 874 |
| `inv.mtl_system_items_b` | 874 |
| `inv.mtl_units_of_measure_tl` | 15 |
| `po.po_agents` | 15 |
| `po.po_distributions_all` | 3,149 |
| `po.po_headers_all` | 911 |
| `po.po_line_locations_all` | 3,149 |
| `po.po_line_types_b` | 2 |
| `po.po_lines_all` | 3,570 |
| `po.po_releases_all` | 0 |
| `po.rcv_shipment_headers` | 613 |
| `po.rcv_shipment_lines` | 1,801 |
| `po.rcv_transactions` | 3,607 |
| `zx.zx_rates_b` | 15 |

### Application

| Table | Rows |
|---|---:|
| `public.agent_decision` | 9,219 |
| `public.agent_run` | 2,390 |
| `public.alembic_version` | 1 |
| `public.audit_event` | 55,660 |
| `public.checkpoint_blobs` | 32,615 (library table, not shown) |
| `public.checkpoint_migrations` | 10 (library table, not shown) |
| `public.checkpoint_writes` | 74,275 (library table, not shown) |
| `public.checkpoints` | 13,721 (library table, not shown) |
| `public.document` | 4,042 |
| `public.document_status_history` | 22,680 |
| `public.email_attachment` | 1,264 |
| `public.email_message` | 1,264 |
| `public.eval_result` | 37,652 |
| `public.eval_run` | 19 |
| `public.extraction_run` | 2,771 |
| `public.field_evidence` | 137,549 |
| `public.gl_history_line` | 16,754 |
| `public.hold` | 23 |
| `public.invoice_version` | 5,538 |
| `public.page` | 2,885 |
| `public.procrastinate_events` | 116,876 (library table, not shown) |
| `public.procrastinate_jobs` | 38,953 (library table, not shown) |
| `public.procrastinate_periodic_defers` | 6 (library table, not shown) |
| `public.ref_category` | 60 |
| `public.ref_ccid` | 826 |
| `public.ref_currency` | 10 |
| `public.ref_distribution_set` | 0 |
| `public.ref_gl_period` | 54 |
| `public.ref_lookup` | 0 |
| `public.ref_operating_unit` | 2 |
| `public.ref_payment_method` | 0 |
| `public.ref_supplier` | 162 |
| `public.ref_supplier_bank` | 225 |
| `public.ref_supplier_site` | 291 |
| `public.ref_sync_run` | 5 |
| `public.ref_tax_rate` | 15 |
| `public.ref_terms` | 12 |
| `public.ref_tolerance` | 3 |
| `public.ref_uom` | 15 |
| `public.review_task` | 2,389 |
| `public.submission` | 0 |
| `public.validation_result` | 50,382 |
| `public.value_map` | 33 |
| `public.value_map_proposal` | 0 |

## Mock Oracle EBS

### `ap.ap_holds_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `hold_id` | 90000 | 90001 | 90002 | 90003 | 90004 |
| `invoice_id` | 880369 | 880325 | 880531 | 880679 | 880696 |
| `line_location_id` | 331568 | 331360 | 332282 | 332948 | 333004 |
| `hold_lookup_code` | QTY ORD | QTY REC | QTY REC | PRICE | QTY ORD |
| `hold_reason` | Quantity billed exceeds quantity ordered | Quantity billed exceeds quantity received | Quantity billed exceeds quantity received | Invoice price exceeds purchase order price | Quantity billed exceeds quantity ordered |
| `hold_date` | 2026-06-17 00:00:00 | 2024-12-13 00:00:00 | 2026-01-01 00:00:00 | 2025-09-10 00:00:00 | 2025-08-16 00:00:00 |
| `held_by` | 5 | 5 | 5 | 5 | 5 |
| `release_lookup_code` | VARIANCE CORRECTED | VARIANCE CORRECTED | VARIANCE CORRECTED | VARIANCE CORRECTED | VARIANCE CORRECTED |
| `release_reason` | Variance corrected | Variance corrected | Variance corrected | Variance corrected | Variance corrected |
| `status_flag` | R | R | R | R | R |
| `org_id` | 204 | 204 | 204 | 204 | 204 |

### `ap.ap_invoice_distributions_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `invoice_distribution_id` | 3200000 | 3200001 | 3200002 | 3200003 | 3200004 |
| `invoice_id` | 880000 | 880001 | 880001 | 880002 | 880002 |
| `invoice_line_number` | 1 | 1 | 2 | 1 | 2 |
| `distribution_line_number` | 1 | 1 | 1 | 1 | 1 |
| `line_type_lookup_code` | ITEM | ITEM | ITEM | ITEM | ITEM |
| `amount` | 2117.33 | 2134.33 | 398.40 | 2151.33 | 121.77 |
| `description` | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Simple Storage Service - US East | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | AWS Data Transfer - US East |
| `accounting_date` | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-06-01 00:00:00 |
| `period_name` | AUG-26 | JUL-26 | JUL-26 | JUN-26 | JUN-26 |
| `dist_code_combination_id` | 12579 | 12579 | 12580 | 12579 | 12579 |
| `match_status_flag` | A | A | A | A | A |
| `posted_flag` | Y | Y | Y | Y | Y |
| `accrual_posted_flag` | Y | Y | Y | Y | Y |
| `org_id` | 204 | 204 | 204 | 204 | 204 |
| `set_of_books_id` | 2021 | 2021 | 2021 | 2021 | 2021 |

### `ap.ap_invoice_lines_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `invoice_id` | 880000 | 880001 | 880001 | 880002 | 880002 |
| `line_number` | 1 | 1 | 2 | 1 | 2 |
| `line_type_lookup_code` | ITEM | ITEM | ITEM | ITEM | ITEM |
| `line_source` | MANUAL LINE ENTRY | MANUAL LINE ENTRY | MANUAL LINE ENTRY | MANUAL LINE ENTRY | MANUAL LINE ENTRY |
| `org_id` | 204 | 204 | 204 | 204 | 204 |
| `description` | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Simple Storage Service - US East | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | AWS Data Transfer - US East |
| `amount` | 2117.33 | 2134.33 | 398.40 | 2151.33 | 121.77 |
| `match_type` | NOT_MATCHED | NOT_MATCHED | NOT_MATCHED | NOT_MATCHED | NOT_MATCHED |
| `accounting_date` | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-06-01 00:00:00 |
| `period_name` | AUG-26 | JUL-26 | JUL-26 | JUN-26 | JUN-26 |
| `default_dist_ccid` | 12579 | 12579 | 12580 | 12579 | 12579 |
| `generate_dists` | D | D | D | D | D |
| `discarded_flag` | N | N | N | N | N |
| `cancelled_flag` | N | N | N | N | N |
| `set_of_books_id` | 2021 | 2021 | 2021 | 2021 | 2021 |

### `ap.ap_invoice_lines_interface`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `invoice_id` | 500000 | 500000 | 500000 | 500001 | 500001 |
| `invoice_line_id` | 800000 | 800001 | 800002 | 800003 | 800004 |
| `line_number` | 1 | 2 | 3 | 1 | 2 |
| `line_type_lookup_code` | ITEM | ITEM | TAX | ITEM | ITEM |
| `amount` | 474226.26 | 321128.61 | 143163.88 | 6407.22 | 31.75 |
| `description` | Business Hours Guard Services On-Demand | Event Guard Services Reserved | Tax GST 18% | Aruba CX 9913 Switch Compact | Booklet 8572 Printed Brochure Large |
| `quantity_invoiced` |  |  |  | 3 | 25 |
| `unit_price` |  |  |  | 2135.74 | 1.27 |
| `unit_of_meas_lookup_code` |  |  |  | Each | Each |
| `po_number` |  |  |  | 4500364 | 4500364 |
| `po_line_number` |  |  |  | 1 | 2 |
| `dist_code_concatenated` | 11-320-6160-0000 | 11-320-6160-0000 |  |  |  |
| `tax_rate_code` |  |  | GST 18% |  |  |
| `org_id` | 458 | 458 | 458 | 204 | 204 |

### `ap.ap_invoices_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `invoice_id` | 880000 | 880001 | 880002 | 880003 | 880004 |
| `invoice_num` | INV-US-2026-88011007 | INV-US-2026-88021014 | INV-US-2026-88031021 | INV-US-2026-88041028 | INV-US-2026-88051035 |
| `vendor_id` | 30300 | 30300 | 30300 | 30300 | 30300 |
| `vendor_site_id` | 7279 | 7279 | 7279 | 7279 | 7279 |
| `org_id` | 204 | 204 | 204 | 204 | 204 |
| `set_of_books_id` | 2021 | 2021 | 2021 | 2021 | 2021 |
| `invoice_type_lookup_code` | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `invoice_date` | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `invoice_received_date` | 2026-08-04 00:00:00 | 2026-07-04 00:00:00 | 2026-06-03 00:00:00 | 2026-05-01 00:00:00 | 2026-04-03 00:00:00 |
| `gl_date` | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `invoice_amount` | 2117.33 | 2532.73 | 2273.10 | 2168.33 | 2562.48 |
| `amount_paid` | 2117.33 | 2532.73 | 2273.10 | 2168.33 | 2562.48 |
| `total_tax_amount` | 0 | 0 | 0 | 0 | 0 |
| `invoice_currency_code` | USD | USD | USD | USD | USD |
| `payment_currency_code` | USD | USD | USD | USD | USD |
| `terms_id` | 10000 | 10000 | 10000 | 10000 | 10000 |
| `terms_date` | 2026-08-01 00:00:00 | 2026-07-01 00:00:00 | 2026-06-01 00:00:00 | 2026-05-01 00:00:00 | 2026-04-01 00:00:00 |
| `description` | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… |
| `source` | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY | MANUAL INVOICE ENTRY |
| `payment_status_flag` | Y | Y | Y | Y | Y |
| `wfapproval_status` | NOT REQUIRED | NOT REQUIRED | NOT REQUIRED | NOT REQUIRED | NOT REQUIRED |
| `approval_status` | APPROVED | APPROVED | APPROVED | APPROVED | APPROVED |
| `pay_group_lookup_code` | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `payment_method_code` | EFT | EFT | EFT | EFT | EFT |
| `accts_pay_code_combination_id` | 12027 | 12027 | 12027 | 12027 | 12027 |
| `party_id` | 1020159 | 1020159 | 1020159 | 1020159 | 1020159 |
| `doc_sequence_value` | 80000 | 80001 | 80002 | 80003 | 80004 |

### `ap.ap_invoices_interface`

| Column | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|
| `invoice_id` | 500000 | 500001 | 500002 | 500003 |
| `invoice_num` | INV-2026-38496 | 82094 | GBA84418 | 79923 |
| `invoice_type_lookup_code` | STANDARD | STANDARD | STANDARD | STANDARD |
| `invoice_date` | 2026-09-20 00:00:00 | 2026-09-21 00:00:00 | 2026-09-15 00:00:00 | 2026-09-28 00:00:00 |
| `gl_date` | 2026-09-20 00:00:00 | 2026-09-21 00:00:00 | 2026-09-15 00:00:00 | 2026-09-28 00:00:00 |
| `po_number` |  | 4500364 |  |  |
| `vendor_id` | 30091 | 30223 | 30212 | 30238 |
| `vendor_site_id` | 7083 | 7206 | 7198 | 7217 |
| `vendor_site_code` | PUNE | JERRYSHIRE-HQ | HILLMOUTH | MILLERFURT-HQ |
| `invoice_amount` | 938518.75 | 6825.31 | 6060.22 | 1849.19 |
| `invoice_currency_code` | INR | USD | GBP | USD |
| `exchange_rate_type` |  |  | Corporate |  |
| `exchange_date` |  |  | 2026-09-15 00:00:00 |  |
| `terms_id` | 10005 | 10008 | 10004 | 10000 |
| `description` | Chana LLC LLP invoice INV-2026-38496 | Riley Butler and Hernandez Inc invoice 82094 | Glover Bennett and Knowles invoice GBA84418 | Fox Ochoa and Adams Inc invoice 79923 |
| `source` | AAP | AAP | AAP | AAP |
| `group_id` | AAP-1000 | AAP-1001 | AAP-1002 | AAP-1003 |
| `request_id` | 7340000 | 7340001 | 7340002 | 7340003 |
| `status` | PROCESSED | PROCESSED | PROCESSED | PROCESSED |
| `org_id` | 458 | 204 | 204 | 204 |
| `calc_tax_during_import_flag` | N | N | N | N |
| `attribute15` | b2d37045-236d-496f-9d96-0c0e754b9f92:3 | 4cd24c88-5bf3-45cc-a6bf-025e6dc9e9dc:3 | 437fc244-44f2-43e9-865d-bab747e37a6f:3 | af37e0d1-4925-4af2-9edd-0b1bd07f0477:3 |

### `ap.ap_supplier_sites_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `vendor_site_id` | 7000 | 7001 | 7002 | 7003 | 7004 |
| `vendor_id` | 30000 | 30001 | 30001 | 30004 | 30007 |
| `vendor_site_code` | JACQUELINE-HQ | EAST-LYDIA-HQ | JULIECHEST | RICESIDE-HQ | TERESABURG-HQ |
| `org_id` | 204 | 204 | 204 | 204 | 204 |
| `purchasing_site_flag` | Y | Y | Y | Y | Y |
| `pay_site_flag` | Y | Y | Y | Y | Y |
| `primary_pay_site_flag` | Y | Y | N | Y | Y |
| `rfq_only_site_flag` | N | N | N | N | N |
| `address_line1` | 327 Nelson Route | 1395 Diana Locks Suite 242 | 3287 Katelyn Wall Apt. 226 | 184 Rodriguez Mews | 489 Eric Track |
| `city` | Jacquelineland | East Lydiamouth | Juliechester | Riceside | Teresaburgh |
| `state` | IL | MN | NY | GA | OH |
| `zip` | 90699 | 32826 | 78673 | 21231 | 21675 |
| `country` | US | US | US | US | US |
| `area_code` | 670 | 911 | 851 | 711 | 937 |
| `phone` | 425-2081 | 336-6440 | 979-6209 | 503-4309 | 427-7250 |
| `email_address` | invoices@flowers-martin-and-kelly.example | accounts@robinson-nguyen-and-tate.example | billing@robinson-nguyen-and-tate.example | ar@cruz.example | billing@smith-bowen.example |
| `remittance_email` | remit@flowers-martin-and-kelly.example | remit@robinson-nguyen-and-tate.example | remit@robinson-nguyen-and-tate.example | remit@cruz.example | remit@smith-bowen.example |
| `terms_id` | 10000 | 10003 | 10003 | 10006 | 10006 |
| `invoice_currency_code` | USD | USD | USD | USD | USD |
| `payment_currency_code` | USD | USD | USD | USD | USD |
| `pay_group_lookup_code` | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `payment_method_lookup_code` | EFT | EFT | EFT | EFT | EFT |
| `match_option` | P | R | P | P | P |
| `tolerance_id` | 3 | 1 | 1 | 3 | 1 |
| `accts_pay_code_combination_id` | 12027 | 12027 | 12027 | 12027 | 12027 |
| `prepay_code_combination_id` | 12008 | 12008 | 12008 | 12008 | 12008 |
| `hold_all_payments_flag` | N | N | N | N | N |

### `ap.ap_suppliers`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `vendor_id` | 30000 | 30001 | 30004 | 30007 | 30008 |
| `vendor_name` | Flowers Martin and Kelly Inc | Robinson Nguyen and Tate | Cruz PLC Inc | Smith-Bowen Inc | Brooks Lam and Hayes LLC |
| `segment1` | 1001 | 1002 | 1003 | 1004 | 1005 |
| `party_id` | 1020008 | 1020009 | 1020010 | 1020011 | 1020012 |
| `vendor_type_lookup_code` | SUBSCRIPTION | VENDOR | CONTRACTOR | VENDOR | VENDOR |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `summary_flag` | N | N | N | N | N |
| `one_time_flag` | N | N | N | N | N |
| `num_1099` | 20-6982358 | 86-3876606 | 22-6181620 | 52-6750028 | 40-6085186 |
| `terms_id` | 10000 | 10003 | 10006 | 10006 | 10003 |
| `terms_date_basis` | Invoice | Invoice | Invoice | Invoice | Invoice |
| `pay_group_lookup_code` | SUBSCRIPTION | STANDARD | STANDARD | STANDARD | STANDARD |
| `invoice_currency_code` | USD | USD | USD | USD | USD |
| `payment_currency_code` | USD | USD | USD | USD | USD |
| `payment_method_lookup_code` | EFT | EFT | CHECK | EFT | CHECK |
| `match_option` | P | P | P | P | P |
| `receipt_required_flag` | N | Y | N | Y | Y |
| `inspection_required_flag` | N | N | N | N | N |
| `hold_all_payments_flag` | N | N | N | N | N |
| `hold_future_payments_flag` | N | N | N | N | N |
| `start_date_active` | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 |
| `attribute_category` | ACSE | ACSE | ACSE | ACSE | ACSE |
| `attribute1` | N | Y | Y | Y | Y |
| `attribute2` | 320 |  |  |  |  |

### `ap.ap_terms_lines`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `term_id` | 10000 | 10001 | 10002 | 10003 | 10004 |
| `sequence_num` | 1 | 1 | 1 | 1 | 1 |
| `due_percent` | 100 | 100 | 100 | 100 | 100 |
| `due_days` | 0 | 7 | 10 | 15 | 30 |

### `ap.ap_terms_tl`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `term_id` | 10000 | 10001 | 10002 | 10003 | 10004 |
| `language` | US | US | US | US | US |
| `source_lang` | US | US | US | US | US |
| `name` | IMMEDIATE | 7 NET | 10 NET | 15 NET | 30 NET |
| `description` | Due upon receipt | Net 7 days | Net 10 days | Net 15 days | Net 30 days |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `type` | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `rank` | 1 | 2 | 3 | 4 | 5 |
| `start_date_active` | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 |

### `ap.ap_tolerance_templates`

| Column | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| `tolerance_id` | 1 | 2 | 3 |
| `tolerance_name` | Standard | Strict | Services |
| `tolerance_type` | GOODS | GOODS | SERVICES |
| `description` | Standard goods tolerance | No tolerance | Services tolerance |
| `price_tolerance` | 2 | 0 | 5 |
| `quantity_tolerance` | 0 | 0 | 10 |
| `qty_received_tolerance` | 0 | 0 | 10 |

### `fnd.fnd_concurrent_programs`

| Column | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| `application_id` | 200 | 200 | 201 |
| `concurrent_program_id` | 10653 | 10708 | 32263 |
| `concurrent_program_name` | APXIIMPT | APPRVL | RVCTP |
| `user_concurrent_program_name` | Payables Open Interface Import | Invoice Validation | Receiving Transaction Processor |
| `enabled_flag` | Y | Y | Y |

### `fnd.fnd_concurrent_requests`

| Column | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|
| `request_id` | 7340000 | 7340001 | 7340002 | 7340003 |
| `program_application_id` | 200 | 200 | 200 | 200 |
| `concurrent_program_id` | 10653 | 10653 | 10653 | 10653 |
| `phase_code` | C | C | C | C |
| `status_code` | C | C | C | C |
| `description` | AAP b2d37045-236d-496f-9d96-0c0e754b9f92:3 | AAP 4cd24c88-5bf3-45cc-a6bf-025e6dc9e9dc:3 | AAP 437fc244-44f2-43e9-865d-bab747e37a6f:3 | AAP af37e0d1-4925-4af2-9edd-0b1bd07f0477:3 |
| `argument_text` | 458, AAP, AAP-1000 | 204, AAP, AAP-1001 | 204, AAP, AAP-1002 | 204, AAP, AAP-1003 |
| `argument1` | 458 | 204 | 204 | 204 |
| `argument2` | AAP | AAP | AAP | AAP |
| `argument3` | AAP-1000 | AAP-1001 | AAP-1002 | AAP-1003 |
| `requested_by` | 1318 | 1318 | 1318 | 1318 |
| `request_date` | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `requested_start_date` | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `actual_start_date` | 2026-09-28 17:17:49 | 2026-09-30 09:48:59 | 2026-09-30 09:49:28 | 2026-09-30 09:49:47 |
| `actual_completion_date` | 2026-09-28 17:17:51 | 2026-09-30 09:49:01 | 2026-09-30 09:49:38 | 2026-09-30 09:49:48 |
| `completion_text` | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 | Normal completion. Invoices processed: 1, rejected: 0, holds placed: 0 |
| `org_id` | 458 | 204 | 204 | 204 |

### `fnd.fnd_currencies`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `currency_code` | AED | AUD | CAD | CHF | EUR |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `currency_flag` | Y | Y | Y | Y | Y |
| `issuing_territory_code` | AE | AU | CA | CH |  |
| `precision` | 2 | 2 | 2 | 2 | 2 |
| `extended_precision` | 5 | 5 | 5 | 5 | 5 |
| `symbol` | AED | $ | $ | CHF | € |
| `start_date_active` | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 |

### `fnd.fnd_flex_value_sets`

| Column | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|
| `flex_value_set_id` | 1002000 | 1002001 | 1002002 | 1002003 |
| `flex_value_set_name` | ACSE_COMPANY | ACSE_COST_CENTRE | ACSE_ACCOUNT | ACSE_SUBACCOUNT |
| `validation_type` | I | I | I | I |
| `format_type` | C | C | C | C |
| `maximum_size` | 2 | 3 | 4 | 4 |
| `description` | ACSE_COMPANY | ACSE_COST_CENTRE | ACSE_ACCOUNT | ACSE_SUBACCOUNT |

### `fnd.fnd_flex_values`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `flex_value_id` | 110000 | 110001 | 110002 | 110003 | 110004 |
| `flex_value_set_id` | 1002000 | 1002000 | 1002000 | 1002001 | 1002001 |
| `flex_value` | 01 | 02 | 11 | 000 | 100 |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `summary_flag` | N | N | N | N | N |
| `compiled_value_attributes` | Y Y | Y Y | Y Y | Y Y | Y Y |

### `fnd.fnd_flex_values_tl`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `flex_value_id` | 110000 | 110001 | 110002 | 110003 | 110004 |
| `language` | US | US | US | US | US |
| `source_lang` | US | US | US | US | US |
| `description` | ACSE Corp (US) | ACSE Services LLC (US) | ACSE India Pvt Ltd | No cost centre | Executive office |
| `flex_value_meaning` | 01 | 02 | 11 | 000 | 100 |

### `fnd.fnd_id_flex_segments`

| Column | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|
| `application_id` | 101 | 101 | 101 | 101 |
| `id_flex_code` | GL# | GL# | GL# | GL# |
| `id_flex_num` | 50328 | 50328 | 50328 | 50328 |
| `application_column_name` | SEGMENT1 | SEGMENT2 | SEGMENT3 | SEGMENT4 |
| `segment_name` | Company | Cost Centre | Account | Sub-account |
| `segment_num` | 1 | 2 | 3 | 4 |
| `flex_value_set_id` | 1002000 | 1002001 | 1002002 | 1002003 |
| `enabled_flag` | Y | Y | Y | Y |
| `display_flag` | Y | Y | Y | Y |

### `fnd.fnd_id_flex_structures`

| Column | Row 1 |
|---|---|
| `application_id` | 101 |
| `id_flex_code` | GL# |
| `id_flex_num` | 50328 |
| `id_flex_structure_code` | ACSE_ACCOUNTING_FLEX |
| `id_flex_structure_name` | ACSE Accounting Flex |
| `concatenated_segment_delimiter` | - |
| `enabled_flag` | Y |

### `fnd.fnd_lookup_values`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `lookup_type` | HOLD CODE | HOLD CODE | HOLD CODE | HOLD CODE | HOLD CODE |
| `language` | US | US | US | US | US |
| `lookup_code` | AMOUNT | AWAITING RECEIPT | DIST VARIANCE | MAX SHIP AMOUNT | PRICE |
| `meaning` | Amount | Awaiting Receipt | Dist Variance | Max Ship Amount | Price |
| `description` | Invoice amount exceeds the hold limit | Held until goods are received | Distribution total does not equal line amount | Shipment amount over tolerance | Invoice price exceeds purchase order price |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `start_date_active` | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 |
| `source_lang` | US | US | US | US | US |
| `security_group_id` | 0 | 0 | 0 | 0 | 0 |
| `view_application_id` | 200 | 200 | 200 | 200 | 200 |

### `fnd.fnd_user`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `user_id` | 0 | 1100 | 1101 | 1102 | 1103 |
| `user_name` | SYSADMIN | DJOHNSON | JWALKER | JRHODES | PMILLER |
| `description` | System Administrator | AP Clerk Danielle Johnson | AP Clerk Joshua Walker | AP Clerk Jill Rhodes | AP Clerk Patricia Miller |
| `email_address` |  | danielle.johnson@acse.local | joshua.walker@acse.local | jill.rhodes@acse.local | patricia.miller@acse.local |
| `start_date` | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 | 2000-01-01 00:00:00 |

### `gl.gl_code_combinations`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `code_combination_id` | 12000 | 12001 | 12002 | 12003 | 12004 |
| `chart_of_accounts_id` | 50328 | 50328 | 50328 | 50328 | 50328 |
| `account_type` | A | A | A | A | A |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `summary_flag` | N | N | N | N | N |
| `detail_posting_allowed_flag` | Y | Y | Y | Y | Y |
| `detail_budgeting_allowed_flag` | Y | Y | Y | Y | Y |
| `start_date_active` | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `segment1` | 01 | 01 | 01 | 01 | 01 |
| `segment2` | 000 | 000 | 000 | 000 | 000 |
| `segment3` | 1010 | 1020 | 1030 | 1110 | 1210 |
| `segment4` | 0000 | 0000 | 0000 | 0000 | 0000 |

### `gl.gl_daily_rates`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `from_currency` | AED | AED | AED | AED | AED |
| `to_currency` | INR | INR | INR | INR | INR |
| `conversion_date` | 2024-09-28 00:00:00 | 2024-09-29 00:00:00 | 2024-09-30 00:00:00 | 2024-10-01 00:00:00 | 2024-10-02 00:00:00 |
| `conversion_type` | Corporate | Corporate | Corporate | Corporate | Corporate |
| `conversion_rate` | 22.681141 | 22.706725 | 22.752828 | 22.874704 | 22.987647 |
| `status_code` | C | C | C | C | C |

### `gl.gl_ledgers`

| Column | Row 1 | Row 2 |
|---|---|---|
| `ledger_id` | 2021 | 2022 |
| `name` | ACSE US Primary | ACSE India Primary |
| `short_name` | ACSE_US | ACSE_IN |
| `description` | ACSE US Primary ledger | ACSE India Primary ledger |
| `ledger_category_code` | PRIMARY | PRIMARY |
| `object_type_code` | L | L |
| `chart_of_accounts_id` | 50328 | 50328 |
| `currency_code` | USD | INR |
| `period_set_name` | ACSE Calendar | ACSE Calendar |
| `accounted_period_type` | Month | Month |

### `gl.gl_period_statuses`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `application_id` | 101 | 101 | 101 | 101 | 101 |
| `ledger_id` | 2021 | 2021 | 2021 | 2021 | 2021 |
| `set_of_books_id` | 2021 | 2021 | 2021 | 2021 | 2021 |
| `period_name` | APR-25 | APR-26 | AUG-25 | AUG-26 | DEC-24 |
| `closing_status` | C | C | C | O | C |
| `start_date` | 2025-04-01 00:00:00 | 2026-04-01 00:00:00 | 2025-08-01 00:00:00 | 2026-08-01 00:00:00 | 2024-12-01 00:00:00 |
| `end_date` | 2025-04-30 00:00:00 | 2026-04-30 00:00:00 | 2025-08-31 00:00:00 | 2026-08-31 00:00:00 | 2024-12-31 00:00:00 |
| `period_type` | Month | Month | Month | Month | Month |
| `period_year` | 2025 | 2026 | 2025 | 2026 | 2024 |
| `period_num` | 4 | 4 | 8 | 8 | 12 |
| `quarter_num` | 2 | 2 | 3 | 3 | 4 |
| `adjustment_period_flag` | N | N | N | N | N |
| `effective_period_num` | 20250004 | 20260004 | 20250008 | 20260008 | 20240012 |

### `hr.hr_all_organization_units`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `organization_id` | 81 | 204 | 207 | 458 | 609 |
| `business_group_id` | 81 | 81 | 81 | 81 | 81 |
| `name` | ACSE Business Group | ACSE US OU | ACSE US Main Warehouse | ACSE India OU | ACSE Pune Warehouse |
| `type` | BG | OU | INV | OU | INV |
| `date_from` | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `location_id` | 14000 | 14000 | 14000 | 14006 | 14006 |
| `internal_external_flag` | INT | INT | INT | INT | INT |

### `hr.hr_locations_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `location_id` | 14000 | 14001 | 14002 | 14003 | 14004 |
| `location_code` | ACSE-DALLAS-HQ | ACSE-AUSTIN | ACSE-CHICAGO-DC | ACSE-NEW-YORK | ACSE-SAN-JOSE |
| `description` | ACSE Dallas | ACSE Austin | ACSE Chicago | ACSE New York | ACSE San Jose |
| `address_line_1` | 2500 Ross Ave | 600 Congress Ave | 4800 S Kildare Ave | 350 5th Ave | 170 W Tasman Dr |
| `town_or_city` | Dallas | Austin | Chicago | New York | San Jose |
| `region_2` | TX | TX | IL | NY | CA |
| `postal_code` | 75201 | 78701 | 60632 | 10118 | 95134 |
| `country` | US | US | US | US | US |
| `ship_to_site_flag` | Y | Y | Y | Y | Y |
| `bill_to_site_flag` | Y | N | N | N | N |
| `receiving_site_flag` | Y | Y | Y | Y | Y |
| `office_site_flag` | Y | Y | Y | Y | Y |
| `inventory_organization_id` | 207 | 207 | 207 | 207 | 207 |
| `business_group_id` | 81 | 81 | 81 | 81 | 81 |

### `hr.hr_organization_information`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `org_information_id` | 30000 | 30001 | 30002 | 30003 | 30004 |
| `organization_id` | 204 | 204 | 458 | 458 | 207 |
| `org_information_context` | CLASS | Operating Unit Information | CLASS | Operating Unit Information | CLASS |
| `org_information1` | OPERATING_UNIT |  | OPERATING_UNIT |  | INV |
| `org_information2` | Y | 23273 | Y | 23274 | Y |
| `org_information3` |  | 2021 |  | 2022 |  |
| `org_information5` |  | US |  | IN |  |

### `hr.per_all_people_f`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `person_id` | 25000 | 25001 | 25002 | 25003 | 25004 |
| `effective_start_date` | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |
| `effective_end_date` | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 | 4712-12-31 00:00:00 |
| `business_group_id` | 81 | 81 | 81 | 81 | 81 |
| `person_type_id` | 6 | 6 | 6 | 6 | 6 |
| `employee_number` | 1000 | 1001 | 1002 | 1003 | 1004 |
| `full_name` | Gonzalez, Anthony | Mangal, Balvan | Gardner, Debra | Shere, Maanas | Lawrence, Jeffrey |
| `first_name` | Anthony | Balvan | Debra | Maanas | Jeffrey |
| `last_name` | Gonzalez | Mangal | Gardner | Shere | Lawrence |
| `email_address` | anthony.gonzalez@acse.local | balvan.mangal@acse.local | debra.gardner@acse.local | maanas.shere@acse.local | jeffrey.lawrence@acse.local |

### `hz.hz_parties`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `party_id` | 1020000 | 1020001 | 1020002 | 1020003 | 1020004 |
| `party_number` | 1020000 | 1020001 | 1020002 | 1020003 | 1020004 |
| `party_name` | First Meridian Bank | Lone Star Commerce Bank | Pacific Crest Bank | Bharat Mercantile Bank | Deccan Co-operative Bank |
| `party_type` | ORGANIZATION | ORGANIZATION | ORGANIZATION | ORGANIZATION | ORGANIZATION |
| `status` | A | A | A | A | A |
| `country` | US | US | US | IN | IN |
| `category_code` | BANK | BANK | BANK | BANK | BANK |

### `iby.iby_account_owners`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `account_owner_id` | 60000 | 60001 | 60002 | 60003 | 60004 |
| `ext_bank_account_id` | 50000 | 50001 | 50002 | 50003 | 50004 |
| `account_owner_party_id` | 1020008 | 1020009 | 1020010 | 1020010 | 1020011 |
| `primary_flag` | Y | Y | Y | Y | Y |

### `iby.iby_ext_bank_accounts`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `ext_bank_account_id` | 50000 | 50001 | 50002 | 50003 | 50004 |
| `bank_id` | 1020000 | 1020002 | 1020000 | 1020001 | 1020000 |
| `branch_id` | 1020000 | 1020002 | 1020000 | 1020001 | 1020000 |
| `bank_account_num` | 971951794469 | 815500140444 | 661245172234 | 966247753058 | 556065725448 |
| `bank_account_name` | Flowers Martin and Kelly Inc | Robinson Nguyen and Tate | Cruz PLC Inc | Cruz PLC Inc | Smith-Bowen Inc |
| `bank_account_type` | CHECKING | CHECKING | CHECKING | CHECKING | CHECKING |
| `currency_code` | USD | USD | USD | USD | USD |
| `country_code` | US | US | US | US | US |
| `start_date` | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 | 2016-01-01 00:00:00 |

### `iby.iby_payment_methods_b`

| Column | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| `payment_method_code` | CHECK | EFT | WIRE |
| `support_bills_payable_flag` | N | N | N |
| `seeded_flag` | Y | Y | Y |

### `iby.iby_payment_methods_tl`

| Column | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| `payment_method_code` | CHECK | EFT | WIRE |
| `language` | US | US | US |
| `source_lang` | US | US | US |
| `payment_method_name` | Check | Electronic | Wire |

### `inv.mtl_categories_b`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `category_id` | 5000 | 5001 | 5002 | 5003 | 5004 |
| `structure_id` | 201 | 201 | 201 | 201 | 201 |
| `segment1` | IT | IT | IT | IT | IT |
| `segment2` | HW | HW | HW | HW | HW |
| `segment3` | LAP | DSK | MON | DCK | PER |
| `segment4` | 001 | 002 | 003 | 004 | 005 |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `summary_flag` | N | N | N | N | N |
| `start_date_active` | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 | 2012-01-01 00:00:00 |

### `inv.mtl_categories_tl`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `category_id` | 5000 | 5001 | 5002 | 5003 | 5004 |
| `language` | US | US | US | US | US |
| `source_lang` | US | US | US | US | US |
| `description` | Laptops | Desktops and workstations | Monitors | Docking stations | Keyboards and mice |

### `inv.mtl_item_categories`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `inventory_item_id` | 150000 | 150000 | 150001 | 150001 | 150002 |
| `organization_id` | 207 | 609 | 207 | 609 | 207 |
| `category_set_id` | 1100000041 | 1100000041 | 1100000041 | 1100000041 | 1100000041 |
| `category_id` | 5000 | 5000 | 5000 | 5000 | 5000 |

### `inv.mtl_system_items_b`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `inventory_item_id` | 150000 | 150000 | 150001 | 150001 | 150002 |
| `organization_id` | 207 | 609 | 207 | 609 | 207 |
| `segment1` | IT-HW--50000 | IT-HW--50000 | IT-HW--50001 | IT-HW--50001 | IT-HW--50002 |
| `description` | LAPTOP, ECO | LAPTOP, ECO | LAPTOP, PRO | LAPTOP, PRO | LAPTOP, SMALL |
| `primary_uom_code` | Ea | Ea | Ea | Ea | Ea |
| `primary_unit_of_measure` | Each | Each | Each | Each | Each |
| `item_type` | P | P | P | P | P |
| `purchasing_item_flag` | Y | Y | Y | Y | Y |
| `inventory_item_flag` | N | N | N | N | N |
| `list_price_per_unit` | 902.02 | 902.02 | 1702.15 | 1702.15 | 843.33 |
| `enabled_flag` | Y | Y | Y | Y | Y |
| `attribute1` | Dell Latitude 9116 Notebook Eco | Dell Latitude 9116 Notebook Eco | Lenovo ThinkPad 8283 Notebook Pro | Lenovo ThinkPad 8283 Notebook Pro | HP EliteBook 7146 Notebook Small |

### `inv.mtl_units_of_measure_tl`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `unit_of_measure` | Box | Day | Dozen | Each | Gram |
| `uom_code` | BX | DAY | DZ | Ea | G |
| `uom_class` | Quantity | Time | Quantity | Quantity | Weight |
| `base_uom_flag` | N | N | N | Y | N |
| `unit_of_measure_tl` | Box | Day | Dozen | Each | Gram |
| `description` | Box | Day | Dozen | Each | Gram |
| `language` | US | US | US | US | US |
| `source_lang` | US | US | US | US | US |

### `po.po_agents`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `agent_id` | 25000 | 25001 | 25002 | 25003 | 25004 |
| `location_id` | 14005 | 14006 | 14001 | 14007 | 14005 |
| `authorization_limit` | 50000 | 250000 | 100000 | 50000 | 50000 |
| `start_date_active` | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 | 2015-01-01 00:00:00 |

### `po.po_distributions_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `po_distribution_id` | 440000 | 440001 | 440002 | 440003 | 440004 |
| `po_header_id` | 110000 | 110000 | 110000 | 110000 | 110001 |
| `po_line_id` | 220000 | 220001 | 220002 | 220003 | 220004 |
| `line_location_id` | 330000 | 330001 | 330002 | 330003 | 330004 |
| `distribution_num` | 1 | 1 | 1 | 1 | 1 |
| `set_of_books_id` | 2021 | 2021 | 2021 | 2021 | 2021 |
| `code_combination_id` | 12017 | 12570 | 12571 | 12017 | 12572 |
| `accrual_account_id` | 12029 | 12029 | 12029 | 12029 | 12219 |
| `variance_account_id` | 12186 | 12186 | 12186 | 12186 | 12376 |
| `budget_account_id` | 12017 | 12570 | 12571 | 12017 | 12572 |
| `quantity_ordered` | 10 | 10 | 1 | 5 | 10 |
| `quantity_delivered` | 8 | 10 | 1 | 0 | 10 |
| `quantity_billed` | 0 | 0 | 0 | 0 | 0 |
| `quantity_cancelled` | 0 | 0 | 0 | 0 | 0 |
| `amount_billed` | 0 | 0 | 0 | 0 | 0 |
| `destination_type_code` | EXPENSE | EXPENSE | EXPENSE | EXPENSE | EXPENSE |
| `deliver_to_location_id` | 14002 | 14002 | 14002 | 14002 | 14000 |
| `deliver_to_person_id` | 25022 | 25032 | 25018 | 25026 | 25030 |
| `accrue_on_receipt_flag` | Y | Y | N | Y | Y |
| `org_id` | 204 | 204 | 204 | 204 | 204 |

### `po.po_headers_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `po_header_id` | 110000 | 110001 | 110002 | 110003 | 110004 |
| `segment1` | 4500123 | 4500187 | 4500188 | 4500130 | 4500145 |
| `type_lookup_code` | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `vendor_id` | 30418 | 30418 | 30418 | 30303 | 30305 |
| `vendor_site_id` | 7276 | 7276 | 7277 | 7280 | 7281 |
| `agent_id` | 25010 | 25004 | 25006 | 25014 | 25000 |
| `ship_to_location_id` | 14002 | 14000 | 14005 | 14004 | 14002 |
| `bill_to_location_id` | 14000 | 14000 | 14000 | 14000 | 14000 |
| `terms_id` | 10004 | 10004 | 10004 | 10004 | 10004 |
| `currency_code` | USD | USD | USD | USD | USD |
| `authorization_status` | APPROVED | APPROVED | APPROVED | APPROVED | APPROVED |
| `approved_flag` | Y | Y | Y | Y | Y |
| `approved_date` | 2026-08-21 00:00:00 | 2026-08-26 00:00:00 | 2026-09-02 00:00:00 | 2026-07-29 00:00:00 | 2026-08-13 00:00:00 |
| `closed_code` | OPEN | OPEN | OPEN | OPEN | OPEN |
| `cancel_flag` | N | N | N | N | N |
| `comments` | Northwind IT Supplies Inc order | Northwind IT Supplies Inc order | Northwind IT Supplies Inc order | Contoso Office Products LLC order | Fabrikam Industrial Supply Co order |
| `org_id` | 204 | 204 | 204 | 204 | 204 |

### `po.po_line_locations_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `line_location_id` | 330000 | 330001 | 330002 | 330003 | 330004 |
| `po_header_id` | 110000 | 110000 | 110000 | 110000 | 110001 |
| `po_line_id` | 220000 | 220001 | 220002 | 220003 | 220004 |
| `shipment_num` | 1 | 1 | 1 | 1 | 1 |
| `shipment_type` | STANDARD | STANDARD | STANDARD | STANDARD | STANDARD |
| `quantity` | 10 | 10 | 1 | 5 | 10 |
| `quantity_received` | 8 | 10 | 1 | 0 | 10 |
| `quantity_accepted` | 8 | 10 | 1 | 0 | 10 |
| `quantity_rejected` | 0 | 0 | 0 | 0 | 0 |
| `quantity_billed` | 0 | 0 | 0 | 0 | 0 |
| `quantity_cancelled` | 0 | 0 | 0 | 0 | 0 |
| `price_override` | 1150.00 | 180.00 | 500.00 | 1150.00 | 250.00 |
| `need_by_date` | 2026-09-22 00:00:00 | 2026-09-19 00:00:00 | 2026-09-21 00:00:00 | 2026-09-07 00:00:00 | 2026-10-06 00:00:00 |
| `promised_date` | 2026-09-22 00:00:00 | 2026-09-19 00:00:00 | 2026-09-21 00:00:00 | 2026-09-07 00:00:00 | 2026-10-06 00:00:00 |
| `ship_to_location_id` | 14002 | 14002 | 14002 | 14002 | 14000 |
| `ship_to_organization_id` | 207 | 207 | 207 | 207 | 207 |
| `receipt_required_flag` | Y | Y | N | Y | Y |
| `inspection_required_flag` | N | N | N | N | N |
| `match_option` | P | P | P | P | P |
| `qty_rcv_tolerance` | 0 | 0 | 0 | 0 | 0 |
| `invoice_close_tolerance` | 0 | 0 | 0 | 0 | 0 |
| `receive_close_tolerance` | 0 | 0 | 0 | 0 | 0 |
| `taxable_flag` | Y | Y | Y | Y | Y |
| `closed_code` | OPEN | OPEN | OPEN | OPEN | OPEN |
| `approved_flag` | Y | Y | Y | Y | Y |
| `cancel_flag` | N | N | N | N | N |
| `org_id` | 204 | 204 | 204 | 204 | 204 |

### `po.po_line_types_b`

| Column | Row 1 | Row 2 |
|---|---|---|
| `line_type_id` | 1 | 1020 |
| `line_type` | Goods | Services |
| `order_type_lookup_code` | QUANTITY | QUANTITY |
| `purchase_basis` | GOODS | SERVICES |
| `matching_basis` | QUANTITY | QUANTITY |
| `receiving_flag` | Y | N |

### `po.po_lines_all`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `po_line_id` | 220000 | 220001 | 220002 | 220003 | 220004 |
| `po_header_id` | 110000 | 110000 | 110000 | 110000 | 110001 |
| `line_num` | 1 | 2 | 3 | 4 | 1 |
| `line_type_id` | 1 | 1 | 1020 | 1 | 1 |
| `item_id` | 150420 | 150422 | 150423 | 150421 | 150424 |
| `item_description` | LAPTOP, 14 IN, STANDARD ISSUE | DOCKING STATION, USB-C | DEVICE IMAGING SERVICE | LAPTOP, 16 IN, ENGINEERING | MONITOR, 24 IN |
| `category_id` | 5000 | 5003 | 5021 | 5000 | 5002 |
| `unit_meas_lookup_code` | Each | Each | Each | Each | Each |
| `unit_price` | 1150.00 | 180.00 | 500.00 | 1150.00 | 250.00 |
| `quantity` | 10 | 10 | 1 | 5 | 10 |
| `vendor_product_num` | SC-L14 | SC-DOCK | SC-IMG | SC-L16 | SC-MON |
| `matching_basis` | QUANTITY | QUANTITY | QUANTITY | QUANTITY | QUANTITY |
| `order_type_lookup_code` | QUANTITY | QUANTITY | QUANTITY | QUANTITY | QUANTITY |
| `closed_code` | OPEN | OPEN | OPEN | OPEN | OPEN |
| `cancel_flag` | N | N | N | N | N |
| `org_id` | 204 | 204 | 204 | 204 | 204 |

### `po.rcv_shipment_headers`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `shipment_header_id` | 900000 | 900001 | 900002 | 900003 | 900004 |
| `receipt_num` | 17000 | 17001 | 17002 | 17003 | 17004 |
| `receipt_source_code` | VENDOR | VENDOR | VENDOR | VENDOR | VENDOR |
| `vendor_id` | 30418 | 30418 | 30418 | 30303 | 30305 |
| `vendor_site_id` | 7276 | 7276 | 7277 | 7280 | 7281 |
| `shipment_num` | ASN900000 | ASN900001 | ASN900002 | ASN900003 | ASN900004 |
| `packing_slip` | PS-42361 | PS-23737 | PS-85269 | PS-83394 | PS-46187 |
| `shipped_date` | 2026-08-31 00:00:00 | 2026-09-05 00:00:00 | 2026-09-14 00:00:00 | 2026-07-31 00:00:00 | 2026-08-25 00:00:00 |
| `ship_to_org_id` | 207 | 207 | 207 | 207 | 207 |

### `po.rcv_shipment_lines`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `shipment_line_id` | 1900000 | 1900001 | 1900002 | 1900003 | 1900004 |
| `shipment_header_id` | 900000 | 900000 | 900000 | 900001 | 900001 |
| `line_num` | 1 | 2 | 3 | 1 | 2 |
| `item_id` | 150420 | 150422 | 150423 | 150424 | 150425 |
| `item_description` | LAPTOP, 14 IN, STANDARD ISSUE | DOCKING STATION, USB-C | DEVICE IMAGING SERVICE | MONITOR, 24 IN | KEYBOARD AND MOUSE SET, WIRELESS |
| `quantity_shipped` | 8 | 10 | 1 | 10 | 10 |
| `quantity_received` | 8 | 10 | 1 | 10 | 10 |
| `unit_of_measure` | Each | Each | Each | Each | Each |
| `po_header_id` | 110000 | 110000 | 110000 | 110001 | 110001 |
| `po_line_id` | 220000 | 220001 | 220002 | 220004 | 220005 |
| `po_line_location_id` | 330000 | 330001 | 330002 | 330004 | 330005 |
| `po_distribution_id` | 440000 | 440001 | 440002 | 440004 | 440005 |
| `shipment_line_status_code` | FULLY RECEIVED | FULLY RECEIVED | FULLY RECEIVED | FULLY RECEIVED | FULLY RECEIVED |
| `to_organization_id` | 207 | 207 | 207 | 207 | 207 |

### `po.rcv_transactions`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `transaction_id` | 2900000 | 2900001 | 2900002 | 2900003 | 2900004 |
| `parent_transaction_id` | -1 | 2900000 | -1 | 2900002 | -1 |
| `transaction_type` | RECEIVE | DELIVER | RECEIVE | DELIVER | RECEIVE |
| `transaction_date` | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 | 2026-09-05 00:00:00 |
| `quantity` | 8 | 8 | 10 | 10 | 1 |
| `unit_of_measure` | Each | Each | Each | Each | Each |
| `shipment_header_id` | 900000 | 900000 | 900000 | 900000 | 900000 |
| `shipment_line_id` | 1900000 | 1900000 | 1900001 | 1900001 | 1900002 |
| `po_header_id` | 110000 | 110000 | 110000 | 110000 | 110000 |
| `po_line_id` | 220000 | 220000 | 220001 | 220001 | 220002 |
| `po_line_location_id` | 330000 | 330000 | 330001 | 330001 | 330002 |
| `po_distribution_id` | 440000 | 440000 | 440001 | 440001 | 440002 |
| `vendor_id` | 30418 | 30418 | 30418 | 30418 | 30418 |
| `vendor_site_id` | 7276 | 7276 | 7276 | 7276 | 7276 |
| `po_unit_price` | 1150.00 | 1150.00 | 180.00 | 180.00 | 500.00 |
| `currency_code` | USD | USD | USD | USD | USD |
| `destination_type_code` | EXPENSE | EXPENSE | EXPENSE | EXPENSE | EXPENSE |
| `organization_id` | 207 | 207 | 207 | 207 | 207 |

### `zx.zx_rates_b`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `tax_rate_id` | 10000 | 10001 | 10002 | 10003 | 10004 |
| `tax_rate_code` | US SALES EXEMPT | US SALES 6% | US SALES 7.25% | US SALES 8% | US SALES 8.25% |
| `tax_regime_code` | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX |
| `tax` | SALES TAX | SALES TAX | SALES TAX | SALES TAX | SALES TAX |
| `tax_status_code` | EXEMPT | STANDARD | STANDARD | STANDARD | STANDARD |
| `content_owner_id` | -99 | -99 | -99 | -99 | -99 |
| `rate_type_code` | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE |
| `percentage_rate` | 0 | 6 | 7.25 | 8 | 8.25 |
| `active_flag` | Y | Y | Y | Y | Y |
| `default_rate_flag` | N | N | N | N | N |
| `effective_from` | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 | 2010-01-01 00:00:00 |

## Application

### `public.agent_decision`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `document_id` | fa1f4857-dfe8-4baa-bfd4-c2f5f725fd86 | 3d32b2f7-6174-420e-9c19-beb3d3775982 | 3d32b2f7-6174-420e-9c19-beb3d3775982 | 5fd22cd9-597e-496c-81ec-2d3d3c11807a | 5fd22cd9-597e-496c-81ec-2d3d3c11807a |
| `node` | map.category | map.category | map.category | map.category | map.category |
| `inputs` | {"value": "Nightly janitorial service - September 2026", "context": "… | {"value": "Amazon Elastic Compute Cloud - US East (N. Virginia) - Lin… | {"value": "Amazon Simple Storage Service - US East (N. Virginia)", "c… | {"value": "Dell P2425H 24in Monitor", "context": "supplier: Northwind… | {"value": "Logitech MK540 Keyboard/Mouse", "context": "supplier: Nort… |
| `candidates` | [{"id": "5022", "label": "IT-SVC-MSP-002: Managed IT services", "scor… | [{"id": "5013", "label": "IT-CLD-INF-001: Cloud compute", "score": 40… | [{"id": "5014", "label": "IT-CLD-STO-002: Cloud storage", "score": 40… | [{"id": "5002", "label": "IT-HW-MON-003: Monitors", "score": 30}, {"i… | [{"id": "5004", "label": "IT-HW-PER-005: Keyboards and mice", "score"… |
| `prompt` | Which purchasing category fits this invoice line? Invoice value: "Nig… | Which purchasing category fits this invoice line? Invoice value: "Ama… | Which purchasing category fits this invoice line? Invoice value: "Ama… | Which purchasing category fits this invoice line? Invoice value: "Del… | Which purchasing category fits this invoice line? Invoice value: "Log… |
| `raw_output` | {"choice": "5022", "reason": "stub backend: first candidate"} | {"choice": "5013", "reason": "stub backend: first candidate"} | {"choice": "5014", "reason": "stub backend: first candidate"} | {"choice": "5002", "reason": "stub backend: first candidate"} | {"choice": "5004", "reason": "stub backend: first candidate"} |
| `chosen` | {"choice": "5022"} | {"choice": "5013"} | {"choice": "5014"} | {"choice": "5002"} | {"choice": "5004"} |
| `reason` | stub backend: first candidate | stub backend: first candidate | stub backend: first candidate | stub backend: first candidate | stub backend: first candidate |
| `model` | stub:choose | stub:choose | stub:choose | stub:choose | stub:choose |
| `created_at` | 2026-09-28 14:11:54+00:00 | 2026-09-28 14:11:55+00:00 | 2026-09-28 14:11:55+00:00 | 2026-09-28 14:11:55+00:00 | 2026-09-28 14:11:55+00:00 |

### `public.agent_run`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 000bb8b7-1926-4a0b-ba34-def2294f3e22 | 000fb115-1007-4859-a68f-4ea0621d5d31 | 00321ff8-2cab-4b4c-acb8-590fd486b337 | 003ba5b7-f3b0-43cd-843b-3401465b7a5e | 004f91f6-0937-45a5-ba49-62199b6bac60 |
| `document_id` | 798461a3-e03a-4f34-b810-6dd010165d7e | d1b871c8-ecaa-4b61-a054-52b202c7b564 | 7c67a494-e30f-4889-b7dd-7bf7e99801e7 | 852c2cc8-78dd-456a-9a1b-89f1768784f2 | 5141eacc-6fe4-4465-adcb-2a4486a18ba2 |
| `thread_id` | 798461a3-e03a-4f34-b810-6dd010165d7e | d1b871c8-ecaa-4b61-a054-52b202c7b564 | 7c67a494-e30f-4889-b7dd-7bf7e99801e7 | 852c2cc8-78dd-456a-9a1b-89f1768784f2 | 5141eacc-6fe4-4465-adcb-2a4486a18ba2 |
| `invoice_version_id` | 22ae11b2-d9d3-44ca-ae17-a7e77723f845 | 96b8f012-4b0c-4a27-b7c3-c6231b1b3cea | 134d5702-0c7a-46dd-a142-b7bb9414a01c | c927e58b-4885-4957-913d-6dc89a49f5f8 | 0805cd68-c905-4b22-b9d8-6cd1904aadcc |
| `graph_version` | 3 | 1 | 3 | 1 | 2 |
| `status` | done | done | done | done | done |
| `outcome` | {"pairs": [{"po": "4500622", "ref": "4500622", "line": 1, "score": 0.… | {"pairs": [], "status": "IN_REVIEW", "reasons": ["GL_REVIEW"], "gl_li… | {"pairs": [{"po": "4500123", "ref": "4500123", "line": 2, "score": 0.… | {"pairs": [{"line": 1, "score": 0.883, "method": "score", "reason": "… | {"pairs": [], "status": "IN_REVIEW", "reasons": [], "gl_lines": [{"au… |
| `created_at` | 2026-10-28 10:35:09+00:00 | 2026-09-29 06:10:57+00:00 | 2026-10-28 10:30:50+00:00 | 2026-09-29 06:10:25+00:00 | 2026-10-12 07:05:04+00:00 |
| `finished_at` | 2026-10-28 10:35:09+00:00 | 2026-09-29 06:10:57+00:00 | 2026-10-28 10:30:51+00:00 | 2026-09-29 06:10:25+00:00 | 2026-10-12 07:05:04+00:00 |

### `public.alembic_version`

| Column | Row 1 |
|---|---|
| `version_num` | 0006 |

### `public.audit_event`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `document_id` |  |  | 0ad2f131-6353-4927-995f-bb02e06f3ecd | 0ad2f131-6353-4927-995f-bb02e06f3ecd | 3d32b2f7-6174-420e-9c19-beb3d3775982 |
| `actor` | migrate | cli | api | api | api |
| `event_type` | ref_sync.completed | ref_sync.completed | intake.received | intake.duplicate_file | intake.received |
| `payload` | {"counts": {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_cat… | {"counts": {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_cat… | {"size": 14750, "sha256": "bd2b04751b231b8350750bf06acdb21b4161ca80f1… | {"sha256": "bd2b04751b231b8350750bf06acdb21b4161ca80f16b95a4e01178ef6… | {"size": 12741, "sha256": "8a5a81d0c1af0eb2be391e636498eaab7bd7528b3c… |
| `created_at` | 2026-09-28 13:52:57+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:40+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 |

### `public.document`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 0021fedc-486f-4c77-92b0-2c5b9ea4c1da | 0033b9b0-9e25-4963-a864-03315846bfbe | 0040d842-fa8e-4124-82ae-867388141087 | 004e33dd-54ae-42cb-8592-81f4a714ad34 | 005505b5-3983-4b14-8d8c-4a00bd9c164f |
| `sha256` | e3da76e3ca02295e022f774f143877cc30176258472169fe5ca5f901d9fef5e3 | 1f2856337b1582f9a208ab3172176a564481a0cd6dc9bb8e8b1535faa080ca63 | 166ea6a67a7149a3e97875e09964349b9d029eeb041399a0c5fc612c586223b0 | 47a788e900aff0e7c3d570f73bc9b1a200708d91b17ba9aef814a7cd3dd0fc53 | 2d16edfc4a529377f83b097284a68bfe452c82a253c923e388b08fe5defcaff4 |
| `file_type` | pdf | pdf | pdf | pdf | pdf |
| `mime_type` | application/pdf | application/pdf | application/pdf | application/pdf | application/pdf |
| `filename` | R0492_30124_NLL-26-27-61396.pdf | R0050_30252_RSG63840.pdf | R0279_30085_SBA-INV-40718.pdf | R0800_30173_53997.pdf | R0325_30121_INV-2026-50581.pdf |
| `size_bytes` | 14118 | 14692 | 12949 | 15423 | 14562 |
| `storage_path` | originals/e3/e3da76e3ca02295e022f774f143877cc30176258472169fe5ca5f901… | originals/1f/1f2856337b1582f9a208ab3172176a564481a0cd6dc9bb8e8b1535fa… | originals/16/166ea6a67a7149a3e97875e09964349b9d029eeb041399a0c5fc612c… | originals/47/47a788e900aff0e7c3d570f73bc9b1a200708d91b17ba9aef814a7cd… | originals/2d/2d16edfc4a529377f83b097284a68bfe452c82a253c923e388b08fe5… |
| `source` | eval | eval | unpack | unpack | eval |
| `status` | VALIDATED | VALIDATED | IN_REVIEW | IN_REVIEW | IN_REVIEW |
| `parent_id` |  |  | 8dfc0d7f-ebae-4662-8de4-c1f780535199 | d9f652e3-572e-4b75-a547-1579f0de6184 |  |
| `email_message_id` |  |  | 05decdd0-926e-4ffe-89f8-592d4f5088b6 | 249d3497-1405-43fb-8d83-a79a57e0d24b |  |
| `role` |  |  | attachment | attachment |  |
| `flags` | [] | [] | [] | [] | [] |
| `uploaded_by` | eval:a97daaed-e5da-4007-90f8-44b0840387de | eval:a97daaed-e5da-4007-90f8-44b0840387de |  |  | eval:518c3e5d-eb7d-4857-86a9-152875256123 |
| `created_at` | 2026-09-29 10:01:08+00:00 | 2026-09-29 07:04:53+00:00 | 2026-09-29 06:10:53+00:00 | 2026-09-29 06:12:42+00:00 | 2026-10-12 08:27:12+00:00 |
| `updated_at` | 2026-09-29 10:01:19+00:00 | 2026-09-29 07:05:14+00:00 | 2026-09-29 06:16:39+00:00 | 2026-09-29 06:16:39+00:00 | 2026-10-12 08:27:21+00:00 |

### `public.document_status_history`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `document_id` | 3f45f751-ad19-47ec-9a1b-b5209b879ec4 | fa1f4857-dfe8-4baa-bfd4-c2f5f725fd86 | 4d3a826e-0218-4fc7-b223-1f66c06a954a | d13350f5-c20f-469e-8bf0-b3c635c1f63f | 5fd22cd9-597e-496c-81ec-2d3d3c11807a |
| `from_status` | RECEIVED | RECEIVED | RECEIVED | RECEIVED | RECEIVED |
| `to_status` | PARSED | PARSED | PARSED | PARSED | PARSED |
| `created_at` | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 | 2026-09-28 14:11:52+00:00 |

### `public.email_attachment`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 007401df-e788-4b1a-b1db-48d3e669da6a | 00b16c4c-2c70-4633-a6cb-a4b6e6625374 | 00ed0ce6-c5a3-4033-b858-705c00a9c418 | 00faa170-d4bb-42a3-833c-6a8315a380b0 | 011b0a98-8cc9-4fc9-9645-9cbadb4e0232 |
| `email_message_id` | 73cb265b-0f49-460b-b126-98ee35e1e764 | 1ef40f15-96b0-455d-bf80-83265d7100bf | 6a617542-a306-4ade-a461-c127be69ef8d | c05e4ced-3bc4-4232-8000-d384e4e823e5 | 32cdf811-596d-4713-9b74-10e75c4eb591 |
| `filename` | R0788_30081_INV-2026-38489.pdf | R0438_30287_L19141.pdf | R0975_30066_INV-2026-77842.pdf | R0915_30081_INV-2026-15294.pdf | R0132_30123_13464.pdf |
| `content_type` | application/pdf | application/pdf | application/pdf | application/pdf | application/pdf |
| `size_bytes` | 12942 | 12561 | 13419 | 13559 | 13281 |
| `sha256` | 061e95936e5255b71eaafa26e7a588bf25b244cc097441e983be7400b035c717 | 7a360caab04c58fead21b338e88a1410fba95abb703cab7d531de485875981f5 | 1f6319fbe9be1f9001687847b94fd092ccd683eaa69119ec4eff249e2c0ce15f | 2021faba960a56097ce4e832e0d7cefe73756998d668848f7b2012b9f1610c0d | 0640c181c5eab924ce7aa3715826ab9d4612840a312833e029feeaeb756a874c |
| `document_id` | c0f03409-c8a9-4446-962e-e1e92c6187e3 | ccce2aba-9cb2-4f7b-ae84-5d54e28bf3de | 76b60314-9a7e-4439-9bcf-55e977c5df5f | fc84082d-5932-49c3-9f4a-084ca0f3d487 | 7be0f4fd-7e0a-4775-8418-a9babda9abbf |

### `public.email_message`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 001f3b51-3dad-4c74-82a5-8cdcfff15e8e | 0020bc1f-cdc3-4a9d-b5ba-5d74152e11dd | 003e7f85-b5f6-4e4a-9007-5e47c1b9c7c1 | 00436160-ed6f-433a-9453-4471c468a2b3 | 010df355-d62b-4698-83f3-56d9da751752 |
| `direction` | inbound | inbound | inbound | inbound | inbound |
| `message_id` | <179066218048.19.12475082871567922437@khalsa.example> | <179066221814.19.16419637458252412401@white-saunders-and-johnson.exam… | <179060669191.1.8564435929415673263@simmons-ortega-corp.example> | <179060451933.13.12145781233893649171@herrera-chen-and-andrews-corp.e… | <179066228285.19.1268962399484121286@andrews-haney.example> |
| `references` | [] | [] | [] | [] | [] |
| `from_addr` | accounts@khalsa.example | billing@white-saunders-and-johnson.example | billing@simmons-ortega-corp.example | invoices@herrera-chen-and-andrews-corp.example | billing@andrews-haney.example |
| `to_addrs` | ["ap@acse.local"] | ["ap@acse.local"] | ["ap@acse.local"] | ["ap@acse.local"] | ["ap@acse.local"] |
| `cc_addrs` | [] | [] | [] | [] | [] |
| `subject` | Invoice R0024_30143_47632 | Invoice R0218_30260_WSA-INV-98011 | Invoice 65942 from Simmons-Ortega Corp | Invoice HCA91779 from Herrera Chen and Andrews Corp | Invoice R0549_30081_INV-2026-24002 |
| `sent_at` | 2026-09-29 06:09:40+00:00 | 2026-09-29 06:10:18+00:00 | 2026-09-28 14:44:51+00:00 | 2026-09-28 14:08:39+00:00 | 2026-09-29 06:11:22+00:00 |
| `raw_sha256` | 7d425fc0e1b8ec4ecec15004cc5515e89ff9d7cd14c948cf2f478519ec9488df | 9d665b944d68abdbbe1742422ea265d96ea4990a9f78720deb3ffac9f03a0c70 | 6464d11593d49b4bba14ec3465ef15f96da9b0f8812df0fadf6617275c5c9a31 | d9a4f8972d4ee3b28ad541dfcfe5ac5b3a22ce5c59e317d6239462976b7c633e | 7fec59d57bb551c12d752cc27378e12592c65d8983ce135f25a923b559c1ba6f |
| `raw_path` | originals/7d/7d425fc0e1b8ec4ecec15004cc5515e89ff9d7cd14c948cf2f478519… | originals/9d/9d665b944d68abdbbe1742422ea265d96ea4990a9f78720deb3ffac9… | originals/64/6464d11593d49b4bba14ec3465ef15f96da9b0f8812df0fadf661727… | originals/d9/d9a4f8972d4ee3b28ad541dfcfe5ac5b3a22ce5c59e317d623946297… | originals/7f/7fec59d57bb551c12d752cc27378e12592c65d8983ce135f25a923b5… |
| `classification` | invoice | invoice | invoice | invoice | invoice |
| `document_id` | 14753033-e61a-41f8-a9e9-b867c9aef756 | e1c2ba20-5125-4512-b490-32761d869603 | 44699028-a400-44f5-ab7d-dece87fb25ce | fb19138d-4534-4430-a4bf-a2fee5543d37 | 190123ce-9512-42f1-a2c2-cc6a16247315 |
| `imap_uid` | 22 | 185 |  |  | 466 |
| `headers` | {"to": "ap@acse.local", "date": "Tue, 29 Sep 2026 06:09:40 +0000", "f… | {"to": "ap@acse.local", "date": "Tue, 29 Sep 2026 06:10:18 +0000", "f… | {"to": "ap@acse.local", "date": "Mon, 28 Sep 2026 14:44:51 +0000", "f… | {"to": "ap@acse.local", "date": "Mon, 28 Sep 2026 14:08:39 +0000", "f… | {"to": "ap@acse.local", "date": "Tue, 29 Sep 2026 06:11:22 +0000", "f… |
| `created_at` | 2026-09-29 06:10:06+00:00 | 2026-09-29 06:10:44+00:00 | 2026-10-12 09:15:34+00:00 | 2026-10-12 07:05:43+00:00 | 2026-09-29 06:11:47+00:00 |

### `public.eval_result`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `eval_run_id` | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 | 76fddeee-5ac0-4626-891f-41b7f38ad9c3 |
| `document_id` | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b | ec3878f7-84c3-454d-8c62-d4294d42fd8b |
| `tier` | digital | digital | digital | digital | digital |
| `field_path` | extract.vendor_name | extract.vendor_tax_id | extract.vendor_email | extract.invoice_number | extract.po_number |
| `expected` | Northwind IT Supplies Inc | 84-1234567 | billing@northwind.example | NW-INV-20457 | 4500123 |
| `actual` | Northwind IT Supplies Inc | 84-1234567 | billing@northwind.example | NW-INV-20457 | 4500123 |
| `correct` | True | True | True | True | True |

### `public.eval_run`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 04791b62-be69-4ce5-aa5e-178211877690 | 07f44bff-6ec9-4001-a2b6-f5bb3c8ff38d | 0b02c3a7-fd7f-408f-8361-de6166a7d096 | 26a5fdff-fd08-4026-8aa1-e380b07a1f6a | 46bff69a-34cd-484d-861b-894c91a06232 |
| `name` | prompt-v4-final-dev55-agents | stub-sanity | regression-s2 | prompt-v4-dev55-agents | prompt-v5-dev55-agents |
| `backend` | vllm | stub | vllm | vllm | vllm |
| `model` | qwen2.5-vl-7b | stub | qwen2.5-vl-7b | qwen2.5-vl-7b | qwen2.5-vl-7b |
| `prompt_version` | v4 | v1 | v5 | v4 | v5 |
| `dataset` | test-data/invoices-dev-55 | test-data/invoices-dev-55 | test-data/invoices-dev-55 | test-data/invoices-dev-55 | test-data/invoices-dev-55 |
| `metrics` | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… | {"all": {"gl": null, "decide": {"lines": 31, "invoices": 17, "agree_l… | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… | {"all": {"failed": [], "fields": {"extract.iban": 1.0, "extract.total… |
| `created_at` | 2026-10-26 10:25:26+00:00 | 2026-09-28 18:20:35+00:00 | 2026-12-07 06:09:00+00:00 | 2026-10-26 09:33:58+00:00 | 2026-10-28 10:30:33+00:00 |

### `public.extraction_run`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 002dcff7-8a59-4793-b1cf-a288f6dad052 | 00663e15-c6f4-4ca3-ae3c-c186076a304e | 007e17f2-ae2e-464f-a628-36256b2bc6ef | 007e279e-6f44-47d4-9c75-faec34d2492c | 0081a4be-f6d5-4e6c-98b1-33153b1b9867 |
| `document_id` | 6b363e02-00f4-42cd-93bc-75d7ff04d98b | fc84082d-5932-49c3-9f4a-084ca0f3d487 | 22e667f1-238e-4a4c-a3ca-3d4f1bb91364 | 7d45bb1c-3664-40ca-a0d3-802df2f94c5b | 5d05b8b0-ba5f-4d42-911d-b91846da9f10 |
| `backend` | vllm | stub | vllm | vllm | vllm |
| `model` | qwen2.5-vl-7b | stub:extract | qwen2.5-vl-7b | qwen2.5-vl-7b | qwen2.5-vl-7b |
| `prompt_version` | v3 | v1 | v2 | v2 | v4 |
| `route_summary` | {"1": "text_and_image"} | {"1": "text_and_image"} | {"1": "text_and_image"} | {"1": "text_and_image"} | {"1": "text_and_image"} |
| `requests` | 1 | 1 | 1 | 1 | 1 |
| `raw_output` | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… | [{"chunk": 0, "model": "stub:extract", "pages": [1], "usage": null, "… | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… | [{"chunk": 0, "model": "qwen2.5-vl-7b", "pages": [1], "usage": {"tota… |
| `source_invoice` | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… |
| `status` | ok | ok | ok | ok | ok |
| `duration_ms` | 12529 | 5 | 15684 | 9624 | 11706 |
| `created_at` | 2026-10-12 07:18:56+00:00 | 2026-09-29 06:13:09+00:00 | 2026-09-29 06:43:14+00:00 | 2026-09-29 09:50:28+00:00 | 2026-10-26 10:17:45+00:00 |

### `public.field_evidence`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `invoice_version_id` | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 |
| `field_path` | invoice_type | source | org_id | operating_unit | ledger_currency |
| `value` | STANDARD | AAP | 204 | ACSE US OU | USD |
| `method` | default | default | derived | derived | derived |
| `flags` | [] | [] | [] | [] | [] |

### `public.gl_history_line`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 16745 | 16746 | 16747 | 16748 | 16749 |
| `invoice_distribution_id` | 3200000 | 3200001 | 3200002 | 3200003 | 3200004 |
| `vendor_id` | 30300 | 30300 | 30300 | 30300 | 30300 |
| `org_id` | 204 | 204 | 204 | 204 | 204 |
| `description` | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | Amazon Simple Storage Service - US East | Amazon Elastic Compute Cloud - US East (N. Virginia) - Linux/UNIX On-… | AWS Data Transfer - US East |
| `ccid` | 12579 | 12579 | 12580 | 12579 | 12579 |
| `concatenated` | 01-510-6420-0000 | 01-510-6420-0000 | 01-510-6430-0000 | 01-510-6420-0000 | 01-510-6420-0000 |
| `natural_account` | 6420 | 6420 | 6430 | 6420 | 6420 |
| `amount` | 2117.33 | 2134.33 | 398.40 | 2151.33 | 121.77 |
| `invoice_date` | 2026-08-01 | 2026-07-01 | 2026-07-01 | 2026-06-01 | 2026-06-01 |
| `source` | ebs | ebs | ebs | ebs | ebs |
| `embedding` | <vector 1024> | <vector 1024> | <vector 1024> | <vector 1024> | <vector 1024> |
| `created_at` | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-28 14:08:24+00:00 |

### `public.hold`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 0844cd55-4161-40e3-9c1a-2f1113d3594f | 0bd38cbb-9589-47c8-8ca1-5a89b2f19a59 | 301d86cb-0550-41e4-b83c-037f09a9e12e | 31f6508e-9d0b-4b81-8e51-873216f8b36b | 3f8ab2f3-0d2e-4fea-a126-50b906fd0a4b |
| `document_id` | 7c67a494-e30f-4889-b7dd-7bf7e99801e7 | c0d94ade-f893-42df-b513-a15aef1010df | d63d17ad-8178-48e3-be61-7d943af05b0f | 432974ad-4786-48e4-92e8-90b98701adbe | 628edf4f-6672-4c0b-a137-b68a98e9c1e1 |
| `invoice_version_id` | 134d5702-0c7a-46dd-a142-b7bb9414a01c | e689797b-ab03-4cc1-8c99-a140dd3396e3 | 676303ec-1a81-4841-b416-4168178b3b3d | fc364231-7973-461e-b352-d3efb2898106 | 4ff57fef-c1ee-44e1-8575-b310033677a8 |
| `hold_lookup_code` | QTY REC | PRICE | QTY REC | PRICE | PRICE |
| `line_number` | 1 | 1 | 1 | 1 | 1 |
| `summary` | Line 1 (Dell Latitude 5440 14" i7/16GB/512GB): billed 10, received 8 … | Line 1 (DeWalt DCD791D2 20V Drill Kit): unit price 156.00 vs PO 150.0… | Line 1 (Dell Latitude 5440 14" i7/16GB/512GB): billed 10, received 8 … | Line 1 (DeWalt DCD791D2 20V Drill Kit): unit price 156.00 vs PO 150.0… | Line 1 (DeWalt DCD791D2 20V Drill Kit): unit price 156.00 vs PO 150.0… |
| `status` | proposed | proposed | proposed | proposed | proposed |
| `created_at` | 2026-10-28 10:30:51+00:00 | 2026-10-26 09:53:00+00:00 | 2026-10-12 07:16:27+00:00 | 2026-10-26 10:09:09+00:00 | 2026-10-28 10:31:49+00:00 |

### `public.invoice_version`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 0018a824-6a8f-4077-bb1c-aacee90bbbc5 | 0028ffef-34c6-4f07-a890-4e9255c9fdd7 | 00290ec5-470d-4001-a37a-ddc5bbaedd4f | 0043d66b-5360-4c63-98e4-a9a3c4441d83 | 00456a97-a117-4af9-a869-7e79722371da |
| `document_id` | aed0eba2-41f8-4e1d-8b80-783381842f33 | 89a2beb5-5d0f-43ea-a4f9-969d98b5faf6 | ed95f812-97d7-47b9-b156-e8bc4cd12b15 | af308004-d38c-4470-98d2-bdae4cd51f9d | e4fb785a-7183-4c81-829e-35e8009d55bb |
| `version` | 1 | 1 | 1 | 2 | 1 |
| `kind` | normalized | normalized | normalized | mapped | normalized |
| `parent_version_id` |  |  |  | 820c9da0-dc88-4cd0-b0d4-44bc06e1e6c0 |  |
| `extraction_run_id` | 8e44eb2a-278e-4c1c-9f06-84d0c076cf6b | a710f76e-773d-41ad-8822-c329a5ed10a8 | b940abde-ce2c-4062-9f2f-7691db97372a | b136c8f6-2d3a-4118-a60c-1d115ab3f072 | 48f27403-7512-46ea-abad-774b6bf28599 |
| `canonical_invoice` | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": [74.83, 286.27, 187.33, 295.76], "note": null, "pag… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": null, "note": null, "page": null, "flags": [], "val… | {"iban": {"bbox": [68.7, 317.67, 174.61, 325.17], "note": null, "page… |
| `created_at` | 2026-10-26 10:19:17+00:00 | 2026-09-29 07:29:10+00:00 | 2026-09-29 06:11:44+00:00 | 2026-09-29 09:50:28+00:00 | 2026-09-29 10:06:20+00:00 |

### `public.page`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 0000a6e3-34c7-43fd-a072-80da075de28d | 002a3723-0a1e-4e40-b747-d70fe40a3564 | 002e050b-2358-420d-a0b7-e161edb53ec7 | 004bcf56-5f56-4bc0-967b-5bd4800d6766 | 009838a7-e441-44c2-b19f-b285a7ce20f0 |
| `document_id` | 56b0cc24-6036-460d-916c-621c6bf5fec1 | c484c9e5-1683-4b0b-83ce-411ae9b99ee3 | 53ec9ed9-b069-4463-b10e-00e5c8812e0d | e2281e08-a793-438e-93d3-0f07e38568bf | 46e2bc87-45f4-412e-9ada-a18b405bf275 |
| `page_no` | 1 | 1 | 1 | 1 | 1 |
| `kind` | pdf | pdf | pdf | pdf | pdf |
| `route` | text_and_image | text_and_image | text_and_image | text_and_image | text_and_image |
| `text_quality_score` | 0.986 | 0.992 | 0.994 | 0.992 | 0.991 |
| `quality_details` | {"chars": 376, "tokens": 64, "cid_hits": 0, "coverage": 1.0, "bad_gly… | {"chars": 471, "tokens": 80, "cid_hits": 0, "coverage": 1.0, "bad_gly… | {"chars": 569, "tokens": 103, "cid_hits": 0, "coverage": 1.0, "bad_gl… | {"chars": 590, "tokens": 116, "cid_hits": 0, "coverage": 1.0, "bad_gl… | {"chars": 377, "tokens": 66, "cid_hits": 0, "coverage": 1.0, "bad_gly… |
| `text` | Lopez Davidson and Reynolds Corp Invoice #: LDA-INV-95285 Date: 09/12… | Krishnamurthy Thakkar and Invoice No. KTA-INV-77068 Viswanathan Ltd D… | Alvarez Joseph and West Bill to TAX INVOICE 9578 Coleman Summit ACSE … | Jones and Sons Inc INVOICE 977 Adam Plaza East Williamstad, GA 54415 … | Simmons-Ortega Corp 11615 Angela Radial Stephaniefort, NC 74109 Tel: … |
| `words` | [{"x0": 50.19, "x1": 99.69, "top": 56.82, "text": "Lopez", "bottom": … | [{"x0": 60.69, "x1": 178.2, "top": 65.65, "text": "Krishnamurthy", "b… | [{"x0": 50.56, "x1": 86.23, "top": 56.13, "text": "Alvarez", "bottom"… | [{"x0": 50.19, "x1": 79.1, "top": 55.91, "text": "Jones", "bottom": 6… | [{"x0": 57.69, "x1": 147.42, "top": 52.91, "text": "Simmons-Ortega", … |
| `tables` | [] | ["\| # \| Description \| Amount \|\n\|---\|---\|---\|", "\| Total Amo… | ["\| Alvarez Joseph and West 9578 Coleman Summit North Kellyfurt, AZ … | [] | ["\|  \| Simmons-Ortega Corp 11615 Angela Radial Stephaniefort, NC 74… |
| `image_path` | pages/56b0cc24-6036-460d-916c-621c6bf5fec1/1.png | pages/c484c9e5-1683-4b0b-83ce-411ae9b99ee3/1.png | pages/53ec9ed9-b069-4463-b10e-00e5c8812e0d/1.png | pages/e2281e08-a793-438e-93d3-0f07e38568bf/1.png | pages/46e2bc87-45f4-412e-9ada-a18b405bf275/1.png |
| `width` | 612.00 | 612.00 | 612.00 | 612.00 | 612.00 |
| `height` | 792.00 | 792.00 | 792.00 | 792.00 | 792.00 |
| `image_width` | 1700 | 1700 | 1700 | 1700 | 1700 |
| `image_height` | 2200 | 2200 | 2200 | 2200 | 2200 |
| `created_at` | 2026-09-29 09:33:25+00:00 | 2026-09-29 06:12:48+00:00 | 2026-10-26 09:39:21+00:00 | 2026-09-29 06:13:24+00:00 | 2026-09-29 10:18:13+00:00 |

### `public.ref_category`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `category_id` | 5000 | 5001 | 5002 | 5003 | 5004 |
| `code` | IT-HW-LAP-001 | IT-HW-DSK-002 | IT-HW-MON-003 | IT-HW-DCK-004 | IT-HW-PER-005 |
| `description` | Laptops | Desktops and workstations | Monitors | Docking stations | Keyboards and mice |
| `enabled` | True | True | True | True | True |

### `public.ref_ccid`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `ccid` | 12000 | 12001 | 12002 | 12003 | 12004 |
| `concatenated` | 01-000-1010-0000 | 01-000-1020-0000 | 01-000-1030-0000 | 01-000-1110-0000 | 01-000-1210-0000 |
| `segment1` | 01 | 01 | 01 | 01 | 01 |
| `segment2` | 000 | 000 | 000 | 000 | 000 |
| `segment3` | 1010 | 1020 | 1030 | 1110 | 1210 |
| `segment4` | 0000 | 0000 | 0000 | 0000 | 0000 |
| `account_type` | A | A | A | A | A |
| `enabled` | True | True | True | True | True |
| `company_desc` | ACSE Corp (US) | ACSE Corp (US) | ACSE Corp (US) | ACSE Corp (US) | ACSE Corp (US) |
| `cost_centre_desc` | No cost centre | No cost centre | No cost centre | No cost centre | No cost centre |
| `account_desc` | Cash - operating | Cash - payroll | Petty cash | Short-term investments | Trade receivables |
| `segments` | ["01", "000", "1010", "0000"] | ["01", "000", "1020", "0000"] | ["01", "000", "1030", "0000"] | ["01", "000", "1110", "0000"] | ["01", "000", "1210", "0000"] |
| `natural_account` | 1010 | 1020 | 1030 | 1110 | 1210 |

### `public.ref_currency`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `currency_code` | AED | AUD | CAD | CHF | EUR |
| `symbol` | AED | $ | $ | CHF | € |
| `precision` | 2 | 2 | 2 | 2 | 2 |
| `territory` | AE | AU | CA | CH |  |
| `enabled` | True | True | True | True | True |

### `public.ref_gl_period`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `ledger_id` | 2021 | 2021 | 2021 | 2021 | 2021 |
| `period_name` | APR-25 | APR-26 | AUG-25 | AUG-26 | DEC-24 |
| `start_date` | 2025-04-01 | 2026-04-01 | 2025-08-01 | 2026-08-01 | 2024-12-01 |
| `end_date` | 2025-04-30 | 2026-04-30 | 2025-08-31 | 2026-08-31 | 2024-12-31 |
| `closing_status` | C | C | C | O | C |

### `public.ref_operating_unit`

| Column | Row 1 | Row 2 |
|---|---|---|
| `org_id` | 204 | 458 |
| `name` | ACSE US OU | ACSE India OU |
| `short_code` | US | IN |
| `ledger_id` | 2021 | 2022 |
| `ledger_name` | ACSE US Primary | ACSE India Primary |
| `currency_code` | USD | INR |
| `chart_of_accounts_id` | 50328 | 50328 |
| `country` | US | IN |
| `bill_to_text` | 2500 Ross Ave, Dallas, TX, 75201, US | Survey No 12, Hinjewadi Phase 1, Pune, Maharashtra, 411057, IN |

### `public.ref_supplier`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `vendor_id` | 30000 | 30001 | 30004 | 30007 | 30008 |
| `vendor_name` | Flowers Martin and Kelly Inc | Robinson Nguyen and Tate | Cruz PLC Inc | Smith-Bowen Inc | Brooks Lam and Hayes LLC |
| `name_key` | flowers martin and kelly | robinson nguyen and tate | cruz | smith bowen | brooks lam and hayes |
| `vendor_number` | 1001 | 1002 | 1003 | 1004 | 1005 |
| `party_id` | 1020008 | 1020009 | 1020010 | 1020011 | 1020012 |
| `vendor_type` | SUBSCRIPTION | VENDOR | CONTRACTOR | VENDOR | VENDOR |
| `tax_id` | 20-6982358 | 86-3876606 | 22-6181620 | 52-6750028 | 40-6085186 |
| `enabled` | True | True | True | True | True |
| `terms_id` | 10000 | 10003 | 10006 | 10006 | 10003 |
| `invoice_currency_code` | USD | USD | USD | USD | USD |
| `payment_method` | EFT | EFT | CHECK | EFT | CHECK |
| `pay_group` | SUBSCRIPTION | STANDARD | STANDARD | STANDARD | STANDARD |
| `po_required` | False | True | True | True | True |
| `default_cost_centre` | 320 |  |  |  |  |
| `hold_all_payments` | False | False | False | False | False |

### `public.ref_supplier_bank`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `ext_bank_account_id` | 50000 | 50001 | 50002 | 50003 | 50004 |
| `vendor_id` | 30000 | 30001 | 30004 | 30004 | 30007 |
| `bank_account_num` | 971951794469 | 815500140444 | 661245172234 | 966247753058 | 556065725448 |
| `currency_code` | USD | USD | USD | USD | USD |
| `country_code` | US | US | US | US | US |
| `bank_name` | First Meridian Bank | Pacific Crest Bank | First Meridian Bank | Lone Star Commerce Bank | First Meridian Bank |

### `public.ref_supplier_site`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `vendor_site_id` | 7000 | 7001 | 7002 | 7003 | 7004 |
| `vendor_id` | 30000 | 30001 | 30001 | 30004 | 30007 |
| `vendor_site_code` | JACQUELINE-HQ | EAST-LYDIA-HQ | JULIECHEST | RICESIDE-HQ | TERESABURG-HQ |
| `org_id` | 204 | 204 | 204 | 204 | 204 |
| `address` | 327 Nelson Route, Jacquelineland, IL, 90699, US | 1395 Diana Locks Suite 242, East Lydiamouth, MN, 32826, US | 3287 Katelyn Wall Apt. 226, Juliechester, NY, 78673, US | 184 Rodriguez Mews, Riceside, GA, 21231, US | 489 Eric Track, Teresaburgh, OH, 21675, US |
| `address_line1` | 327 Nelson Route | 1395 Diana Locks Suite 242 | 3287 Katelyn Wall Apt. 226 | 184 Rodriguez Mews | 489 Eric Track |
| `city` | Jacquelineland | East Lydiamouth | Juliechester | Riceside | Teresaburgh |
| `state` | IL | MN | NY | GA | OH |
| `zip` | 90699 | 32826 | 78673 | 21231 | 21675 |
| `country` | US | US | US | US | US |
| `email_address` | invoices@flowers-martin-and-kelly.example | accounts@robinson-nguyen-and-tate.example | billing@robinson-nguyen-and-tate.example | ar@cruz.example | billing@smith-bowen.example |
| `remittance_email` | remit@flowers-martin-and-kelly.example | remit@robinson-nguyen-and-tate.example | remit@robinson-nguyen-and-tate.example | remit@cruz.example | remit@smith-bowen.example |
| `email_domains` | ["flowers-martin-and-kelly.example"] | ["robinson-nguyen-and-tate.example"] | ["robinson-nguyen-and-tate.example"] | ["cruz.example"] | ["smith-bowen.example"] |
| `pay_site` | True | True | True | True | True |
| `purchasing_site` | True | True | True | True | True |
| `primary_pay_site` | True | True | False | True | True |
| `terms_id` | 10000 | 10003 | 10003 | 10006 | 10006 |
| `invoice_currency_code` | USD | USD | USD | USD | USD |
| `tolerance_id` | 3 | 1 | 1 | 3 | 1 |
| `match_option` | P | R | P | P | P |
| `liability_ccid` | 12027 | 12027 | 12027 | 12027 | 12027 |

### `public.ref_sync_run`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `started_at` | 2026-09-28 13:52:57+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-30 07:23:25+00:00 | 2026-10-03 11:34:10+00:00 | 2026-10-28 02:00:00+00:00 |
| `finished_at` | 2026-09-28 13:52:58+00:00 | 2026-09-28 14:08:24+00:00 | 2026-09-30 07:23:25+00:00 | 2026-10-03 11:34:10+00:00 | 2026-10-28 02:00:00+00:00 |
| `status` | ok | ok | ok | ok | ok |
| `counts` | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… | {"ref_uom": 15, "ref_ccid": 826, "ref_terms": 12, "ref_category": 60,… |
| `triggered_by` | migrate | cli | admin-ui | admin-ui | nightly |

### `public.ref_tax_rate`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `tax_rate_id` | 10000 | 10001 | 10002 | 10003 | 10004 |
| `tax_rate_code` | US SALES EXEMPT | US SALES 6% | US SALES 7.25% | US SALES 8% | US SALES 8.25% |
| `tax_regime_code` | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX | US-SALES-TAX |
| `tax` | SALES TAX | SALES TAX | SALES TAX | SALES TAX | SALES TAX |
| `percentage_rate` | 0 | 6 | 7.25 | 8 | 8.25 |
| `active` | True | True | True | True | True |

### `public.ref_terms`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `term_id` | 10000 | 10001 | 10002 | 10003 | 10004 |
| `name` | IMMEDIATE | 7 NET | 10 NET | 15 NET | 30 NET |
| `description` | Due upon receipt | Net 7 days | Net 10 days | Net 15 days | Net 30 days |
| `enabled` | True | True | True | True | True |
| `due_days` | 0 | 7 | 10 | 15 | 30 |
| `installments` | 1 | 1 | 1 | 1 | 1 |

### `public.ref_tolerance`

| Column | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| `tolerance_id` | 1 | 2 | 3 |
| `name` | Standard | Strict | Services |
| `price_tolerance` | 2 | 0 | 5 |
| `quantity_tolerance` | 0 | 0 | 10 |
| `qty_received_tolerance` | 0 | 0 | 10 |

### `public.ref_uom`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `unit_of_measure` | Box | Day | Dozen | Each | Gram |
| `uom_code` | BX | DAY | DZ | Ea | G |
| `uom_class` | Quantity | Time | Quantity | Quantity | Weight |

### `public.review_task`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 0029807a-b0ac-45b0-93b2-d74b9a309630 | 0060fd47-8f92-4f5b-982a-a01114ba6ee4 | 00652efb-946b-496e-9cd3-48ca42f642ea | 0074d510-4f53-4130-bc02-d2b652ed36a3 | 0075a15a-ada2-4c77-9bd8-feeeaf8cdbab |
| `document_id` | 42dcbc01-d61e-42c5-a961-15cce326ac2d | 3786777a-2be5-49ec-896b-64f85fe23c09 | c43d010a-31be-493d-bb69-32672bcbe50c | 30500710-b517-4d8b-b6eb-2dae70618227 | 37b6e20f-b36a-4ce3-bf35-62d199585279 |
| `reason_codes` | ["GL_REVIEW"] | ["GL_REVIEW"] | [] | ["GL_REVIEW"] | ["GL_REVIEW"] |
| `summary` | GL line 1 (1 Gbps Dedicated Internet Reserved): 11-520-6470-0000 - 13… | GL line 1 (Load Balancing Data Transfer Standard): 11-510-6420-0000 -… | PO 4500162: line 1 -> PO line 1 (score) GL: line 1: 01-000-1670-0000 … | GL line 1 (500 Mbps Dedicated Internet On-Demand): 01-520-6470-0000 -… | GL line 1 (Event Guard Services Annual): 01-320-6160-0000 - 127 of 13… |
| `suggested_action` | confirm_gl_accounts | confirm_gl_accounts | approve | confirm_gl_accounts | confirm_gl_accounts |
| `status` | done | done | open | done | done |
| `resolved_by` | agents | agents |  | agents | agents |
| `created_at` | 2026-09-29 06:12:27+00:00 | 2026-09-29 06:12:37+00:00 | 2026-10-11 11:04:15+00:00 | 2026-09-29 06:11:21+00:00 | 2026-09-29 06:13:06+00:00 |
| `resolved_at` | 2026-09-29 06:17:02+00:00 | 2026-09-29 06:16:58+00:00 |  | 2026-09-29 06:16:54+00:00 | 2026-09-29 06:16:58+00:00 |

### `public.validation_result`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `invoice_version_id` | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 | cc90bf1f-1c00-4212-969d-a1435fd8e5f0 |
| `run_no` | 1 | 1 | 1 | 1 | 1 |
| `rule_id` | C1 | C2 | C3 | C4 | C5 |
| `rule_name` | Required fields present | Line maths | Lines add up to subtotal | Tax maths | Grand total |
| `result` | pass | pass | pass | pass | pass |
| `message` |  | 2 line(s) checked |  |  |  |
| `field_paths` | [] | [] | [] | [] | [] |
| `created_at` | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 | 2026-09-28 14:11:56+00:00 |

### `public.value_map`

| Column | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
|---|---|---|---|---|---|
| `id` | 1 | 2 | 3 | 4 | 5 |
| `map_type` | terms | terms | terms | terms | terms |
| `source_value` | Due upon receipt | Due on receipt | Payable on receipt | Immediate | Cash on delivery |
| `source_key` | due upon receipt | due on receipt | payable on receipt | immediate | cash on delivery |
| `oracle_value` | IMMEDIATE | IMMEDIATE | IMMEDIATE | IMMEDIATE | IMMEDIATE |
| `status` | active | active | active | active | active |
| `approved_by` | seed | seed | seed | seed | seed |
| `created_at` | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 | 2026-09-28 13:52:57+00:00 |
