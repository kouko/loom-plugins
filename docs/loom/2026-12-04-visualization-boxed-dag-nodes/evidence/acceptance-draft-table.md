29 個 model、35 條依賴都畫進去了，全部匯進 `int_xx_ad__new_customer_profile`。這些 model 都在 int 層，所以圖上不再標層級。

它有 15 條進來的線，一張圖會超過 180 欄寬，所以拆成 4 張，每張都畫到同一個 `int_xx_ad__new_customer_profile`。箭頭方向是上游 ▼ 下游；一個 model 有幾條線進來，就要等那幾個上游都跑完。

**圖 1：合約方案與首次簽約日**（4 條線進新表）

```
┌───────────────┐
│ int_xx_lnitem │
└───┬───────────┘
    ▼
┌───┴───────────────────────────────────────────────┐
│ int_xx_aamd__contract__plan                       │
└───┬───────────────────────────────────────────┬───┘
    ▼                                           ▼
┌───┴───────────────────────────────────┐   ┌───┴─────────────────────────────────────────────────┐
│ int_xx_abmd__contract__plan           │   │ int_xx_aamd__contract__plan_change                  │
└───┬───────────────────────────────────┘   └───┬───────────────────────────────────────────────┬─┘
    ▼                                           ▼                                               │
┌───┴───────────────────────────────────┐   ┌───┴─────────────────────────────────────────────┐ │
│ int_xx_acd__contract__plan            │   │ int_xx_aad__contract__first_contract_start_date │ │
└───┬─────────────────────────────────┬─┘   └───┬─────────────────────────────────────────────┘ │
    ▼                                 │         ▼                                               │
┌───┴───────────────────────────────┐ │     ┌───┴─────────────────────────────────────────────┐ │
│ int_xx_acd__contract__plan_change │ │     │ int_xx_ad__contract__first_contract_start_date  │ │
└───┬───────────────────────────────┘ │     └───┬─────────────────────────────────────────────┘ │
    ▼                                 ▼         ▼                                               ▼
┌───┴─────────────────────────────────┴─────────┴───────────────────────────────────────────────┴───┐
│ int_xx_ad__new_customer_profile                                                                   │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**圖 2：合約長度與補助方案**（3 條線進新表）

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ int_xx_lnitem                                                                                        │
└───┬──────────────────────────────────────────────┬───────────────────────────────────────────────┬───┘
    ▼                                              ▼                                               ▼
┌───┴──────────────────────────────────────┐   ┌───┴───────────────────────────────────────┐   ┌───┴────────────────────────────────────────────┐
│ int_xx_acd__contract__plan_length        │   │ int_xx_aamd__contract__plan_length        │   │ int_xx_acd__contract__product_ids              │
└───┬──────────────────────────────────────┘   └───┬───────────────────────────────────────┘   └───┬────────────────────────────────────────────┘
    ▼                                              ▼                                               ▼
┌───┴──────────────────────────────────────┐   ┌───┴───────────────────────────────────────┐   ┌───┴────────────────────────────────────────────┐
│ int_xx_acd__contract__plan_length_change │   │ int_xx_aamd__contract__plan_length_change │   │ int_xx_acd__contract__subsidy_programme        │
└───┬──────────────────────────────────────┘   └───┬───────────────────────────────────────┘   └───┬────────────────────────────────────────────┘
    │                                              │                                               ▼
    │                                              │                                           ┌───┴────────────────────────────────────────────┐
    │                                              │                                           │ int_xx_acd__contract__subsidy_programme_change │
    │                                              │                                           └───┬────────────────────────────────────────────┘
    ▼                                              ▼                                               ▼
┌───┴──────────────────────────────────────────────┴───────────────────────────────────────────────┴───┐
│ int_xx_ad__new_customer_profile                                                                      │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**圖 3：營收與店家地址、鄰近校園**（3 條線進新表；`int_xx_ad__store_address` 一條直接進新表，一條先進 `int_xx_ad__near_campuses`）

```
┌─────────────────────────────────────────────────────────┐                                     ┌──────────────────────────────────────┐   ┌──────────────────────────┐
│ int_sd__daily_sales_data                                │                                     │ int_xx_aud__near_campuses__by_campus │   │ int_xx_ad__store_address │
└───┬─────────────────────────────────────────────────────┘                                     └───┬──────────────────────────────────┘   └───┬────────────────┬─────┘
    ▼                                                                                               ▼                                          ▼                │
┌───┴─────────────────────────────────────────────────────┐                                     ┌───┴──────────────────────────────────────────┴──┐             │
│ int_sd__monthly_sales_data__by_platform_service_payment │                                     │ int_xx_ad__near_campuses                        │             │
└───┬─────────────────────────────────────────────────────┘                                     └───┬─────────────────────────────────────────────┘             │
    ▼                                                                                               │                                                           │
