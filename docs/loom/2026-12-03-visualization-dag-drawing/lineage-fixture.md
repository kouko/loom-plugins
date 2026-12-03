# Lineage fixture — anonymized dbt DAG (2026-12-03)

Anonymized copy of a real lineage a user asked loom-visualization to draw on
2026-12-03. Edges are unchanged; model names keep their original lengths and
layer prefixes, with project-specific words replaced. Acceptance #2 redraws
this DAG with the updated skill.

## Models

| Code | Model | Purpose |
|---|---|---|
| R | int_xx_lnitem | contract line items; source of every contract model |
| P1 | int_xx_aamd__contract__plan | plan per module |
| P2 | int_xx_abmd__contract__plan | intermediate |
| P3 | int_xx_acd__contract__plan | population: any module under contract this month |
| C1 | int_xx_acd__contract__plan_change | plan change, all modules |
| C2 | int_xx_aamd__contract__plan_change | plan change, three named modules |
| F1 | int_xx_aad__contract__first_contract_start_date | intermediate |
| F2 | int_xx_ad__contract__first_contract_start_date | first contract month to exclude |
| L1 | int_xx_acd__contract__plan_length | contract length, all modules |
| L2 | int_xx_acd__contract__plan_length_change | contract length change, all modules |
| L3 | int_xx_aamd__contract__plan_length | contract length per module |
| L4 | int_xx_aamd__contract__plan_length_change | contract length change per module |
| G1 | int_xx_acd__contract__product_ids | intermediate |
| G2 | int_xx_acd__contract__subsidy_programme | subsidy programme flag |
| G3 | int_xx_acd__contract__subsidy_programme_change | subsidy programme, this and last month |
| S1 | int_sd__daily_sales_data | daily sales |
| S2 | int_sd__monthly_sales_data__by_platform_service_payment | monthly sales |
| S3 | int_sd__smd__sales_data_monthly__by_service_type | store × month revenue by service type |
| S4 | int_xx_ad__product_acme1_store_id | store to customer id |
| S5 | int_xx_acd__operation_data__sales_data_monthly__by_service_type | revenue source: customer × month |
| A1 | int_xx_ad__store_address | city, district, metro area |
| A3 | int_xx_aud__near_campuses__by_campus | per-campus data |
| A2 | int_xx_ad__near_campuses | campus trade area; reads A1 and A3 |
| X1 | int_xx_ad__region | region filter |
| X2 | int_xx_ad__store_classification | business type |
| X3 | int_xx_ad__sales_channel | inbound channel |
| X4 | int_xx_ad__assignment_status | lead source |
| X5 | int_xx_ad__store_open_status_before_received | status before opening |
| NEW | int_xx_ad__new_customer_profile | the new table every line feeds |

## Edges (upstream → downstream)

| Upstream | Downstream |
|---|---|
| R | P1 |
| R | L1 |
| R | L3 |
| R | G1 |
| P1 | P2 |
| P1 | C2 |
| P2 | P3 |
| P3 | C1 |
| P3 | NEW |
| C1 | NEW |
| C2 | F1 |
| C2 | NEW |
| F1 | F2 |
| F2 | NEW |
| L1 | L2 |
| L2 | NEW |
| L3 | L4 |
| L4 | NEW |
| G1 | G2 |
| G2 | G3 |
| G3 | NEW |
| S1 | S2 |
| S2 | S3 |
| S3 | S5 |
| S4 | S5 |
| S5 | NEW |
| A1 | A2 |
| A1 | NEW |
| A3 | A2 |
| A2 | NEW |
| X1 | NEW |
| X2 | NEW |
| X3 | NEW |
| X4 | NEW |
| X5 | NEW |
