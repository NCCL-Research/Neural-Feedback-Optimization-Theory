#!/usr/bin/env python3
"""Generate an idealized NFOT two-clock event schedule.

This is a planning utility, not an EEG tool and not an empirical analysis.
Generated rows are synthetic schedule specifications. Actual studies must use
measured event timestamps and independently validate physical display timing.
"""

from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path
from typing import Iterable

POLICY_DELAYS = {
    "low": (1.9, 2.1),
    "high": (0.5, 3.5),
}


def build_schedule(
    *,
    policy: str,
    n_episodes: int = 12,
    seed: int = 20261202,
    episode_interval_s: float = 45.0,
    feedback_duration_s: float = 0.5,
    feedback_anchor_s: float = 20.0,
    commitment_anchor_s: float = 22.5,
) -> list[dict[str, float | int | str]]:
    """Create a balanced-clock, randomized ideal schedule for one delay policy."""
    if policy not in POLICY_DELAYS:
        raise ValueError(f"policy must be one of {tuple(POLICY_DELAYS)}")
    if n_episodes < 2:
        raise ValueError("n_episodes must be at least 2")
    if episode_interval_s <= 0 or feedback_duration_s < 0:
        raise ValueError("episode interval must be positive and feedback duration nonnegative")
    if feedback_anchor_s <= 0 or commitment_anchor_s <= 0:
        raise ValueError("recall anchor intervals must be positive")
    latest_test_after_commit = max(
        max(POLICY_DELAYS[policy]) + feedback_duration_s + feedback_anchor_s,
        commitment_anchor_s,
    )
    if episode_interval_s <= latest_test_after_commit:
        raise ValueError(
            "episode interval must exceed the latest possible recall-test time "
            "to avoid overlapping episodes"
        )

    rng = random.Random(seed)
    clocks = ["feedback"] * (n_episodes // 2) + ["commitment"] * (n_episodes // 2)
    if n_episodes % 2:
        clocks.append(rng.choice(("feedback", "commitment")))
    rng.shuffle(clocks)

    low, high = POLICY_DELAYS[policy]
    delays = [low] * (n_episodes // 2) + [high] * (n_episodes // 2)
    if n_episodes % 2:
        delays.append(rng.choice((low, high)))
    rng.shuffle(delays)

    rows: list[dict[str, float | int | str]] = []
    for index, (clock, delay) in enumerate(zip(clocks, delays)):
        commit = index * episode_interval_s
        feedback_on = commit + delay
        feedback_off = feedback_on + feedback_duration_s
        if clock == "feedback":
            test = feedback_off + feedback_anchor_s
        else:
            test = commit + commitment_anchor_s

        rows.append({
            "episode": index + 1,
            "policy": policy,
            "delay_assigned_s": delay,
            "recall_clock": clock,
            "t_commit_s": commit,
            "t_feedback_on_s": feedback_on,
            "t_feedback_off_s": feedback_off,
            "t_test_s": test,
            "commitment_to_test_s": test - commit,
            "feedback_offset_to_test_s": test - feedback_off,
        })
    return rows


def write_csv(rows: Iterable[dict[str, float | int | str]], output: str | Path) -> None:
    rows = list(rows)
    if not rows:
        raise ValueError("cannot write an empty schedule")
    with Path(output).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", choices=tuple(POLICY_DELAYS), required=True)
    parser.add_argument("--episodes", type=int, default=12)
    parser.add_argument("--seed", type=int, default=20261202)
    parser.add_argument("--episode-interval", type=float, default=45.0)
    parser.add_argument("--feedback-duration", type=float, default=0.5)
    parser.add_argument("--output", default="two_clock_schedule.csv")
    args = parser.parse_args()

    rows = build_schedule(
        policy=args.policy,
        n_episodes=args.episodes,
        seed=args.seed,
        episode_interval_s=args.episode_interval,
        feedback_duration_s=args.feedback_duration,
    )
    write_csv(rows, args.output)
    print(f"wrote {len(rows)} synthetic schedule rows to {args.output}")
    print("Reminder: programmed times are not verified physical display timestamps.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
