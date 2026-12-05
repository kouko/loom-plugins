# Small lineage (synthetic, for acceptance testing)

| Model | Purpose |
|---|---|
| stg_web__session_events_by_device_and_country | one row per session event |
| stg_app__in_app_purchase_receipts_validated | validated store receipts |
| stg_crm__customer_master_with_consent_flags | customer master with consent |
| int_customer_activity__daily_rollup_by_channel | daily activity per customer and channel |
| fct_customer_revenue__monthly_by_acquisition_source | monthly revenue per acquisition source |

| Upstream | Downstream |
|---|---|
| stg_web__session_events_by_device_and_country | int_customer_activity__daily_rollup_by_channel |
| stg_app__in_app_purchase_receipts_validated | int_customer_activity__daily_rollup_by_channel |
| stg_crm__customer_master_with_consent_flags | int_customer_activity__daily_rollup_by_channel |
| int_customer_activity__daily_rollup_by_channel | fct_customer_revenue__monthly_by_acquisition_source |
| stg_crm__customer_master_with_consent_flags | fct_customer_revenue__monthly_by_acquisition_source |
