這個 lineage 的 29 個 model 最後全部匯進 `int_xx_ad__new_customer_profile`。它有 15 條上游線，一張圖放不下（超過 180 欄寬），所以我拆成 5 張圖，每張都結束在同一個 `int_xx_ad__new_customer_profile`。所有 model 都在 int 層，所以圖裡不另外標層級。資料來源：[lineage-fixture.md](../../2026-12-03-visualization-dag-drawing/lineage-fixture.md)。

箭頭從上游指向下游；一個 box 收到幾條線，就要等這幾個上游都跑完。

**圖 1：合約方案與首次合約月份**

```
┌───────────────────────────────────────┐
│ int_xx_lnitem                         │
└───────────────────┬───────────────────┘
                    ▼
┌───────────────────┴───────────────────────────────────────────────────────────────────────────────┐
│ int_xx_aamd__contract__plan                                                                       │
└───────────────────┬─────────────────────────────────────────────────┬─────────────────────────────┘
                    ▼                                                 ▼
   ┌────────────────┴───────────────────┐    ┌────────────────────────┴─────────────────────────────┐
   │ int_xx_abmd__contract__plan        │    │ int_xx_aamd__contract__plan_change                   │
   └────────────────┬───────────────────┘    └────────────────────────┬───────────────────────────┬─┘
                    ▼                                                 ▼                           │
┌───────────────────┴───────────────────┐    ┌────────────────────────┴────────────────────────┐  │
│ int_xx_acd__contract__plan            │    │ int_xx_aad__contract__first_contract_start_date │  │
└┬──────────────────┬───────────────────┘    └────────────────────────┬────────────────────────┘  │
 │                  ▼                                                 ▼                           │
 │ ┌────────────────┴───────────────────┐    ┌────────────────────────┴────────────────────────┐  │
 │ │ int_xx_acd__contract__plan_change  │    │ int_xx_ad__contract__first_contract_start_date  │  │
 │ └────────────────┬───────────────────┘    └────────────────────────┬────────────────────────┘  │
 ▼                  ▼                                                 ▼                           ▼
┌┴──────────────────┴─────────────────────────────────────────────────┴───────────────────────────┴─┐
│ int_xx_ad__new_customer_profile                                                                   │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**圖 2：合約長度與補助方案**

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ int_xx_lnitem                                                                                                                            │
└───────────────────┬────────────────────────────────────────────┬─────────────────────────────────────────────────┬───────────────────────┘
                    ▼                                            ▼                                                 ▼
┌───────────────────┴───────────────────┐    ┌───────────────────┴────────────────────────┐    ┌───────────────────┴───────────────────────┐
│ int_xx_acd__contract__plan_length     │    │ int_xx_aamd__contract__plan_length         │    │ int_xx_acd__contract__product_ids         │
└───────────────────┬───────────────────┘    └───────────────────┬────────────────────────┘    └───────────────────┬───────────────────────┘
                    ▼                                            ▼                                                 ▼
┌───────────────────┴───────────────────────┐  ┌─────────────────┴──────────────────────────┐  ┌───────────────────┴───────────────────────┐
│ int_xx_acd__contract__plan_length_change  │  │ int_xx_aamd__contract__plan_length_change  │  │ int_xx_acd__contract__subsidy_programme   │
└───────────────────┬───────────────────────┘  └─────────────────┬──────────────────────────┘  └───────────────────┬───────────────────────┘
                    │                                            │                                                 ▼
                    │                                            │                        ┌────────────────────────┴───────────────────────┐
                    │                                            │                        │ int_xx_acd__contract__subsidy_programme_change │
                    │                                            │                        └────────────────────────┬───────────────────────┘
                    ▼                                            ▼                                                 ▼
┌───────────────────┴────────────────────────────────────────────┴─────────────────────────────────────────────────┴───────────────────────┐
│ int_xx_ad__new_customer_profile                                                                                                          │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**圖 3：營收**

```
┌────────────────────────────────────────────────────────────┐
│ int_sd__daily_sales_data                                   │
└───────────────────┬────────────────────────────────────────┘
                    ▼
┌───────────────────┴────────────────────────────────────────┐
│ int_sd__monthly_sales_data__by_platform_service_payment    │
└───────────────────┬────────────────────────────────────────┘
                    ▼