┌───┴──────────────────────────────────────────────┐   ┌───────────────────────────────────┐        │                                                           │
│ int_sd__smd__sales_data_monthly__by_service_type │   │ int_xx_ad__product_acme1_store_id │        │                                                           │
└───┬──────────────────────────────────────────────┘   └───┬───────────────────────────────┘        │                                                           │
    ▼                                                      ▼                                        │                                                           │
┌───┴──────────────────────────────────────────────────────┴───────────────────────────────┐        │                                                           │
│ int_xx_acd__operation_data__sales_data_monthly__by_service_type                          │        │                                                           │
└───┬──────────────────────────────────────────────────────────────────────────────────────┘        │                                                           │
    ▼                                                                                               ▼                                                           ▼
┌───┴───────────────────────────────────────────────────────────────────────────────────────────────┴───────────────────────────────────────────────────────────┴─────┐
│ int_xx_ad__new_customer_profile                                                                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**圖 4：直接進新表的店家屬性**（5 條線進新表）

```
┌───────────────────┐  ┌─────────────────────────────────┐  ┌──────────────────────────┐  ┌──────────────────────────────┐  ┌──────────────────────────────────────────────┐
│ int_xx_ad__region │  │ int_xx_ad__store_classification │  │ int_xx_ad__sales_channel │  │ int_xx_ad__assignment_status │  │ int_xx_ad__store_open_status_before_received │
└───┬───────────────┘  └───┬─────────────────────────────┘  └───┬──────────────────────┘  └───┬──────────────────────────┘  └───┬──────────────────────────────────────────┘
    ▼                      ▼                                    ▼                             ▼                                 ▼
┌───┴──────────────────────┴────────────────────────────────────┴─────────────────────────────┴─────────────────────────────────┴──────────────────────────────────────────┐
│ int_xx_ad__new_customer_profile                                                                                                                                          │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

各張圖底部的 `int_xx_ad__new_customer_profile` 是同一個 model；圖 1 和圖 2 頂端的 `int_xx_lnitem` 也是同一個 model。

每個 model 的說明（Purpose 欄照原資料，只把 `int_xx_ad__near_campuses` 那格裡的代號 A1、A3 換成 model 名稱；「圖」是它出現在第幾張圖）：

| Model | 圖 | Purpose |
|---|---|---|
| `int_xx_lnitem` | 1、2 | contract line items; source of every contract model |
| `int_xx_aamd__contract__plan` | 1 | plan per module |
| `int_xx_abmd__contract__plan` | 1 | intermediate |
| `int_xx_acd__contract__plan` | 1 | population: any module under contract this month |
| `int_xx_acd__contract__plan_change` | 1 | plan change, all modules |
| `int_xx_aamd__contract__plan_change` | 1 | plan change, three named modules |
| `int_xx_aad__contract__first_contract_start_date` | 1 | intermediate |
| `int_xx_ad__contract__first_contract_start_date` | 1 | first contract month to exclude |
| `int_xx_acd__contract__plan_length` | 2 | contract length, all modules |
| `int_xx_acd__contract__plan_length_change` | 2 | contract length change, all modules |
| `int_xx_aamd__contract__plan_length` | 2 | contract length per module |
| `int_xx_aamd__contract__plan_length_change` | 2 | contract length change per module |
| `int_xx_acd__contract__product_ids` | 2 | intermediate |
| `int_xx_acd__contract__subsidy_programme` | 2 | subsidy programme flag |
| `int_xx_acd__contract__subsidy_programme_change` | 2 | subsidy programme, this and last month |
| `int_sd__daily_sales_data` | 3 | daily sales |
| `int_sd__monthly_sales_data__by_platform_service_payment` | 3 | monthly sales |
| `int_sd__smd__sales_data_monthly__by_service_type` | 3 | store × month revenue by service type |
| `int_xx_ad__product_acme1_store_id` | 3 | store to customer id |
| `int_xx_acd__operation_data__sales_data_monthly__by_service_type` | 3 | revenue source: customer × month |
| `int_xx_ad__store_address` | 3 | city, district, metro area |
| `int_xx_aud__near_campuses__by_campus` | 3 | per-campus data |
| `int_xx_ad__near_campuses` | 3 | campus trade area; reads `int_xx_ad__store_address` and `int_xx_aud__near_campuses__by_campus` |
| `int_xx_ad__region` | 4 | region filter |
| `int_xx_ad__store_classification` | 4 | business type |
| `int_xx_ad__sales_channel` | 4 | inbound channel |
| `int_xx_ad__assignment_status` | 4 | lead source |
| `int_xx_ad__store_open_status_before_received` | 4 | status before opening |
| `int_xx_ad__new_customer_profile` | 1–4 | the new table every line feeds |
