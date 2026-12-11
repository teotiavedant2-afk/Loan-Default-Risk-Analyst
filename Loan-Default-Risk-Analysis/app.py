from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Loan Default Risk | Portfolio Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_PATH = Path("data/Loan_Default.csv")
DEFAULT_CANDIDATES = ["Default", "default", "loan_status", "Status", "bad_loan"]
AMOUNT_CANDIDATES = ["LoanAmount", "loan_amnt", "loan_amount", "disbursed_amount"]
PURPOSE_CANDIDATES = ["LoanPurpose", "loan_intent", "purpose"]
GRADE_CANDIDATES = ["loan_grade", "grade", "Grade"]
INCOME_CANDIDATES = ["Income", "person_income", "annual_inc", "income"]
SCORE_CANDIDATES = ["CreditScore", "credit_score", "PERFORM_CNS.SCORE"]
RATE_CANDIDATES = ["InterestRate", "loan_int_rate", "int_rate"]
DTI_CANDIDATES = ["DTIRatio", "dti", "debt_to_income"]


def find_column(columns, candidates):
    lookup = {str(col).strip().lower(): col for col in columns}
    return next((lookup[name.lower()] for name in candidates if name.lower() in lookup), None)


def normalise_default(series):
    """Return 1=default and 0=non-default for common, unambiguous encodings."""
    if pd.api.types.is_numeric_dtype(series):
        numeric = pd.to_numeric(series, errors="coerce")
        if set(numeric.dropna().unique()).issubset({0, 1}):
            return numeric
        return pd.Series(float("nan"), index=series.index)

    values = series.astype(str).str.strip().str.lower()
    mapping = {
        "1": 1, "yes": 1, "true": 1, "default": 1, "charged off": 1,
        "0": 0, "no": 0, "false": 0, "non-default": 0,
        "non default": 0, "fully paid": 0, "paid": 0,
    }
    return values.map(mapping)


def numeric_column(frame, column):
    return pd.to_numeric(frame[column], errors="coerce") if column else None


@st.cache_data(show_spinner=False)
def read_csv_file(file_bytes):
    from io import BytesIO
    return pd.read_csv(BytesIO(file_bytes))


st.title("Loan Default Risk Analysis")
st.markdown(
    "A portfolio analytics dashboard to explore repayment outcomes, compare borrower "
    "segments, and identify patterns that deserve further investigation."
)

with st.sidebar:
    st.header("Data source")
    uploaded = st.file_uploader("Upload a loan portfolio CSV", type=["csv"])
    if uploaded is not None:
        try:
            raw = read_csv_file(uploaded.getvalue())
            source_label = "Uploaded CSV"
        except Exception as exc:
            st.error(f"Could not read this CSV: {exc}")
            st.stop()
    elif DATA_PATH.exists():
        raw = pd.read_csv(DATA_PATH)
        source_label = "Bundled demonstration data"
    else:
        st.info("Upload a CSV to begin. See data/README.md for the suggested Kaggle dataset.")
        st.stop()

    st.caption(f"Source: {source_label}")
    st.caption(f"{len(raw):,} rows · {len(raw.columns):,} columns")

if raw.empty:
    st.error("The selected file contains no records.")
    st.stop()

raw.columns = [str(col).strip() for col in raw.columns]
target_guess = find_column(raw.columns, DEFAULT_CANDIDATES)
if target_guess is None:
    st.warning("Could not automatically detect the default outcome column.")
    target_guess = raw.columns[-1]

with st.sidebar:
    target = st.selectbox(
        "Default outcome column",
        options=list(raw.columns),
        index=list(raw.columns).index(target_guess),
        help="Choose the column that identifies whether a loan defaulted.",
    )

default_flag = normalise_default(raw[target])
valid = default_flag.notna()
df = raw.loc[valid].copy()
df["default_flag"] = default_flag.loc[valid].astype(int)

if df.empty or df["default_flag"].nunique() < 2:
    st.error(
        "The selected target could not be mapped to both outcomes. "
        "Use a column coded 0 = non-default and 1 = default, or text such as "
        "'Fully Paid' and 'Default'."
    )
    st.write("Values in the selected column:", raw[target].value_counts(dropna=False).head(20))
    st.stop()

amount_col = find_column(df.columns, AMOUNT_CANDIDATES)
purpose_col = find_column(df.columns, PURPOSE_CANDIDATES)
grade_col = find_column(df.columns, GRADE_CANDIDATES)
income_col = find_column(df.columns, INCOME_CANDIDATES)
score_col = find_column(df.columns, SCORE_CANDIDATES)
rate_col = find_column(df.columns, RATE_CANDIDATES)
dti_col = find_column(df.columns, DTI_CANDIDATES)

with st.sidebar:
    st.header("Portfolio filters")
    filtered = df.copy()
    categorical_cols = [
        col for col in filtered.select_dtypes(include=["object", "category"]).columns
        if col != target and filtered[col].nunique(dropna=True) <= 40
    ]
    for col in categorical_cols[:5]:
        options = sorted(filtered[col].dropna().astype(str).unique().tolist())
        chosen = st.multiselect(col, options, default=options)
        filtered = filtered[filtered[col].astype(str).isin(chosen)]

if filtered.empty:
    st.warning("No records match the selected filters. Change or clear a filter.")
    st.stop()

total = len(filtered)
defaults = int(filtered["default_flag"].sum())
non_defaults = total - defaults
default_rate = defaults / total * 100
avg_amount = numeric_column(filtered, amount_col) if amount_col else None

