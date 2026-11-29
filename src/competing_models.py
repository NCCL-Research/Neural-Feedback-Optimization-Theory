"""Policy-level competing models for the NFOT matched-mean timing design.

Computes expected latent scores under two illustrative delay policies. It does
not estimate recall probabilities or biological parameters. Grid values are
sensitivity-analysis choices, not empirical estimates.
"""
from __future__ import annotations
import argparse
import json
import math
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class DelayPolicy:
    name: str
    delays_s: tuple[float, ...]

    @property
    def mean_s(self):
        return sum(self.delays_s) / len(self.delays_s)

    @property
    def variance_s2(self):
        m = self.mean_s
        return sum((d - m) ** 2 for d in self.delays_s) / len(self.delays_s)


LOW_SPREAD = DelayPolicy("low_spread", (1.9, 2.1))
HIGH_SPREAD = DelayPolicy("high_spread", (0.5, 3.5))


def expected_timing_kernel(policy, optimum_s, width_s):
    if width_s <= 0:
        raise ValueError("width_s must be positive")
    return sum(math.exp(-0.5 * ((d - optimum_s) / width_s) ** 2)
               for d in policy.delays_s) / len(policy.delays_s)


def expected_memory_retention(policy, decay_rate_per_s):
    if decay_rate_per_s < 0:
        raise ValueError("decay_rate_per_s must be non-negative")
    return sum(math.exp(-decay_rate_per_s * d) for d in policy.delays_s) / len(policy.delays_s)


def temporal_variability_cost(policy):
    return policy.variance_s2


def policy_contrasts():
    timing = []
    for optimum in (0.5, 1.0, 2.0, 3.0, 3.5):
        for width in (0.5, 0.75, 1.0, 1.5):
            delta = (expected_timing_kernel(HIGH_SPREAD, optimum, width)
                     - expected_timing_kernel(LOW_SPREAD, optimum, width))
            timing.append({"optimum_s": optimum, "width_s": width, "delta_score": delta})
    memory = []
    for rate in (0.05, 0.1, 0.2, 0.4):
        delta = (expected_memory_retention(HIGH_SPREAD, rate)
                 - expected_memory_retention(LOW_SPREAD, rate))
        memory.append({"decay_rate_per_s": rate, "delta_score": delta})
    return {
        "policies": {
            "low_spread": asdict(LOW_SPREAD) | {"mean_s": LOW_SPREAD.mean_s,
                                                "variance_s2": LOW_SPREAD.variance_s2},
            "high_spread": asdict(HIGH_SPREAD) | {"mean_s": HIGH_SPREAD.mean_s,
                                                 "variance_s2": HIGH_SPREAD.variance_s2},
        },
        "high_minus_low": {
            "timing_kernel_sensitivity_grid": timing,
            "exponential_memory_retention_grid": memory,
            "variance_cost_delta_s2": temporal_variability_cost(HIGH_SPREAD) - temporal_variability_cost(LOW_SPREAD),
        },
        "interpretation": (
            "Illustrative latent-score sensitivity analysis only. No parameters "
            "are fitted and no recall probabilities are predicted. Opposite signs "
            "across timing-kernel settings show that the two-policy contrast does "
            "not determine a unique mechanistic prediction."
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    print(json.dumps(policy_contrasts(), indent=2 if args.pretty else None, sort_keys=True))
