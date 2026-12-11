from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Loan Default Risk Dashboard", page_icon="📊", layout="wide")

DATA_PATH = Path("data/Loan_Default.csv")

st.title("Loan Default Risk Analysis")
st.caption("Explore loan portfolio performance and borrower-level default patterns.")

DEFAULT_CANDIDATES = ["Default", "default", "loan_status", "Status", "bad_loan"]
AMOUNT_CANDIDATES = ["LoanAmount", "loan_amnt", "loan_amount", "disbursed_amount"]
PURPOSE_CANDIDATES = ["LoanPurpose", "loan_intent", "purpose"]
GRADE_CANDIDATES = ["loan_grade", "grade", "Grade"]
INCOME_CANDIDATES = ["Income", "person_income", "annual_inc", "income"]
SCORE_CANDIDATES = ["CreditScore", "credit_score", "PERFORM_CNS.SCORE"]
RATE_CANDIDATES = ["InterestRate", "loan_int_rate", "int_rate"]


def find_column(columns, candidates):
    lookup = {str(c).strip().lower(): c for c in columns}
    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]
    return None


def to_default_flag(series):
    """Normalize common binary and text outcomes to 1=default, 0=non-default."""
    if pd.api.types.is_numeric_dtype(series):
        values = pd.to_numeric(series, errors="coerce")
        unique = set(values.dropna().unique())
        if unique.issubset({0, 1}):
            return values
        if unique.issubset({1, 2}):
            return values.map({1: 1, 2: 0})
    text = series.astype(str).str.strip().str.lower()
    mapping = {
        "1": 1, "yes": 1, "true": 1, "default": 1, "charged off": 1,
        "fully paid": 0, "no": 0, "false": 0, "0": 0, "non-default": 0,
        "non default": 0, "paid": 0,
    }
    return text.map(mapping)


st.sidebar.header("Data")
uploaded = st.sidebar.file_uploader("Upload your Kaggle CSV", type=["csv"])
if uploaded is not None:
    df = pd.read_csv(uploaded)
elif DATA_PATH.exists():
    df = pd.read_csv(DATA_PATH)
else:
    st.info(
        "To begin, download **Loan_Default.csv** from the Kaggle dataset linked in the README, "
        "then upload it here or save it inside the data/ folder."
    )
    st.stop()

if df.empty:
    st.error("The uploaded CSV has no rows.")
    st.stop()

df.columns = [str(c).strip() for c in df.columns]
st.sidebar.write(f"Rows: **{len(df):,}** | Columns: **{len(df.columns)}**")

detected_target = find_column(df.columns, DEFAULT_CANDIDATES)
target = st.sidebar.selectbox(
    "Default outcome column",
    options=list(df.columns),
    index=list(df.columns).index(detected_target) if detected_target else 0,
)
flag = to_default_flag(df[target])
valid = flag.notna()
analysis = df.loc[valid].copy()
analysis["default_flag"] = flag.loc[valid].astype(int)

if analysis.empty or analysis["default_flag"].nunique() < 2:
    st.warning(
        "Could not identify both default and non-default outcomes. Check the selected target column "
        "and its values. Expected examples: 0/1, Yes/No, Default/Fully Paid."
    )
    st.write("Values found:", df[target].value_counts(dropna=False).head(20))
    st.stop()

amount_col = find_column(analysis.columns, AMOUNT_CANDIDATES)
purpose_col = find_column(analysis.columns, PURPOSE_CANDIDATES)
grade_col = find_column(analysis.columns, GRADE_CANDIDATES)
income_col = find_column(analysis.columns, INCOME_CANDIDATES)
score_col = find_column(analysis.columns, SCORE_CANDIDATES)
rate_col = find_column(analysis.columns, RATE_CANDIDATES)

st.sidebar.subheader("Filters")
categorical = [c for c in analysis.select_dtypes(include=["object", "category"]).columns if c != target]
filtered = analysis.copy()
for col in categorical[:4]:
    values = sorted(filtered[col].dropna().astype(str).unique().tolist())
    if 1 < len(values) <= 60:
        selected = st.sidebar.multiselect(f"Filter {col}", values, default=values)
        filtered = filtered[filtered[col].astype(str).isin(selected)]

if filtered.empty:
    st.warning("No rows match the selected filters.")
    st.stop()

total = len(filtered)
defaults = int(filtered["default_flag"].sum())
default_rate = defaults / total * 100
c1, c2, c3, c4 = st.columns(4)
c1.metric("Loans analysed", f"{total:,}")
c2.metric("Defaults", f"{defaults:,}")
c3.metric("Default rate", f"{default_rate:.2f}%")
if amount_col:
    amount = pd.to_numeric(filtered[amount_col], errors="coerce")
    c4.metric("Average loan amount", f"{amount.mean():,.0f}" if amount.notna().any() else "N/A")
else:
    c4.metric("Non-default loans", f"{total - defaults:,}")

st.divider()
left, right = st.columns(2)
with left:
    st.subheader("Portfolio outcome")
    st.bar_chart(filtered["default_flag"].value_counts().rename(index={0: "Non-default", 1: "Default"}))
with right:
    st.subheader("Default rate by segment")
    segment = purpose_col or grade_col
    if segment:
        summary = filtered.groupby(segment, dropna=False)["default_flag"].mean().mul(100).sort_values(ascending=False)
        st.bar_chart(summary.rename("Default rate (%)"))
    else:
        st.write("No recognised purpose or grade column found. Use the data explorer below.")

st.subheader("Risk-factor overview")
risk_cols = [c for c in [income_col, score_col, rate_col, amount_col] if c]
if risk_cols:
    chosen = st.selectbox("Choose a numeric field", risk_cols)
    numeric = pd.to_numeric(filtered[chosen], errors="coerce")
    chart_data = pd.DataFrame({"Value": numeric, "Default": filtered["default_flag"]}).dropna()
    if not chart_data.empty:
        chart_data["Outcome"] = chart_data["Default"].map({0: "Non-default", 1: "Default"})
        st.line_chart(chart_data.groupby("Outcome")["Value"].median())
else:
    st.write("No common numeric risk columns were detected in this dataset.")

with st.expander("Data quality and preview"):
    st.write("Missing values by column")
    missing = filtered.isna().sum().sort_values(ascending=False)
    st.dataframe(missing[missing > 0].rename("Missing values").to_frame(), use_container_width=True)
    st.write("Filtered data preview")
    st.dataframe(filtered.head(100), use_container_width=True)

st.download_button(
    "Download filtered data as CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="loan_default_filtered.csv",
    mime="text/csv",
)

st.caption("Educational analysis only. Confirm target coding and dataset documentation before interpreting results.")
