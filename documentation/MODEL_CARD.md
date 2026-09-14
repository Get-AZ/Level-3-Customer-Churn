# Model Card

## Model Details

- Task: binary customer-churn classification
- Experimental model: Random Forest classifier in a preprocessing pipeline
- Selection rule: highest mean five-fold training-partition cross-validation F1
- Input features: 10
- Explicitly excluded feature: `CustomerID`
- Status: certified experimental artifact, not production

## Intended Use

This package supports reproducibility study, portfolio review, and governance education. No operational intervention, eligibility decision, pricing action, adverse action, or fully automated customer decision is authorized.

## Evaluation

The experimental model achieved mean CV F1 of 0.998831 with standard deviation 0.000335. On the held-out split it achieved accuracy 0.999223, precision 0.998690, recall 0.999672, F1 0.999181, and ROC-AUC 0.999997, with TN 6,768, FP 8, FN 2, and TP 6,097.

## Limitations

- Removing `CustomerID` does not establish that all leakage is absent.
- The target-generation logic and remaining feature provenance require independent validation.
- No external, temporal, or production population was evaluated.
- Gender and age subgroup results were diagnostic only; no approved fairness policy or legal conclusion exists.
- Feature importance is impurity-based, model-specific, and non-causal.
- No deployment, monitoring, human oversight, appeal, or recourse process was verified.

