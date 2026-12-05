import unittest

import pandas as pd

from analysis.identifiability_audit import audit_identifiability


class IdentifiabilityAuditTests(unittest.TestCase):
    def test_detects_exact_delay_flash_aliasing_within_and_between_subjects(self):
        frame = pd.DataFrame({
            "subject": ["A"] * 4 + ["B"] * 4,
            "n_flashes": [20, 30, 40, 50, 25, 35, 45, 55],
            "L_s": [2.5, 3.75, 5.0, 6.25, 3.125, 4.375, 5.625, 6.875],
        })
        report = audit_identifiability(frame)
        self.assertEqual(report["status"], "PERFECT_LINEAR_ALIASING")
        self.assertAlmostEqual(report["affine_relation"]["intercept"], 0.0, places=10)
        self.assertAlmostEqual(report["affine_relation"]["slope"], 0.125, places=10)
        self.assertAlmostEqual(report["affine_relation"]["max_abs_residual"], 0.0, places=10)
        self.assertEqual(report["design_identifiability"]["rank_of_[delay_flash_count]"], 1)
        self.assertEqual(report["design_identifiability"]["within_participant_predictor_rank"], 1)
        self.assertFalse(report["design_identifiability"]["separate_delay_and_flash_coefficients_estimable"])

    def test_detects_affine_aliasing_with_nonzero_intercept(self):
        frame = pd.DataFrame({
            "subject": ["A"] * 3 + ["B"] * 3,
            "n_flashes": [20, 30, 40, 25, 35, 45],
            "L_s": [3.75, 5.0, 6.25, 4.375, 5.625, 6.875],
        })
        report = audit_identifiability(frame)
        self.assertEqual(report["status"], "PERFECT_LINEAR_ALIASING")
        self.assertAlmostEqual(report["affine_relation"]["intercept"], 1.25, places=10)
        self.assertAlmostEqual(report["affine_relation"]["slope"], 0.125, places=10)
        # The two predictor columns alone can have rank 2 when the intercept
        # is nonzero; the full model matrix including its intercept is rank 2.
        self.assertEqual(report["design_identifiability"]["rank_of_[delay_flash_count]"], 2)
        self.assertEqual(report["design_identifiability"]["rank_of_[intercept_delay_flash_count]"], 2)
        self.assertEqual(report["design_identifiability"]["within_participant_predictor_rank"], 1)
        self.assertFalse(report["design_identifiability"]["separate_delay_and_flash_coefficients_estimable"])

    def test_does_not_flag_non_collinear_data(self):
        frame = pd.DataFrame({
            "subject": ["A"] * 3 + ["B"] * 3,
            "n_flashes": [20, 30, 40, 20, 30, 40],
            "L_s": [2.0, 4.0, 4.5, 3.0, 3.5, 6.0],
        })
        report = audit_identifiability(frame)
        self.assertEqual(report["status"], "NO_EXACT_LINEAR_ALIASING_DETECTED")
        self.assertTrue(report["design_identifiability"]["separate_delay_and_flash_coefficients_estimable"])

    def test_rejects_missing_columns(self):
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            audit_identifiability(pd.DataFrame({"L_s": [1, 2]}))


if __name__ == "__main__":
    unittest.main()
