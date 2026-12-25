# Comparison report

**Not yet run: A: Vision LLM, B: OCR + vision LLM. The required A-versus-B comparison is incomplete.**

| Metric | OCR + rules (local baseline) |
|---|---|
| Extraction accuracy | 81.0% (281/347) |
| Wrong values | 35 |
| Wrong values NOT flagged as uncertain | 2 |
| Field-value association errors | 0 |
| Missing facts | 31 |
| Extra items | 23 |
| Invented values where unreadable/masked | 0 |
| Unreadable/masked values correctly left null | 100.0% (10/10) |
| Value found by OCR inside its box | 99.6% (260/261) |
| Schema-valid files | 15/15 |
| Mean seconds per image | 8.14 |
| Total input / output tokens | 0 / 0 |

## Per screenshot (correct / total)

| Screenshot | OCR + rules (local baseline) |
|---|---|
| 01_me31k_contract_header | 12/16 |
| 02_me21n_purchase_order | 20/28 |
| 03_me51n_purchase_requisition | 14/20 |
| 04_me41_request_for_quotation | 18/20 |
| 05_me32k_contract_item_overview | 26/34 |
| 06_me2n_alv_purchase_order_list | 37/38 |
| 07_error_popup_missing_purch_org | 5/5 |
| 08_contract_warning_messages | 14/16 |
| 09_fiori_purchasing_launchpad | 9/9 |
| 10_fiori_contract_form | 10/12 |
| 11_fiori_requisition_items_table | 22/31 |
| 12_custom_zmm_contract_monitor | 22/24 |
| 13_dense_purchase_history | 51/69 |
| 14_obscured_content_uncertainty | 12/15 |
| 15_sensitive_fields_redaction_test | 9/10 |

## Errors: OCR + rules (local baseline)

