"""Dataset and feature contracts for the public reference implementation."""

TARGET = "Churn"
EXCLUDED_FEATURE = "CustomerID"

NUMERIC_FEATURES = [
    "Age",
    "Tenure",
    "Usage Frequency",
    "Support Calls",
    "Payment Delay",
    "Total Spend",
    "Last Interaction",
]

CATEGORICAL_FEATURES = [
    "Gender",
    "Subscription Type",
    "Contract Length",
]

MODEL_FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES
SOURCE_COLUMNS = [EXCLUDED_FEATURE] + MODEL_FEATURES + [TARGET]

