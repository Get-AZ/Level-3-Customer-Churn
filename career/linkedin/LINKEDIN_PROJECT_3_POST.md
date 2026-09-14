# LinkedIn Project 3 Post

I completed a new stage of my Level 3 Customer Churn project: moving beyond model accuracy into reproducibility and model governance.

The historical tuned Random Forest was reconstructed and verified through dataset, model, prediction, and probability fingerprints. During the governance review, I identified `CustomerID` as an identifier-related generalization risk.

Instead of changing the historical model, I created an isolated experiment that excluded `CustomerID`. I compared Logistic Regression, Decision Tree, and Random Forest using five-fold cross-validation on the training partition. Random Forest achieved the strongest mean CV F1 at 0.998831.

On the held-out test set, the CustomerID-excluded model achieved:

- Accuracy: 0.999223
- Precision: 0.998690
- Recall: 0.999672
- F1: 0.999181
- ROC-AUC: 0.999997

Payment Delay was the leading impurity-based feature importance at 0.427979. I also reviewed performance across gender, age, subscription, contract, tenure, and intersectional groups.

The most important lesson was governance discipline. Removing one identifier does not prove that every leakage concern is resolved. Near-perfect performance persisted, and external validation is still required. Therefore, I do not describe the model as fully leakage-free, fair, deployed, or production-ready.

#MachineLearning #DataScience #RandomForest #ModelGovernance #ResponsibleAI #CustomerChurn #Python #ScikitLearn
