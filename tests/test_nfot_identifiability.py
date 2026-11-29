import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from nfot_identifiability import POLICIES, analyze, current_commit_to_test, fixed_commit_to_test, mean

class NFOTIdentifiabilityTests(unittest.TestCase):
    def test_matched_means(self):
        self.assertAlmostEqual(mean(POLICIES["low_spread"]), mean(POLICIES["high_spread"]))
    def test_current_schedule_changes_commit_to_test_distribution(self):
        low = current_commit_to_test(POLICIES["low_spread"])
        high = current_commit_to_test(POLICIES["high_spread"])
        self.assertNotEqual(sorted(low), sorted(high))
        self.assertAlmostEqual(mean(low), mean(high))
    def test_commit_anchored_schedule_fixes_test_interval(self):
        for delays in POLICIES.values():
            self.assertEqual(set(fixed_commit_to_test(delays)), {22.5})
    def test_same_kernel_models_are_exactly_equivalent(self):
        self.assertTrue(all(row["absolute_difference"] == 0 for row in analyze()["kernel_equivalence"]))

if __name__ == "__main__":
    unittest.main()
