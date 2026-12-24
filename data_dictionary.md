# Bluestock Mutual Fund Analytics – Data Dictionary

## 1. Investor Transactions
**Source:** `investor_transactions.csv`  
**Records:** 32,778 | **Columns:** 13

| Column | Data Type | Business Definition |
|---|---|---|
| investor_id | String | Unique investor identifier |
| transaction_date | Date | Date of transaction |
| amfi_code | Integer | Mutual fund scheme AMFI code |
| transaction_type | String | SIP, Lumpsum or Redemption |
| amount_inr | Integer | Transaction amount in INR |
| state | String | Investor's state |
| city | String | Investor's city |
| city_tier | String | Classification of city |
| age_group | String | Investor age category |
| gender | String | Investor gender |
| annual_income_lakh | Float | Annual income in lakhs |
| payment_mode | String | Transaction payment method |
| kyc_status | String | Investor KYC verification status |

## 2. Portfolio Holdings
**Source:** `portfolio_holdings.csv`  
**Records:** 322 | **Columns:** 8

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Mutual fund scheme AMFI code |
| stock_symbol | String | Stock market symbol |
| stock_name | String | Company or stock name |
| sector | String | Industry sector |
| weight_pct | Float | Stock weight in portfolio percentage |
| market_value_cr | Float | Market value in crore |
| current_price_inr | Float | Current stock price in INR |
| portfolio_date | Date | Portfolio reporting date |

## 3. Benchmark Indices
**Source:** `benchmark_indices.csv`  
**Records:** 8,050 | **Columns:** 3

| Column | Data Type | Business Definition |
|---|---|---|
| date | Date | Index observation date |
| index_name | String | Benchmark index name |
| close_value | Float | Closing index value |

## 4. Fund Master
**Source:** `fund_master.csv`  
**Records:** 40 | **Columns:** 15

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Unique AMFI scheme code |
| fund_house | String | Mutual fund company |
| scheme_name | String | Mutual fund scheme name |
| category | String | Fund category |
| sub_category | String | Fund subcategory |
| plan | String | Regular or Direct plan |
| launch_date | Date | Scheme launch date |
| benchmark | String | Benchmark index |
| expense_ratio_pct | Float | Annual expense ratio percentage |
| exit_load_pct | Float | Exit load percentage |
| min_sip_amount | Integer | Minimum SIP investment amount |
| min_lumpsum_amount | Integer | Minimum lump sum investment |
| fund_manager | String | Fund manager name |
| risk_category | String | Risk classification |
| sebi_category_code | String | SEBI category code |

## 5. NAV History
**Source:** `nav_history.csv`  
**Records:** 46,000 | **Columns:** 3

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Mutual fund scheme AMFI code |
| date | Date | NAV observation date |
| nav | Float | Net Asset Value per unit |

## 6. AUM by Fund House
**Source:** `aum_by_fund_house.csv`  
**Records:** 90 | **Columns:** 5

| Column | Data Type | Business Definition |
|---|---|---|
| date | Date | AUM reporting date |
| fund_house | String | Mutual fund company |
| aum_lakh_crore | Float | Assets under management in lakh crore |
| aum_crore | Integer | Assets under management in crore |
| num_schemes | Integer | Number of schemes managed |

## 7. Monthly SIP Inflows
**Source:** `monthly_sip_inflows.csv`  
**Records:** 48 | **Columns:** 6

| Column | Data Type | Business Definition |
|---|---|---|
| month | String | Reporting month |
| sip_inflow_crore | Integer | Monthly SIP inflow in crore |
| active_sip_accounts_crore | Float | Active SIP accounts in crore |
| new_sip_accounts_lakh | Float | New SIP accounts in lakh |
| sip_aum_lakh_crore | Float | SIP AUM in lakh crore |
| yoy_growth_pct | Float | Year-over-year growth percentage |

## 8. Category Inflows
**Source:** `category_inflows.csv`  
**Records:** 144 | **Columns:** 3

| Column | Data Type | Business Definition |
|---|---|---|
| month | String | Reporting month |
| category | String | Mutual fund category |
| net_inflow_crore | Float | Net investment inflow in crore |

## 9. Industry Folio Count
**Source:** `industry_folio_count.csv`  
**Records:** 21 | **Columns:** 6

| Column | Data Type | Business Definition |
|---|---|---|
| month | String | Reporting month |
| total_folios_crore | Float | Total folios in crore |
| equity_folios_crore | Float | Equity folios in crore |
| debt_folios_crore | Float | Debt folios in crore |
| hybrid_folios_crore | Float | Hybrid folios in crore |
| others_folios_crore | Float | Other category folios in crore |

## 10. Scheme Performance
**Source:** `scheme_performance.csv`  
**Records:** 40 | **Columns:** 19

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Mutual fund scheme AMFI code |
| scheme_name | String | Mutual fund scheme name |
| fund_house | String | Mutual fund company |
| category | String | Fund category |
| plan | String | Investment plan |
| return_1yr_pct | Float | One-year return percentage |
| return_3yr_pct | Float | Three-year return percentage |
| return_5yr_pct | Float | Five-year return percentage |
| benchmark_3yr_pct | Float | Three-year benchmark return |
| alpha | Float | Risk-adjusted excess return measure |
| beta | Float | Market sensitivity measure |
| sharpe_ratio | Float | Risk-adjusted return measure |
| sortino_ratio | Float | Downside risk-adjusted return measure |
| std_dev_ann_pct | Float | Annualised standard deviation |
| max_drawdown_pct | Float | Maximum observed decline percentage |
| aum_crore | Integer | Assets under management in crore |
| expense_ratio_pct | Float | Annual expense ratio percentage |
| morningstar_rating | Integer | Morningstar scheme rating |
| risk_grade | String | Fund risk classification |

## Database Design

The SQLite database `bluestock_mf.db` uses a star schema consisting of:

- **Dimension tables:** `dim_fund`, `dim_date`
- **Fact tables:** `fact_nav`, `fact_transactions`, `fact_performance`, `fact_aum`

Primary keys and foreign keys connect the fact tables to the relevant dimensions.

## Data Sources

- Original CSV datasets supplied for the Bluestock Mutual Fund Analytics internship project.
- Live NAV data fetched from MFAPI (`https://api.mfapi.in/`).

**Note:** Data types listed above represent the original CSV data types observed during inspection. Dates are converted to date format during cleaning.