# Loan Default Risk Analysis Dashboard

An end-to-end, beginner-friendly credit-risk analytics project using Python, SQL and Streamlit. It explores borrower and loan characteristics, measures default patterns, and provides an interactive dashboard.

## Dataset

- **Source:** Kaggle — [Loan Default Dataset by yasserh](https://www.kaggle.com/datasets/yasserh/loan-default-dataset)
- Download `Loan_Default.csv` from Kaggle and place it at `data/Loan_Default.csv`.
- The dataset is third-party data. Check the Kaggle page for its current licence and terms before redistribution. The raw CSV is intentionally not committed here.

## Run locally

1. Install Python 3.10 or later.
2. Clone this repository:
   ```bash
   git clone https://github.com/teotiavedant2-afk/Loan-Default-Risk-Analyst.git
   cd Loan-Default-Risk-Analyst
   ```
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the dashboard:
   ```bash
   streamlit run app.py
   ```
6. Upload `Loan_Default.csv` in the sidebar, or place it in `data/` and select it when prompted.

## Dashboard sections

- Portfolio overview: loan count, default rate, total loan amount and average loan amount (where columns are available).
- Default patterns by loan purpose, grade, home ownership and employment type.
- Numeric risk-factor exploration, including income, credit score, loan amount and interest rate when present.
- Filters for available categorical fields and a downloadable filtered CSV.

The app detects common column-name variants. If your Kaggle file uses different names, use the sidebar's target-column selector.

## SQL

`sql/analysis.sql` contains starter queries for portfolio KPIs, default rate by segment, and risk-factor summaries. Update table/column names to match your imported dataset.

## Important analytical note

This is an educational analysis, not a credit decision system. Historical associations do not prove causation. Do not use protected or sensitive attributes to make lending decisions. Validate data quality, class balance, fairness and model performance before any real-world use.

## Repository structure

```
.
├── app.py
├── sql/
│   └── analysis.sql
├── data/
│   └── README.md
├── requirements.txt
├── .gitignore
└── README.md
```
