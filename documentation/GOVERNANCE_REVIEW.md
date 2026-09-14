# Governance Review

## Completed Controls

- Historical dataset, model, prediction, and probability continuity was certified.
- `CustomerID` was identified as an identifier-related generalization risk.
- A separate experiment excluded `CustomerID` without replacing the historical artifact.
- Candidate selection used training-only cross-validation F1.
- Held-out evaluation occurred after candidate selection.
- Gender, age, operational, and intersectional subgroup diagnostics were completed.
- Deployment and public-use claims were separated from local inference capability.

## Open Risks

1. Full leakage freedom remains unestablished.
2. External and temporal generalization remain unestablished.
3. Demographic provenance and an approved fairness policy are unavailable.
4. Intended use, prohibited uses, stakeholder harms, and decision consequences are not approved.
5. Human review, override, appeal, notice, and recourse controls are not established.
6. Monitoring, alerting, incident response, and rollback are not established.
7. No accountable risk owner or signed risk acceptance exists.

## Claim Policy

Permitted claims are limited to historical reconstruction, verified `CustomerID` exclusion, training-only cross-validated selection, certified aggregate held-out metrics, subgroup diagnostics, and artifact integrity. Claims of leakage freedom, external generalization, fairness, production readiness, deployment, monitoring, real-user impact, or risk acceptance are prohibited.

