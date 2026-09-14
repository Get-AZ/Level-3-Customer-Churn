"""Fixed candidate definitions and training-only cross-validation."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from .preprocessing import build_preprocessor


@dataclass(frozen=True)
class CandidateResult:
    name: str
    mean_cv_f1: float
    std_cv_f1: float
    mean_cv_roc_auc: float


def candidate_pipelines(random_state: int = 42) -> dict[str, Pipeline]:
    classifiers = {
        "Logistic Regression": LogisticRegression(max_iter=2000, random_state=random_state),
        "Decision Tree": DecisionTreeClassifier(random_state=random_state),
        "Random Forest": RandomForestClassifier(
            n_estimators=500, random_state=random_state, n_jobs=-1
        ),
    }
    return {
        name: Pipeline([("preprocessor", build_preprocessor()), ("classifier", model)])
        for name, model in classifiers.items()
    }


def select_by_training_cv(
    x_train: pd.DataFrame, y_train: pd.Series, random_state: int = 42
) -> tuple[str, Pipeline, list[CandidateResult]]:
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=random_state)
    results: list[CandidateResult] = []
    pipelines = candidate_pipelines(random_state)
    for name, pipeline in pipelines.items():
        scores = cross_validate(
            pipeline,
            x_train,
            y_train,
            cv=cv,
            scoring={"f1": "f1", "roc_auc": "roc_auc"},
            n_jobs=1,
        )
        results.append(
            CandidateResult(
                name=name,
                mean_cv_f1=float(scores["test_f1"].mean()),
                std_cv_f1=float(scores["test_f1"].std()),
                mean_cv_roc_auc=float(scores["test_roc_auc"].mean()),
            )
        )
    winner = max(results, key=lambda row: row.mean_cv_f1)
    return winner.name, clone(pipelines[winner.name]), results

