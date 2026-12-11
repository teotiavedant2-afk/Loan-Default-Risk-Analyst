# Analysis methodology

## Objective

Explore loan portfolio repayment outcomes and communicate how the **observed** default rate varies across available loan and borrower segments. This is descriptive analytics, not a predictive credit-scoring model.

## Workflow

1. Load the included demonstration CSV or upload a public CSV.
2. Identify the target/outcome column and validate its coding.
3. Standardise the outcome as `default_flag` (1 = default, 0 = non-default).
4. Filter the portfolio using available categorical fields.
5. Calculate portfolio counts, default counts, observed default rate and average loan amount.
6. Group records by available segments and compare default rates.
7. Compare numeric distributions across default and non-default outcomes.
8. Review missing values and duplicate rows; export filtered data for additional analysis.

## Core metric

```text
Observed default rate (%) =
(Number of loans labelled default / Number of loans with a valid outcome) * 100
```

The denominator is the filtered set of records with a recognised outcome. Always report the population and filters used alongside the rate.

## Questions to investigate on a real dataset

- Which loan purposes have the highest observed default rate?
- How does the rate vary across credit-score bands?
- Do income, interest-rate or loan-amount distributions differ between outcomes?
- Which fields have missing values or duplicate records?

Do not write conclusions until the real source dataset has been loaded and the results have been checked. Small segments can produce unstable rates; show the number of loans alongside percentages.

## Interpretation and limitations

- A difference between groups is an association, not proof of causation.
- The synthetic sample in this repository exists only to demonstrate the app.
- The dashboard does not estimate probability of default, train a machine-learning model, or recommend approving/rejecting applicants.
- Real lending analysis requires documented definitions, representative data, validation, privacy safeguards, fairness testing, governance and legal review.
