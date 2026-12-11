-- Loan Default Risk Analysis: starter SQL
-- Adjust table and column names to match the Kaggle CSV you import.
-- Example table name: loan_data

-- 1. Portfolio overview
SELECT
    COUNT(*) AS total_loans,
    SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) AS defaulted_loans,
    ROUND(100.0 * SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS default_rate_pct,
    ROUND(AVG(LoanAmount), 2) AS average_loan_amount
FROM loan_data;

-- 2. Default rate by loan purpose
SELECT
    LoanPurpose,
    COUNT(*) AS loan_count,
    SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) AS defaults,
    ROUND(100.0 * AVG(CAST(Default AS DECIMAL(10,4))), 2) AS default_rate_pct
FROM loan_data
GROUP BY LoanPurpose
ORDER BY default_rate_pct DESC;

-- 3. Default rate by credit grade
SELECT
    loan_grade,
    COUNT(*) AS loan_count,
    ROUND(100.0 * AVG(CAST(loan_status AS DECIMAL(10,4))), 2) AS default_rate_pct
FROM loan_data
GROUP BY loan_grade
ORDER BY loan_grade;

-- 4. Income bands (illustrative; confirm units and column names)
SELECT
    CASE
        WHEN Income < 30000 THEN 'Below 30k'
        WHEN Income < 60000 THEN '30k-60k'
        WHEN Income < 100000 THEN '60k-100k'
        ELSE '100k+'
    END AS income_band,
    COUNT(*) AS loan_count,
    ROUND(100.0 * AVG(CAST(Default AS DECIMAL(10,4))), 2) AS default_rate_pct
FROM loan_data
GROUP BY
    CASE
        WHEN Income < 30000 THEN 'Below 30k'
        WHEN Income < 60000 THEN '30k-60k'
        WHEN Income < 100000 THEN '60k-100k'
        ELSE '100k+'
    END
ORDER BY default_rate_pct DESC;
