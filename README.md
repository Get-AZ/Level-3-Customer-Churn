![Level 3 Customer Churn](./Level%203.png?raw=true)

# Level 3 Customer Churn Classification

This repository presents a reproducible reference implementation and governed evidence package for a historical customer-churn classification project. It separates the preserved historical reconstruction from a later experimental model trained without `CustomerID`.

## System Architecture

```mermaid
flowchart TD
  N1["`**Start with authorized churn data**
The project uses an authorized dataset for two documented experiments.`"]
  N2["`**Reconstruct the historical model**
The historical Random Forest run preserves its own reproduction metrics.`"]
  N3["`**Prepare the CustomerID exclusion experiment**
The project removes CustomerID and reserves a separate holdout.`"]
  N4["`**Select a model on training data**
Five-fold stratified cross-validation compares three classifiers, and Random Forest has the highest mean F1.`"]
  N5["`**Evaluate the selected Random Forest**
The reserved holdout supplies final metrics for the remediation report.`"]
  N1 --> N2
  N1 --> N3
  N3 --> N4
  N4 --> N5
```

The historical reconstruction and the CustomerID exclusion experiment produce separate evidence. In the remediation branch, Logistic Regression, Decision Tree, and Random Forest compete on the training partition. The selected model is evaluated on the holdout after selection. Excluding CustomerID addresses that feature specifically. The remaining risk of leakage still requires independent validation.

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
