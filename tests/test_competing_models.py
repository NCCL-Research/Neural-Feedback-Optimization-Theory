import sys
import unittest
from pathlib import Path

# Make the src/ module importable when unittest discovery starts at repo root.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from competing_models import (
    HIGH_SPREAD,
    LOW_SPREAD,
    expected_memory_retention,
    expected_timing_kernel,
    policy_contrasts,
)


class CompetingModelTests(unittest.TestCase):
    def test_policies_have_equal_means(self):
        self.assertAlmostEqual(LOW_SPREAD.mean_s, HIGH_SPREAD.mean_s, places=12)
        self.assertAlmostEqual(LOW_SPREAD.mean_s, 2.0, places=12)

    def test_high_spread_has_greater_variance(self):
        self.assertGreater(HIGH_SPREAD.variance_s2, LOW_SPREAD.variance_s2)

    def test_timing_kernel_can_reverse_sign(self):
        early = expected_timing_kernel(HIGH_SPREAD, 0.5, 0.5) - expected_timing_kernel(LOW_SPREAD, 0.5, 0.5)
        middle = expected_timing_kernel(HIGH_SPREAD, 2.0, 0.75) - expected_timing_kernel(LOW_SPREAD, 2.0, 0.75)
        self.assertGreater(early, 0)
        self.assertLess(middle, 0)

    def test_exponential_retention_contrast_is_negative(self):
        delta = expected_memory_retention(HIGH_SPREAD, 0.2) - expected_memory_retention(LOW_SPREAD, 0.2)
        self.assertLess(delta, 0)

    def test_report_contains_model_families(self):
        report = policy_contrasts()["high_minus_low"]
        self.assertIn("timing_kernel_sensitivity_grid", report)
        self.assertIn("exponential_memory_retention_grid", report)


if __name__ == "__main__":
    unittest.main()
