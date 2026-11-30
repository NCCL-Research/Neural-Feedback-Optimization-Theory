import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from nfot_model_recovery import (
    build_design,
    fit_candidate_models,
    simulate_recovery,
    simulate_robustness,
)


class NFOTModelRecoveryTests(unittest.TestCase):
    def test_current_design_has_matched_means(self):
        rows = build_design("current")
        by_policy = {}
        for row in rows:
            by_policy.setdefault(row["policy"], []).append(row["delay_s"])
        means = {
            name: sum(values) / len(values)
            for name, values in by_policy.items()
        }
        self.assertAlmostEqual(means["low_spread"], 2.0)
        self.assertAlmostEqual(means["high_spread"], 2.0)

    def test_designs_have_similar_trial_counts(self):
        current = build_design("current")
        expanded = build_design("expanded")
        self.assertEqual(len(current), 160)
        self.assertEqual(len(expanded), 156)

    def test_candidate_fit_returns_all_models(self):
        rows = build_design("expanded")
        outcomes = [0.1 * row["delay_s"] for row in rows]
        result = fit_candidate_models(rows, outcomes)
        self.assertIn(result["selected"], ("timing", "memory", "expectancy"))
        self.assertEqual(set(result["bic"]), {"timing", "memory", "expectancy"})

    def test_robustness_covers_both_designs_and_all_scenarios(self):
        result = simulate_robustness(repetitions=2, seed=7)
        self.assertEqual(set(result["results"]), {"current", "expanded"})
        self.assertEqual(len(result["results"]["current"]["scenarios"]), 12)
        self.assertEqual(
            set(result["results"]["expanded"]["scenarios"]),
            set(result["results"]["current"]["scenarios"]),
        )

    def test_hybrid_is_reported_as_forced_choice_not_true_recovery(self):
        result = simulate_robustness(repetitions=2, seed=7)
        hybrid = result["results"]["expanded"]["scenarios"]["hybrid_50pct_timing"]
        self.assertEqual(hybrid["generating_kind"], "hybrid")
        self.assertIn("Forced-choice", hybrid["interpretation"])
        self.assertEqual(sum(hybrid["selected_counts"].values()), 2)

    def test_recovery_is_reproducible(self):
        first = simulate_recovery("current", repetitions=8, seed=41)
        second = simulate_recovery("current", repetitions=8, seed=41)
        self.assertEqual(first["confusion_counts"], second["confusion_counts"])


if __name__ == "__main__":
    unittest.main()
