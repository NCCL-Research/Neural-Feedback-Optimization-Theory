"""Algebraic identifiability checks for candidate NFOT timing models."""
from __future__ import annotations
import argparse
import json
import math

POLICIES = {"low_spread": (1.9, 2.1), "high_spread": (0.5, 3.5)}

def mean(values):
    return sum(values) / len(values)

def exponential_policy_score(delays, tau_s):
    if tau_s <= 0:
        raise ValueError("tau_s must be positive")
    return mean([math.exp(-d / tau_s) for d in delays])

def current_commit_to_test(delays, feedback_duration_s=0.5, post_offset_wait_s=20.0):
    return [d + feedback_duration_s + post_offset_wait_s for d in delays]

def fixed_commit_to_test(delays, fixed_interval_s=22.5):
    return [fixed_interval_s for _ in delays]

def analyze():
    out = {
        "policy_means_s": {k: mean(v) for k, v in POLICIES.items()},
        "current_commit_to_test_s": {k: current_commit_to_test(v) for k, v in POLICIES.items()},
        "fixed_commit_to_test_s": {k: fixed_commit_to_test(v) for k, v in POLICIES.items()},
        "kernel_equivalence": [],
    }
    for tau in (0.5, 1.0, 2.0, 4.0):
        for name, delays in POLICIES.items():
            nfot_score = exponential_policy_score(delays, tau)
            memory_score = exponential_policy_score(delays, tau)
            out["kernel_equivalence"].append({
                "tau_s": tau, "policy": name,
                "nfot_candidate_score": nfot_score,
                "memory_model_score": memory_score,
                "absolute_difference": abs(nfot_score - memory_score),
            })
    out["conclusion"] = (
        "If candidate NFOT and memory models use the same exponential timing "
        "kernel, they are algebraically equivalent under these outcomes. "
        "Different labels do not create distinct predictions."
    )
    return out

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    print(json.dumps(analyze(), indent=2 if args.pretty else None, sort_keys=True))
