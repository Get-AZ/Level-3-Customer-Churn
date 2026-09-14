"""Command-line training entry point for an authorized local dataset."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

from .data_validation import leakage_safe_xy
from .evaluate import classification_metrics, positive_probability
from .modeling import select_by_training_cv


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output-model", type=Path, required=True)
    parser.add_argument("--output-metrics", type=Path, required=True)
    args = parser.parse_args()

    frame = pd.read_csv(args.data)
    features, target = leakage_safe_xy(frame)
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.20,
        random_state=42,
        stratify=target,
    )
    name, model, cv_results = select_by_training_cv(x_train, y_train)
    model.fit(x_train, y_train)
    prediction = model.predict(x_test)
    probability = positive_probability(model, x_test)
    metrics = classification_metrics(y_test, prediction, probability)
    metrics["selected_candidate"] = name
    metrics["cv_results"] = [row.__dict__ for row in cv_results]
    metrics["governance_status"] = "experimental_not_production"

    args.output_model.parent.mkdir(parents=True, exist_ok=True)
    args.output_metrics.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, args.output_model)
    args.output_metrics.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