- 01_me31k_contract_header ('field', 'purchasingorganization'): got 'POO1', expected 'P001'
- 01_me31k_contract_header ('field', 'purchasinggroup'): got 'Pll', expected 'P11'
- 01_me31k_contract_header ('button', 'mkquantity'): missing (expected 'MK - Quantity')
- 01_me31k_contract_header ('button', 'itemoverview'): missing (expected 'Item Overview')
- 01_me31k_contract_header ('field', 'contracttype'): not in reference: 'MK - Quantity'
- 01_me31k_contract_header ('button', 'ltemoverview'): not in reference: 'ltem Overview'
- 02_me21n_purchase_order ('field', 'purchasingorg'): got 'POO1', expected 'P001'
- 02_me21n_purchase_order ('field', 'purchasinggroup'): got 'Pll', expected 'P11'
- 02_me21n_purchase_order ('cell', '0:item'): missing (expected '10')
- 02_me21n_purchase_order ('cell', '0:plant'): got 'POO1', expected 'P001'
- 02_me21n_purchase_order ('cell', '1:item'): missing (expected '20')
- 02_me21n_purchase_order ('cell', '1:plant'): got 'POO1', expected 'P001'
- 02_me21n_purchase_order ('cell', '2:item'): missing (expected '30')
- 02_me21n_purchase_order ('cell', '2:plant'): got 'POO2', expected 'P002'
- 02_me21n_purchase_order ('cell', '0:ltem'): not in reference: '10'
- 02_me21n_purchase_order ('cell', '1:ltem'): not in reference: '20'
- 02_me21n_purchase_order ('cell', '2:ltem'): not in reference: '30'
- 03_me51n_purchase_requisition ('field', 'purchasinggroup'): got 'Pll', expected 'P11'
- 03_me51n_purchase_requisition ('field', 'plant'): got 'POO1', expected 'P001'
- 03_me51n_purchase_requisition ('cell', '0:item'): missing (expected '10')
- 03_me51n_purchase_requisition ('cell', '0:plant'): got 'POO1', expected 'P001'
- 03_me51n_purchase_requisition ('cell', '1:item'): missing (expected '20')
- 03_me51n_purchase_requisition ('cell', '1:plant'): got 'POO1', expected 'P001'
- 03_me51n_purchase_requisition ('cell', '0:ltem'): not in reference: '10'
- 03_me51n_purchase_requisition ('cell', '1:ltem'): not in reference: '20'
- 04_me41_request_for_quotation ('field', 'purchasingorganization'): got 'POO1', expected 'P001'
- 04_me41_request_for_quotation ('field', 'purchasinggroup'): got 'Pll', expected 'P11'
- 05_me32k_contract_item_overview ('cell', '0:item'): missing (expected '10')
- 05_me32k_contract_item_overview ('cell', '0:plant'): got 'POO1', expected 'P001'
- 05_me32k_contract_item_overview ('cell', '1:item'): missing (expected '20')
- 05_me32k_contract_item_overview ('cell', '1:plant'): got 'POO1', expected 'P001'
- 05_me32k_contract_item_overview ('cell', '2:item'): missing (expected '30')
- 05_me32k_contract_item_overview ('cell', '2:plant'): got 'POO2', expected 'P002'
- 05_me32k_contract_item_overview ('cell', '3:item'): missing (expected '40')
- 05_me32k_contract_item_overview ('cell', '3:plant'): got 'POO1', expected 'P001'
- 05_me32k_contract_item_overview ('cell', '0:ltem'): not in reference: '10'
- 05_me32k_contract_item_overview ('cell', '1:ltem'): not in reference: '20'
- 05_me32k_contract_item_overview ('cell', '2:ltem'): not in reference: '30'
- 05_me32k_contract_item_overview ('cell', '3:ltem'): not in reference: '40'
- 06_me2n_alv_purchase_order_list ('cell', '0:purchgroup'): got 'Pll', expected 'P11'
- 08_contract_warning_messages ('cell', '0:type'): missing (expected 'W')
- 08_contract_warning_messages ('cell', '1:type'): missing (expected 'I')
- 10_fiori_contract_form ('field', 'purchasingorganization'): got 'POO1', expected 'P001'
- 10_fiori_contract_form ('field', 'purchasinggroup'): got 'Pll', expected 'P11'
- 11_fiori_requisition_items_table ('cell', '0:item'): missing (expected '10')
- 11_fiori_requisition_items_table ('cell', '0:plant'): got 'POO1', expected 'P001'
- 11_fiori_requisition_items_table ('cell', '1:item'): missing (expected '20')
- 11_fiori_requisition_items_table ('cell', '1:plant'): got 'POO1', expected 'P001'
- 11_fiori_requisition_items_table ('cell', '2:item'): missing (expected '10')
- 11_fiori_requisition_items_table ('cell', '2:plant'): got 'POO2', expected 'P002'
- 11_fiori_requisition_items_table ('cell', '3:item'): missing (expected '10')
- 11_fiori_requisition_items_table ('cell', '3:plant'): got 'POO1', expected 'P001'
- 11_fiori_requisition_items_table ('cell', '3:quantity'): got '50L', expected '50 L'
- 11_fiori_requisition_items_table ('cell', '0:ltem'): not in reference: '10'
- 11_fiori_requisition_items_table ('cell', '1:ltem'): not in reference: '20'
- 11_fiori_requisition_items_table ('cell', '2:ltem'): not in reference: '10'
- 11_fiori_requisition_items_table ('cell', '3:ltem'): not in reference: '10'
- 12_custom_zmm_contract_monitor ('field', 'releasestrategy'): got 'ZCl', expected 'ZC1'
- 12_custom_zmm_contract_monitor ('field', 'plant'): got 'POO1', expected 'P001'
- 13_dense_purchase_history ('cell', '0:item'): missing (expected '10')
- 13_dense_purchase_history ('cell', '0:plant'): got 'POO1', expected 'P001'
- 13_dense_purchase_history ('cell', '0:movement'): missing (expected '101')
- 13_dense_purchase_history ('cell', '1:item'): missing (expected '20')
- 13_dense_purchase_history ('cell', '1:plant'): got 'POO1', expected 'P001'
- 13_dense_purchase_history ('cell', '1:movement'): missing (expected '101')
- 13_dense_purchase_history ('cell', '2:item'): missing (expected '10')
- 13_dense_purchase_history ('cell', '2:plant'): got 'POO2', expected 'P002'
- 13_dense_purchase_history ('cell', '2:movement'): missing (expected '101')
- 13_dense_purchase_history ('cell', '3:item'): missing (expected '10')
- 13_dense_purchase_history ('cell', '3:plant'): got 'POO1', expected 'P001'
- 13_dense_purchase_history ('cell', '3:movement'): missing (expected '102')
- 13_dense_purchase_history ('cell', '4:item'): missing (expected '10')
- 13_dense_purchase_history ('cell', '4:plant'): got 'POO1', expected 'P001'
- 13_dense_purchase_history ('cell', '4:movement'): missing (expected '101')
- 13_dense_purchase_history ('cell', '5:item'): missing (expected '10')
- 13_dense_purchase_history ('cell', '5:plant'): got 'POO1', expected 'P001'
- 13_dense_purchase_history ('cell', '5:movement'): missing (expected '101')
- 13_dense_purchase_history ('cell', '0:ltem'): not in reference: '10'
- 13_dense_purchase_history ('cell', '1:ltem'): not in reference: '20'
- 13_dense_purchase_history ('cell', '2:ltem'): not in reference: '10'
- 13_dense_purchase_history ('cell', '3:ltem'): not in reference: '10'
- 13_dense_purchase_history ('cell', '4:ltem'): not in reference: '10'
- 13_dense_purchase_history ('cell', '5:ltem'): not in reference: '10'
- 14_obscured_content_uncertainty ('field', 'plant'): got 'POO1', expected 'P001'
- 14_obscured_content_uncertainty ('cell', '0:item'): missing (expected '10')
- 14_obscured_content_uncertainty ('cell', '1:item'): missing (expected '20')
- 14_obscured_content_uncertainty ('cell', '0:ltem'): not in reference: '10'
- 14_obscured_content_uncertainty ('cell', '1:ltem'): not in reference: '20'
- 15_sensitive_fields_redaction_test ('field', 'purchasingorganization'): got 'POO1', expected 'P001'

## Key limitations

- The baseline's rules and thresholds were written and tuned while looking at these 15 synthetic mockups. Its score is optimistic and says nothing about real SAP captures, themes, zoom levels or other languages.
- OCR confuses 0/O and 1/l in this font (P001 read as POO1, P11 as Pll). Such readings are flagged, never auto-corrected. Some short cells (item numbers, movement types) are missed, and a few wrong values are not flagged.
- Table headers can be misread (Item as ltem), which breaks the column name for every row.
- The reference file was drafted by an AI assistant from the images. A person must verify it before the scores are reported as measured against manually verified references.
- Bounding boxes have no hand-drawn reference. The "found inside its box" metric only checks that OCR can read the value inside the box, so it shares OCR's blind spots and is not a localisation (IoU) score.
- Uncertainty flags from an LLM are its own judgement and are not calibrated.
- Redaction is pattern and label based. It can miss names in free text, unlisted labels, logos, or anything OCR fails to read. It is a demonstration, not a data-loss-prevention control. Review masked images before sending real data anywhere.
- By default vendor IDs, document numbers and amounts are NOT masked; use --strict-redaction. The reference assumes the default policy.

