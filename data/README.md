# Dataset and data provenance

## Bundled demonstration file

`Loan_Default.csv` is a **synthetic demonstration dataset** created to make the dashboard runnable immediately. It is not real borrower data, not a Kaggle download, and not suitable for drawing business or lending conclusions.

## Optional public dataset

For a real portfolio analysis exercise, download the CSV from:

[Loan Default Dataset — Kaggle (yasserh)](https://www.kaggle.com/datasets/yasserh/loan-default-dataset)

The original Kaggle file is not included here. Please review the current dataset licence and terms before using or redistributing it.

## Loading another dataset

- Start the Streamlit app and upload the CSV using the sidebar.
- Select the correct default outcome field.
- The dashboard expects binary coding of **1 = default** and **0 = non-default**, or common text labels such as `Default` / `Fully Paid`.
- Check column definitions and target coding from the dataset source before interpreting the results.
- The app recognises common column names for loan amount, purpose, income, credit score, interest rate and debt-to-income ratio. Other columns remain available in the data preview.
