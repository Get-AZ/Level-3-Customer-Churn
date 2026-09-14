"""Validation helpers that fail closed on contract violations."""

from __future__ import annotations

import pandas as pd

from .contracts import EXCLUDED_FEATURE, MODEL_FEATURES, SOURCE_COLUMNS, TARGET


def validate_source_frame(frame: pd.DataFrame) -> None:
    """Validate the certified source schema without altering the frame."""
    if list(frame.columns) != SOURCE_COLUMNS:
        raise ValueError(f"Unexpected column contract: {list(frame.columns)!r}")
    if frame.empty:
        raise ValueError("Dataset must not be empty")
    if frame.isna().any().any():
        raise ValueError("Missing values are outside the certified dataset contract")
    if set(frame[TARGET].unique()) - {0, 1}:
        raise ValueError("Churn must contain binary values 0 and 1")
    if EXCLUDED_FEATURE not in frame.columns:
        raise ValueError("CustomerID must be present in the source for explicit exclusion")


def leakage_safe_xy(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Return the ten governed predictors and target; CustomerID is excluded."""
    validate_source_frame(frame)
    features = frame.loc[:, MODEL_FEATURES].copy()
    if EXCLUDED_FEATURE in features.columns:
        raise AssertionError("CustomerID exclusion failed")
    return features, frame[TARGET].copy()

