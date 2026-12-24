SELECT
    fund_house,
    SUM(aum_crore) AS total_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC
LIMIT 5;
-- Query 2: Average NAV per month

SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_id = d.date_id
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;

    -- Query 3: SIP Year-over-Year Growth

WITH yearly_sip AS (
    SELECT
        d.year,
        SUM(t.amount_inr) AS total_sip
    FROM fact_transactions t
    JOIN dim_date d
        ON t.date_id = d.date_id
    WHERE UPPER(t.transaction_type) = 'SIP'
    GROUP BY d.year
)
SELECT
    year,
    total_sip,
    LAG(total_sip) OVER (ORDER BY year) AS previous_year_sip,
    ROUND(
        (total_sip - LAG(total_sip) OVER (ORDER BY year))
        * 100.0 /
        NULLIF(LAG(total_sip) OVER (ORDER BY year), 0),
        2
    ) AS yoy_growth_percentage
FROM yearly_sip
ORDER BY year;

-- Query 4: Transactions by State

SELECT
    state,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount_inr
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- Query 5: Funds with Expense Ratio Below 1%

SELECT
    f.scheme_name,
    f.fund_house,
    p.expense_ratio_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
WHERE p.expense_ratio_pct < 1.0
ORDER BY p.expense_ratio_pct ASC;

-- Query 6: Top 5 Funds by 3-Year Returns

SELECT
    f.scheme_name,
    f.fund_house,
    p.return_3yr_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 5;

-- Query 7: Transactions by Transaction Type

SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_transactions DESC;

-- Query 8: Investor Demographics by Age Group

SELECT
    age_group,
    COUNT(DISTINCT investor_id) AS total_investors,
    SUM(amount_inr) AS total_investment
FROM fact_transactions
GROUP BY age_group
ORDER BY total_investors DESC;

-- Query 9: Fund House AUM Trends

SELECT
    fund_house,
    d.year,
    d.month,
    d.month_name,
    SUM(a.aum_crore) AS total_aum_crore
FROM fact_aum a
JOIN dim_date d
    ON a.date_id = d.date_id
GROUP BY
    fund_house,
    d.year,
    d.month,
    d.month_name
ORDER BY
    fund_house,
    d.year,
    d.month;

    -- Query 10: KYC Status Analysis

SELECT
    kyc_status,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT investor_id) AS total_investors,
    SUM(amount_inr) AS total_amount_inr
FROM fact_transactions
GROUP BY kyc_status
ORDER BY total_transactions DESC;