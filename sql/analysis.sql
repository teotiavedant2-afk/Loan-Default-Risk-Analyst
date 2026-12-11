-- Loan Default Risk Analysis
-- Table: loan_data. Adjust names to match your imported CSV.

-- 1. Portfolio KPIs
SELECT COUNT(*) AS total_loans,
       SUM(CASE WHEN Default = 1 THEN 1 ELSE 0 END) AS defaulted_loans,
       ROUND(100.0 * AVG(CAST(Default AS DECIMAL(10,4))), 2) AS default_rate_pct,
       ROUND(AVG(LoanAmount), 2) AS avg_loan_amount
FROM loan_data;

-- 2. Default rate by loan purpose
SELECT LoanPurpose, COUNT(*) AS loan_count,
       SUM(Default) AS defaults,
       ROUND(100.0 * AVG(CAST(Default AS DECIMAL(10,4))), 2) AS default_rate_pct
FROM loan_data
GROUP BY LoanPurpose
ORDER BY default_rate_pct DESC;

-- 3. Default rate by employment type
SELECT EmploymentType, COUNT(*) AS loan_count,
       ROUND(100.0 * AVG(CAST(Default AS DECIMAL(10,4))), 2) AS default_rate_pct
FROM loan_data
GROUP BY EmploymentType
ORDER BY default_rate_pct DESC;

-- 4. Credit score bands
SELECT CASE WHEN CreditScore < 600 THEN 'Below 600'
            WHEN CreditScore < 680 THEN '600-679'
            WHEN CreditScore < 750 THEN '680-749'
            ELSE '750+' END AS score_band,
       COUNT(*) AS loan_count,
       ROUND(100.0 * AVG(CAST(Default AS DECIMAL(10,4))), 2) AS default_rate_pct
FROM loan_data
GROUP BY CASE WHEN CreditScore < 600 THEN 'Below 600'
              WHEN CreditScore < 680 THEN '600-679'
              WHEN CreditScore < 750 THEN '680-749'
              ELSE '750+' END
ORDER BY score_band;
