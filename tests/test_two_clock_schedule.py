import unittest

from analysis.two_clock_schedule import build_schedule


class TwoClockScheduleTests(unittest.TestCase):
    def test_schedule_is_reproducible(self):
        first = build_schedule(policy="low", n_episodes=8, seed=17)
        second = build_schedule(policy="low", n_episodes=8, seed=17)
        self.assertEqual(first, second)

    def test_balances_recall_clock_for_even_episode_count(self):
        rows = build_schedule(policy="high", n_episodes=10, seed=23)
        clocks = [row["recall_clock"] for row in rows]
        self.assertEqual(clocks.count("feedback"), 5)
        self.assertEqual(clocks.count("commitment"), 5)

    def test_low_and_high_policies_have_matched_candidate_means(self):
        low = build_schedule(policy="low", n_episodes=200, seed=3)
        high = build_schedule(policy="high", n_episodes=200, seed=3)
        self.assertAlmostEqual(sum(r["delay_assigned_s"] for r in low) / len(low), 2.0)
        self.assertAlmostEqual(sum(r["delay_assigned_s"] for r in high) / len(high), 2.0)

    def test_feedback_clock_is_anchored_to_feedback_offset(self):
        rows = build_schedule(policy="high", n_episodes=20, seed=4)
        for row in rows:
            if row["recall_clock"] == "feedback":
                self.assertAlmostEqual(
                    row["feedback_offset_to_test_s"], 20.0
                )

    def test_commitment_clock_is_anchored_to_commitment(self):
        rows = build_schedule(policy="low", n_episodes=20, seed=5)
        for row in rows:
            if row["recall_clock"] == "commitment":
                self.assertAlmostEqual(
                    row["commitment_to_test_s"], 22.5
                )

    def test_rejects_unknown_policy_too_few_episodes_and_overlap(self):
        with self.assertRaises(ValueError):
            build_schedule(policy="medium")
        with self.assertRaises(ValueError):
            build_schedule(policy="low", n_episodes=1)
        with self.assertRaises(ValueError):
            build_schedule(policy="high", n_episodes=12, episode_interval_s=20.0)


if __name__ == "__main__":
    unittest.main()
