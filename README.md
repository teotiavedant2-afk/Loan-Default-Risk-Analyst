# Loan Default Risk Analysis Dashboard

**An end-to-end data analytics portfolio project using Python, SQL, Pandas, Plotly and Streamlit.**

The project explores loan repayment outcomes and helps an analyst investigate how observed default rates vary across borrower and loan segments. It includes an interactive dashboard, reusable SQL analysis, a sample CSV, and documentation.

> **Data transparency:** the small CSV bundled in this repository is synthetic demonstration data. It is included so the dashboard can be opened immediately. It is not a real Kaggle extract and must not be presented as real-world evidence. The dashboard also supports uploading the public Kaggle dataset linked below.

## Dashboard preview

Run the app locally to view the interactive dashboard. It includes:
- Portfolio KPIs: loans analysed, defaults, observed default rate and average loan amount.
- Portfolio outcome split.
- Default-rate comparisons by loan purpose, grade or other available segment.
- Numeric factor distribution comparisons (e.g. credit score, income, interest rate and loan amount).
- Segment summary tables and credit-score bands when matching columns exist.
- Missing-value and duplicate-row checks.
- CSV export of filtered records and a loan-amount summary.

## Run locally

Requires Python 3.9 or newer.

```bash
git clone https://github.com/teotiavedant2-afk/Loan-Default-Risk-Analyst.git
cd Loan-Default-Risk-Analyst
python -m venv .venv
```

Activate the environment:

**Windows**
```powershell
.venv\Scripts\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and start the dashboard:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The browser should open the local Streamlit dashboard. The bundled synthetic dataset loads automatically. To analyse another dataset, upload its CSV from the dashboard sidebar.

## Use the public Kaggle dataset

1. Download the CSV from [Loan Default Dataset — Kaggle (yasserh)](https://www.kaggle.com/datasets/yasserh/loan-default-dataset).
2. Check the dataset's current licence and terms.
3. Upload the CSV in the dashboard sidebar.
4. Select the correct outcome column if it is not detected automatically.
5. Confirm the target coding before interpreting results: this dashboard expects **1 = default** and **0 = non-default** (or supported equivalent text labels).

The original third-party dataset is not redistributed in this repository. See [data/README.md](data/README.md).

## Repository structure

```text
Loan-Default-Risk-Analyst/
├── app.py
├── data/
│   ├── Loan_Default.csv
│   └── README.md
├── docs/
│   └── analysis_methodology.md
├── sql/
│   └── analysis.sql
├── .gitignore
├── requirements.txt
└── README.md
```

## Analytical workflow

1. **Load:** read the bundled CSV or upload a public loan dataset.
2. **Validate:** inspect the target column, missing values, duplicate rows and available fields.
3. **Prepare:** standardise the outcome to a binary default flag and convert numeric fields for analysis.
4. **Analyse:** calculate portfolio KPIs and compare default rates across available segments.
5. **Communicate:** use charts and summary tables to explain patterns, then export filtered records for further review.

SQL examples are in [sql/analysis.sql](sql/analysis.sql). The assumptions and interpretation guide are in [docs/analysis_methodology.md](docs/analysis_methodology.md).

## Business questions

- What share of analysed loans are marked as defaults?
- How does the observed default rate vary by loan purpose or employment segment?
- Do credit-score bands show different observed default rates?
- How do income, interest-rate and loan-amount distributions compare between outcomes?
- Are there missing values or duplicate records that should be investigated before drawing conclusions?

## Tools and skills demonstrated

| Tool | Use in this project |
|---|---|
| Python | Data loading, cleaning and analysis |
| Pandas | Filtering, grouping, aggregation and data-quality checks |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard and CSV upload/export |
| SQL | Portfolio KPIs and segment-level analysis |

## Limitations and responsible use

- The bundled CSV is synthetic and small; its patterns are for software demonstration only.
- No empirical business findings are claimed in this README. Run the analysis on the chosen source dataset before writing dataset-specific conclusions.
- Observed associations do not prove causation.
- This is an educational portfolio analytics project, not a production credit-risk model, automated underwriting system or lending recommendation.
- Lending analysis can involve sensitive and protected characteristics. Do not use protected attributes to make or justify discriminatory lending decisions. Assess data quality, fairness, privacy, legal requirements and model governance before any real-world use.

## Author

**Vedant Teotia**  
B.Tech, Environmental Engineering — Delhi Technological University  
Portfolio focus: Data Analytics | Python | SQL | Dashboarding

---

If you find an issue or have a suggestion, feel free to open a GitHub issue.


## Additional portfolio project

### Uber Trip Data Analysis
Interactive ride-demand and fare analysis dashboard built with Python, Pandas, Plotly, Streamlit and SQL.

- [Open Uber Trip Data Analysis project](Uber-Trip-Data-Analysis/README.md)
- [Dashboard source](Uber-Trip-Data-Analysis/app.py)
- [SQL analysis](Uber-Trip-Data-Analysis/sql/analysis.sql)

The Uber project includes a synthetic demonstration CSV. Upload the linked Kaggle source dataset before reporting real-world findings.
