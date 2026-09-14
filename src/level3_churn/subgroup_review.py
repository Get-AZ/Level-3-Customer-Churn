"""Diagnostic subgroup metrics; results are not a fairness certification."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix, f1_score, recall_score


def subgroup_metrics(
    group: pd.Series, y_true: pd.Series, prediction: np.ndarray
) -> pd.DataFrame:
    rows = []
    for value in sorted(group.astype(str).unique()):
        mask = group.astype(str).eq(value).to_numpy()
        truth = np.asarray(y_true)[mask]
        pred = np.asarray(prediction)[mask]
        tn, fp, fn, tp = confusion_matrix(truth, pred, labels=[0, 1]).ravel()
        rows.append(
            {
                "group": value,
                "n": int(mask.sum()),
                "selection_rate": float(pred.mean()),
                "recall_tpr": float(recall_score(truth, pred, zero_division=0)),
                "f1": float(f1_score(truth, pred, zero_division=0)),
                "false_positive_rate": float(fp / (fp + tn)) if fp + tn else None,
                "false_negative_rate": float(fn / (fn + tp)) if fn + tp else None,
            }
        )
    return pd.DataFrame(rows)

