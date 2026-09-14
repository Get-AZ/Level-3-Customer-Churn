import pandas as pd
import unittest

from level3_churn.contracts import MODEL_FEATURES, SOURCE_COLUMNS
from level3_churn.data_validation import leakage_safe_xy


def sample_frame():
    return pd.DataFrame(
        [[1, 30, "Female", 12, 8, 1, 0, "Basic", "Monthly", 500, 5, 0]],
        columns=SOURCE_COLUMNS,
    )


class DatasetContractTests(unittest.TestCase):
    def test_customerid_is_excluded(self):
        features, target = leakage_safe_xy(sample_frame())
        self.assertEqual(list(features.columns), MODEL_FEATURES)
        self.assertNotIn("CustomerID", features.columns)
        self.assertEqual(target.tolist(), [0])

    def test_column_reordering_fails_closed(self):
        frame = sample_frame()[list(reversed(SOURCE_COLUMNS))]
        with self.assertRaisesRegex(ValueError, "column contract"):
            leakage_safe_xy(frame)


if __name__ == "__main__":
    unittest.main()
