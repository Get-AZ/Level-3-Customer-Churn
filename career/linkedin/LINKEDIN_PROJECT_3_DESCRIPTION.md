# LinkedIn Project 3 Description

**Customer Churn Classification, Leakage Review, and Responsible-AI Governance**

Reconstructed and certified a historical customer-churn Random Forest pipeline using 64,374 records. After identifying `CustomerID` as an identifier-related generalization risk, I created a separate 10-feature experiment that excluded it while preserving the historical model.

Random Forest achieved the highest five-fold training-only CV F1 at 0.998831. The selected experimental model achieved held-out accuracy of 0.999223, recall of 0.999672, F1 of 0.999181, and ROC-AUC of 0.999997.

I also completed subgroup, feature-importance, model-selection, deployment-claim, and human-oversight reviews. CustomerID exclusion is certified, while full leakage freedom, external generalization, fairness certification, and production readiness remain unestablished.
