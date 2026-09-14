# Reproducibility Evidence

## Dataset and Split

- Rows: 64,374
- Columns: 12
- Historical predictors: 11
- Experimental predictors: 10
- Excluded feature: CustomerID
- Training rows: 51,499
- Test rows: 12,875
- Stratified test size: 20%
- Random state: 42

## Historical Model

- Model: tuned Random Forest
- F1: 0.997949
- ROC-AUC: 0.999988
- Model SHA256: 1ee057088d4065543de44d148095a58abc835592b9673a03692fe8af7a9857e9
- Prediction SHA256: d3e9449f8e5d1c7607bc1291f7b58bdec0e118d5ffe864d0992f35cb9d154a3c
- Probability SHA256: a925ef8551a2dc0b21de42512bb48ee0310156c1a242fff4d305b1fb36857952

## CustomerID-Excluded Experiment

- Selected model: Random Forest
- Mean CV F1: 0.998831
- Held-out F1: 0.999181
- Held-out ROC-AUC: 0.999997
- Model SHA256: 85b2d31a8857f9a6d15f94052d883d7376c38fda10023c91dd33168d8a4c8d8a
- Prediction SHA256: 2357202169a4f5e285fae2b1c630a2fc81280b128170f4cecde8d2e04d41ba83
- Probability SHA256: 117806aa90f5522a57e132b5c450ac4896cd2731c5e91c5b8bd911dd062943c8

## Boundary

The evidence establishes reproducibility within the certified dataset, split, runtime, and artifact boundary. It does not establish full leakage freedom, external generalization, fairness certification, deployment, or production readiness.
