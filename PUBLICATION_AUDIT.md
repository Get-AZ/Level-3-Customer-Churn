# Publication Readiness Audit

## Determination

This repository package is authorized for a local Git commit as a public portfolio and reproducibility reference. Authorization does not extend to pushing, releasing, deploying, serving predictions, or claiming production readiness.

## Passed Controls

- Repository references reconcile to existing files and directories.
- The source contract explicitly excludes `CustomerID` from model inputs.
- Three contract tests pass using the standard-library test runner.
- Python source compiles successfully.
- Reports contain aggregate results only and match the certified evidence supplied for Parts 17 and 18.
- No raw dataset, row-level customer data, serialized model, notebook cache, database, or runtime artifact is included.
- No credential, private key, token pattern, personal storage path, or local workspace path was detected.
- Public claims retain the required leakage, generalization, fairness, deployment, and production-readiness limitations.
- Included DOCX and PDF career artifacts are readable and render without detected clipping or structural failure.

## Residual Boundaries

- Dataset and model binaries are intentionally excluded, so published hashes cannot be independently reproduced from this repository alone.
- No full model retraining was executed during this publication audit because the certified dataset is intentionally absent.
- Package publication does not accept or close any Part 17 or Part 18 governance risk.
- A repository push requires a separate authorization after the target remote, branch, account, and clean working tree are verified.

## Commit Authorization

Status: AUTHORIZED FOR LOCAL COMMIT ONLY

Suggested commit subject: `Publish governed Level 3 customer churn portfolio package`

GitHub push: NOT AUTHORIZED BY THIS AUDIT

Deployment: PROHIBITED