┌───────────────────┴────────────────────────────────────────┐    ┌──────────────────────────────────────┐
│ int_sd__smd__sales_data_monthly__by_service_type           │    │ int_xx_ad__product_acme1_store_id    │
└───────────────────┬────────────────────────────────────────┘    └──────────────────┬───────────────────┘
                    ▼                                                                ▼
┌───────────────────┴────────────────────────────────────────────────────────────────┴───────────────────┐
│ int_xx_acd__operation_data__sales_data_monthly__by_service_type                                        │
└─────────────────────────────────────────────────┬──────────────────────────────────────────────────────┘
                                                  ▼
┌─────────────────────────────────────────────────┴──────────────────────────────────────────────────────┐
│ int_xx_ad__new_customer_profile                                                                        │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**圖 4：店家地址與校園商圈**

```
┌──────────────────────────────┐    ┌──────────────────────────────────────┐
│ int_xx_ad__store_address     │    │ int_xx_aud__near_campuses__by_campus │
└─┬─────────────────┬──────────┘    └──────────────────┬───────────────────┘
  │                 ▼                                  ▼
  │  ┌──────────────┴──────────────────────────────────┴───────────────────┐
  │  │ int_xx_ad__near_campuses                                            │
  │  └──────────────────────────────────┬──────────────────────────────────┘
  ▼                                     ▼
┌─┴─────────────────────────────────────┴──────────────────────────────────┐
│ int_xx_ad__new_customer_profile                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

**圖 5：直接匯入的店家屬性**

```
┌───────────────────┐  ┌─────────────────────────────────┐  ┌──────────────────────────┐  ┌──────────────────────────────┐  ┌──────────────────────────────────────────────┐
│ int_xx_ad__region │  │ int_xx_ad__store_classification │  │ int_xx_ad__sales_channel │  │ int_xx_ad__assignment_status │  │ int_xx_ad__store_open_status_before_received │
└─────────┬─────────┘  └────────────────┬────────────────┘  └─────────────┬────────────┘  └───────────────┬──────────────┘  └───────────────────────┬──────────────────────┘
          ▼                             ▼                                 ▼                               ▼                                         ▼
┌─────────┴─────────────────────────────┴─────────────────────────────────┴───────────────────────────────┴─────────────────────────────────────────┴──────────────────────┐
│ int_xx_ad__new_customer_profile                                                                                                                                          │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

5 張圖裡的 `int_xx_ad__new_customer_profile` 是同一個 model；圖 1 和圖 2 的 `int_xx_lnitem` 也是同一個 model。

**每個 model 的說明**（照資料的 Purpose 欄原文）

| Model | 說明 |
|---|---|
| int_xx_lnitem | contract line items; source of every contract model |
| int_xx_aamd__contract__plan | plan per module |
| int_xx_abmd__contract__plan | intermediate |
| int_xx_acd__contract__plan | population: any module under contract this month |
| int_xx_acd__contract__plan_change | plan change, all modules |
| int_xx_aamd__contract__plan_change | plan change, three named modules |
| int_xx_aad__contract__first_contract_start_date | intermediate |
| int_xx_ad__contract__first_contract_start_date | first contract month to exclude |
| int_xx_acd__contract__plan_length | contract length, all modules |
| int_xx_acd__contract__plan_length_change | contract length change, all modules |
| int_xx_aamd__contract__plan_length | contract length per module |
| int_xx_aamd__contract__plan_length_change | contract length change per module |
| int_xx_acd__contract__product_ids | intermediate |
| int_xx_acd__contract__subsidy_programme | subsidy programme flag |
| int_xx_acd__contract__subsidy_programme_change | subsidy programme, this and last month |
| int_sd__daily_sales_data | daily sales |
| int_sd__monthly_sales_data__by_platform_service_payment | monthly sales |
| int_sd__smd__sales_data_monthly__by_service_type | store × month revenue by service type |
| int_xx_ad__product_acme1_store_id | store to customer id |
| int_xx_acd__operation_data__sales_data_monthly__by_service_type | revenue source: customer × month |
| int_xx_ad__store_address | city, district, metro area |
| int_xx_aud__near_campuses__by_campus | per-campus data |
| int_xx_ad__near_campuses | campus trade area; reads A1 and A3 |
| int_xx_ad__region | region filter |
| int_xx_ad__store_classification | business type |
| int_xx_ad__sales_channel | inbound channel |
| int_xx_ad__assignment_status | lead source |
| int_xx_ad__store_open_status_before_received | status before opening |
| int_xx_ad__new_customer_profile | the new table every line feeds |
