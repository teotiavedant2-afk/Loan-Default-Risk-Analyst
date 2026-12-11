-- Loan Default Risk Analysis
-- Dialect: broadly ANSI-style SQL. Adjust table/column names to your database.
-- Assumption: Default = 1 means default; Default = 0 means non-default.
-- Always validate target coding and data types before running these queries.

-- 1. Portfolio-level KPIs
SELECT
    COUNT(*) AS total_loans,
    SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) AS defaulted_loans,
    SUM(CASE WHEN Default = 0 THEN 1 ELSE 0 END) AS non_defaulted_loans,
    ROUND(
        100.0 * SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS observed_default_rate_pct,
    ROUND(AVG(LoanAmount), 2) AS average_loan_amount
FROM loan_data
WHERE Default IN (0, 1);

-- 2. Default rate by loan purpose
SELECT
    LoanPurpose,
    COUNT(*) AS loan_count,
    SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) AS defaults,
    ROUND(
        100.0 * SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS observed_default_rate_pct
FROM loan_data
WHERE Default IN (0, 1)
GROUP BY LoanPurpose
ORDER BY observed_default_rate_pct DESC;

-- 3. Default rate by employment type
SELECT
    EmploymentType,
    COUNT(*) AS loan_count,
    SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) AS defaults,
    ROUND(
        100.0 * SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS observed_default_rate_pct
FROM loan_data
WHERE Default IN (0, 1)
GROUP BY EmploymentType
ORDER BY observed_default_rate_pct DESC;

-- 4. Credit-score bands
SELECT
    CASE
        WHEN CreditScore < 600 THEN 'Below 600'
        WHEN CreditScore < 680 THEN '600-679'
        WHEN CreditScore < 750 THEN '680-749'
        ELSE '750+'
    END AS credit_score_band,
    COUNT(*) AS loan_count,
    ROUND(
        100.0 * SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS observed_default_rate_pct
FROM loan_data
WHERE Default IN (0, 1)
  AND CreditScore IS NOT NULL
GROUP BY
    CASE
        WHEN CreditScore < 600 THEN 'Below 600'
        WHEN CreditScore < 680 THEN '600-679'
        WHEN CreditScore < 750 THEN '680-749'
        ELSE '750+'
    END
ORDER BY credit_score_band;

-- 5. Compare loan amount by outcome
SELECT
    Default,
    COUNT(*) AS loan_count,
    ROUND(AVG(LoanAmount), 2) AS average_loan_amount,
    ROUND(MIN(LoanAmount), 2) AS minimum_loan_amount,
    ROUND(MAX(LoanAmount), 2) AS maximum_loan_amount
FROM loan_data
WHERE Default IN (0, 1)
GROUP BY Default
ORDER BY Default;

-- 6. Basic data-quality checks
SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN Default IS NULL THEN 1 ELSE 0 END) AS missing_outcome_rows,
    SUM(CASE WHEN LoanAmount IS NULL THEN 1 ELSE 0 END) AS missing_loan_amount_rows,
    SUM(CASE WHEN CreditScore IS NULL THEN 1 ELSE 0 END) AS missing_credit_score_rows
FROM loan_data;

-- Note: SQL NULLIF support is common but may need small syntax changes by database.
