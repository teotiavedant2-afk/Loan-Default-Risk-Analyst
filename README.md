# Loan Default Risk Analysis Dashboard

An end-to-end portfolio project for exploring loan portfolio risk with Python, SQL and an interactive Streamlit dashboard.

## Run immediately (sample data included)

```bash
pip install -r requirements.txt
streamlit run app.py
```

The repository includes `data/Loan_Default.csv`, a **synthetic sample dataset** created for demonstration so the dashboard runs immediately after cloning. It is not real borrower information and must not be described as real Kaggle observations.

## Use the Kaggle dataset

For analysis on real public benchmark data, download the dataset from [Kaggle — Loan Default Dataset by yasserh](https://www.kaggle.com/datasets/yasserh/loan-default-dataset) and upload its CSV through the dashboard sidebar. The app accepts an uploaded CSV and lets you select the target column. Review Kaggle's current licence and terms before redistributing the original file.

## What is included

- `app.py`: interactive dashboard with portfolio KPIs, default-rate segments, filters, missing-value review and CSV export.
- `data/Loan_Default.csv`: synthetic, reproducible sample data for an immediate demo.
- `sql/analysis.sql`: starter SQL queries for portfolio KPIs and default segmentation.
- `requirements.txt`: Python dependencies.

## Dashboard walkthrough

1. Start the app with Streamlit.
2. Review total loans, defaults, default rate and average loan amount.
3. Filter the portfolio by borrower/loan categories.
4. Compare default rates by loan purpose or grade when available.
5. Explore income, credit score, interest rate and loan amount.
6. Inspect missing values and export the filtered records.

## Suggested business questions

- Which loan purposes show higher observed default rates?
- How does default rate vary across credit-score ranges?
- Are high debt-to-income ratios associated with higher observed defaults?
- How do interest rates and loan sizes vary across outcomes?

## Important limitations

The bundled sample is synthetic and intentionally small. Its patterns are illustrative, not empirical findings. This is an educational analytics project, not a lending decision system. Correlation does not prove causation. Do not use protected or sensitive attributes to make lending decisions. Validate real data, class balance, fairness and model performance before any operational use.
