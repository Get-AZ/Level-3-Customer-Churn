![Level 3 Customer Churn](./Level%203.png?raw=true)

# Level 3 Customer Churn Classification

This repository presents a reproducible reference implementation and governed evidence package for a historical customer-churn classification project. It separates the preserved historical reconstruction from a later experimental model trained without `CustomerID`.

## System Architecture

```mermaid
flowchart TD
  N1["Authorized churn data"]
  N2["Historical reconstruction"]
  N3["Reproduction evidence"]
  N4["Exclude CustomerID"]
  N5["Training partition"]
  N6["Stratified cross-validation"]
  N7["Selected Random Forest"]
  N8["Held-out partition"]
  N9["Final evaluation"]
  N10["Aggregate reports"]
  N1 --> N2
  N2 --> N3
  N1 --> N4
  N4 --> N5
  N5 --> N6
  N6 --> N7
  N4 --> N8
  N8 --> N9
  N7 --> N9
  N9 --> N10
```

The historical reconstruction and isolated exclusion experiment retain distinct evidence. The holdout is used after candidate selection.

## Certified Results

The historical tuned Random Forest reproduced held-out F1 of 0.997949 and ROC-AUC of 0.999988. Its original final-selection rationale was not documented.

In the isolated remediation experiment, Logistic Regression, Decision Tree, and Random Forest were compared using five-fold stratified cross-validation on the training partition. Random Forest achieved the highest mean CV F1 at 0.998831. After selection, its one-time held-out results were:

| Metric | Result |
|---|---:|
| Accuracy | 0.999223 |
| Precision | 0.998690 |
| Recall | 0.999672 |
| F1 | 0.999181 |
| ROC-AUC | 0.999997 |

Payment Delay was the leading Random Forest impurity-based feature importance at 0.427979. This importance describes fitted-model behavior and is not a causal estimate.

## Governance Boundary

`CustomerID` exclusion was verified, but full leakage freedom was not established. Near-perfect performance persisted and still requires independent provenance, temporal, or external validation. Subgroup measurements were diagnostic and do not certify fairness. No live deployment, production monitoring, human-recourse workflow, or production readiness was established.

## Reproduce Locally

This public repository intentionally excludes the raw dataset and serialized models. With an authorized local copy matching the documented 12-column contract:

```bash
python -m venv .venv
python -m pip install -e .
python -m unittest discover -s tests -v
python -m level3_churn.train \
  --data /path/to/authorized/customer_churn.csv \
  --output-model local_artifacts/leakage_safe_model.joblib \
  --output-metrics local_artifacts/metrics.json
```

Do not commit `data/`, `models/`, or `local_artifacts/`. Training can be computationally expensive because five-fold validation includes a 500-tree Random Forest.

## Repository Map

- `src/level3_churn/`: validation, preprocessing, selection, evaluation, and subgroup utilities
- `tests/`: exclusion and preprocessing contract tests
- `reports/`: certified aggregate result tables; no row-level customer data
- `documentation/`: model card and governance limitations
- `career/`: governed public-facing project materials
- `reproducibility/`: hashes and evidence boundary

## Use Status

Educational and portfolio reference only. The experimental artifact is not certified as fully leakage-free, externally generalizable, fair, deployed, or production-ready. See `LICENSE` before reuse.
