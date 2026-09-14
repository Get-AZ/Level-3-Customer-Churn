import unittest

from level3_churn.contracts import CATEGORICAL_FEATURES, NUMERIC_FEATURES
from level3_churn.preprocessing import build_preprocessor


class PreprocessingContractTests(unittest.TestCase):
    def test_preprocessor_has_only_governed_features(self):
        preprocessor = build_preprocessor()
        configured = []
        for _, _, columns in preprocessor.transformers:
            configured.extend(columns)
        self.assertEqual(configured, NUMERIC_FEATURES + CATEGORICAL_FEATURES)
        self.assertNotIn("CustomerID", configured)


if __name__ == "__main__":
    unittest.main()