st.caption("All rates below use the filtered records with a recognised default outcome.")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Loans analysed", f"{total:,}")
k2.metric("Defaulted loans", f"{defaults:,}")
k3.metric("Observed default rate", f"{default_rate:.2f}%")
if avg_amount is not None and avg_amount.notna().any():
    k4.metric("Average loan amount", f"{avg_amount.mean():,.0f}")
else:
    k4.metric("Non-default loans", f"{non_defaults:,}")

st.divider()
overview, segments, data_quality = st.tabs(
    ["Portfolio overview", "Segment analysis", "Data quality & export"]
)

with overview:
    left, right = st.columns(2)
    with left:
        st.subheader("Loan outcomes")
        outcome = pd.DataFrame({
            "Outcome": ["Non-default", "Default"],
            "Loans": [non_defaults, defaults],
        })
        fig = px.pie(outcome, names="Outcome", values="Loans", hole=0.58)
        fig.update_layout(margin=dict(t=15, b=10), legend_title_text="")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.subheader("Default rate by borrower / loan factor")
        segment = purpose_col or grade_col
        if segment:
            summary = (
                filtered.groupby(segment, dropna=False)["default_flag"]
                .agg(loan_count="count", default_rate="mean")
                .reset_index()
            )
            summary["default_rate"] *= 100
            summary = summary.sort_values("default_rate", ascending=False)
            fig = px.bar(
                summary, x=segment, y="default_rate", text_auto=".1f",
                hover_data=["loan_count"], labels={"default_rate": "Default rate (%)"},
            )
            fig.update_layout(margin=dict(t=15, b=10), xaxis_title="", yaxis_title="Default rate (%)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No recognised loan-purpose or grade column was found.")

    st.subheader("Numeric risk-factor comparison")
    available_numeric = [
        col for col in [income_col, score_col, rate_col, amount_col, dti_col]
        if col and pd.to_numeric(filtered[col], errors="coerce").notna().any()
    ]
    if available_numeric:
        chosen_factor = st.selectbox("Select a factor", available_numeric)
        chart_frame = filtered[[chosen_factor, "default_flag"]].copy()
        chart_frame[chosen_factor] = pd.to_numeric(chart_frame[chosen_factor], errors="coerce")
        chart_frame = chart_frame.dropna()
        chart_frame["Outcome"] = chart_frame["default_flag"].map({0: "Non-default", 1: "Default"})
        fig = px.box(
            chart_frame, x="Outcome", y=chosen_factor, color="Outcome",
            points="outliers", labels={chosen_factor: chosen_factor},
        )
        fig.update_layout(showlegend=False, margin=dict(t=15, b=10))
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Box plots compare distributions; they do not establish that a factor causes default.")
    else:
        st.info("No recognised numeric risk-factor columns were found.")

with segments:
    st.subheader("Default rate by segment")
    segment_options = [c for c in [purpose_col, grade_col, "EmploymentType", "Education"] if c and c in filtered.columns]
    segment_options = list(dict.fromkeys(segment_options))
    if segment_options:
        chosen_segment = st.selectbox("Choose a segment", segment_options)
        segment_table = (
            filtered.groupby(chosen_segment, dropna=False)["default_flag"]
            .agg(loan_count="count", defaults="sum", default_rate="mean")
            .reset_index()
        )
        segment_table["default_rate_pct"] = (segment_table["default_rate"] * 100).round(2)
        segment_table = segment_table.drop(columns="default_rate").sort_values(
            "default_rate_pct", ascending=False
        )
        st.dataframe(segment_table, use_container_width=True, hide_index=True)
        st.bar_chart(segment_table.set_index(chosen_segment)["default_rate_pct"])
    else:
        st.info("No standard segment columns were detected. Upload a dataset with fields such as LoanPurpose or EmploymentType.")

    if score_col:
        st.subheader("Credit-score bands")
        scores = pd.to_numeric(filtered[score_col], errors="coerce")
        score_frame = filtered.loc[scores.notna(), ["default_flag"]].copy()
        score_frame["score"] = scores.loc[scores.notna()]
        if not score_frame.empty:
            score_frame["score_band"] = pd.cut(
                score_frame["score"],
                bins=[-float("inf"), 600, 680, 750, float("inf")],
                labels=["Below 600", "600–679", "680–749", "750+"],
            )
            score_summary = (
                score_frame.groupby("score_band", observed=False)["default_flag"]
                .agg(loan_count="count", default_rate="mean").reset_index()
            )
            score_summary["default_rate_pct"] = (score_summary["default_rate"] * 100).round(2)
            st.dataframe(score_summary.drop(columns="default_rate"), use_container_width=True, hide_index=True)

with data_quality:
    st.subheader("Data quality checks")
    missing = filtered.isna().sum().rename("missing_values").to_frame()
    missing["missing_pct"] = (missing["missing_values"] / len(filtered) * 100).round(2)
    st.dataframe(missing.sort_values("missing_pct", ascending=False), use_container_width=True)
    duplicate_count = int(filtered.duplicated().sum())
    st.metric("Duplicate rows in filtered data", f"{duplicate_count:,}")
    st.subheader("Filtered data preview")
    st.dataframe(filtered.head(100), use_container_width=True, hide_index=True)
    st.download_button(
        "Download filtered records (CSV)",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="loan_default_filtered.csv",
        mime="text/csv",
    )
    if amount_col:
        st.download_button(
            "Download segment summary (CSV)",
            data=filtered.groupby("default_flag")[amount_col].agg(["count", "mean", "median"]).to_csv().encode("utf-8"),
            file_name="loan_amount_by_outcome.csv",
            mime="text/csv",
        )

st.divider()
st.caption(
    "Portfolio analytics demonstration only. Results depend on the selected dataset, target coding, "
    "data quality and filters. This dashboard is not a credit-scoring or lending decision tool."
)
