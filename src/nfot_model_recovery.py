"""Synthetic model-recovery audit for NFOT-03.

All parameters and outcomes are illustrative. This module tests whether a
specified analysis can recover the generating model under declared synthetic
assumptions; it does not estimate biological parameters or predict real effects.
Only the Python standard library is required.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from collections import defaultdict

MODEL_NAMES = ("timing", "memory", "expectancy")
TIMING_MU_GRID = (0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0)
TIMING_WIDTH_GRID = (0.25, 0.4, 0.6, 0.8, 1.0, 1.5, 2.0, 3.0)
MEMORY_RATE_GRID = (0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5)


def build_design(name: str) -> list[dict]:
    """Return balanced synthetic schedules with equal total trial counts.

    current: the proposed two policies, each with two equally weighted delays.
    expanded: six policies crossing three means and two spread levels.
    """
    if name == "current":
        policies = [
            ("low_spread", (1.9, 2.1)),
            ("high_spread", (0.5, 3.5)),
        ]
        repetitions_per_delay = 40
    elif name == "expanded":
        policies = []
        for mean in (1.5, 2.0, 2.5):
            for spread in (0.25, 1.0):
                policies.append(
                    (f"mean_{mean}_spread_{spread}", (mean - spread, mean + spread))
                )
        repetitions_per_delay = 13
    else:
        raise ValueError("design must be 'current' or 'expanded'")

    rows = []
    for policy, delays in policies:
        mean = sum(delays) / len(delays)
        variance = sum((delay - mean) ** 2 for delay in delays) / len(delays)
        for delay in delays:
            for _ in range(repetitions_per_delay):
                rows.append({
                    "delay_s": delay,
                    "policy_variance_s2": variance,
                    "policy": policy,
                })
    return rows


def _features(model: str, rows: list[dict], params: tuple[float, ...]) -> list[float]:
    max_variance = max(row["policy_variance_s2"] for row in rows) or 1.0
    values = []
    for row in rows:
        delay = row["delay_s"]
        if model == "timing":
            optimum, width = params
            if width <= 0:
                raise ValueError("timing width must be positive")
            value = math.exp(-0.5 * ((delay - optimum) / width) ** 2)
        elif model == "memory":
            (rate,) = params
            if rate < 0:
                raise ValueError("memory rate must be non-negative")
            value = math.exp(-rate * delay)
        elif model == "expectancy":
            value = -row["policy_variance_s2"] / max_variance
        else:
            raise ValueError(f"unknown model: {model}")
        values.append(value)
    return values


def _linear_fit_sse(outcomes: list[float], features: list[float]) -> float:
    """Fit intercept + amplitude*feature by least squares; return residual SSE."""
    mean_x = sum(features) / len(features)
    mean_y = sum(outcomes) / len(outcomes)
    denominator = sum((x - mean_x) ** 2 for x in features)
    if denominator < 1e-14:
        amplitude = 0.0
    else:
        amplitude = sum(
            (x - mean_x) * (y - mean_y)
            for x, y in zip(features, outcomes)
        ) / denominator
    intercept = mean_y - amplitude * mean_x
    return sum(
        (y - (intercept + amplitude * x)) ** 2
        for x, y in zip(outcomes, features)
    )


def _bic(sse: float, n: int, parameter_count: int) -> float:
    return n * math.log(max(sse / n, 1e-12)) + parameter_count * math.log(n)


def fit_candidate_models(rows: list[dict], outcomes: list[float]) -> dict:
    """Fit the three prespecified model families using grid search and BIC."""
    n = len(outcomes)
    if n != len(rows) or n < 5:
        raise ValueError("rows and outcomes must have equal length >= 5")

    best_timing = (float("inf"), None)
    for optimum in TIMING_MU_GRID:
        for width in TIMING_WIDTH_GRID:
            feature = _features("timing", rows, (optimum, width))
            score = _bic(_linear_fit_sse(outcomes, feature), n, 4)
            if score < best_timing[0]:
                best_timing = (score, {"optimum_s": optimum, "width_s": width})

    best_memory = (float("inf"), None)
    for rate in MEMORY_RATE_GRID:
        feature = _features("memory", rows, (rate,))
        score = _bic(_linear_fit_sse(outcomes, feature), n, 3)
        if score < best_memory[0]:
            best_memory = (score, {"decay_rate_per_s": rate})

    expectancy_feature = _features("expectancy", rows, ())
    expectancy_score = _bic(_linear_fit_sse(outcomes, expectancy_feature), n, 3)

    scores = {
        "timing": best_timing[0],
        "memory": best_memory[0],
        "expectancy": expectancy_score,
    }
    selected = min(scores, key=scores.get)
    return {"selected": selected, "bic": scores,
            "timing_parameters": best_timing[1],
            "memory_parameters": best_memory[1]}


def _generating_feature(model: str, row: dict, rows: list[dict]) -> float:
    max_variance = max(r["policy_variance_s2"] for r in rows) or 1.0
    delay = row["delay_s"]
    if model == "timing":
        return math.exp(-0.5 * ((delay - 2.0) / 0.7) ** 2)
    if model == "memory":
        return math.exp(-0.35 * delay)
    if model == "expectancy":
        return -row["policy_variance_s2"] / max_variance
    raise ValueError(f"unknown model: {model}")


def simulate_recovery(
    design: str = "current",
    repetitions: int = 200,
    noise_sd: float = 0.5,
    seed: int = 20261129,
) -> dict:
    """Estimate model-selection recovery under one declared synthetic scenario."""
    if repetitions < 1 or noise_sd <= 0:
        raise ValueError("repetitions and noise_sd must be positive")

    rows = build_design(design)
    rng = random.Random(seed)
    counts = {truth: defaultdict(int) for truth in MODEL_NAMES}

    for truth in MODEL_NAMES:
        for _ in range(repetitions):
            outcomes = [
                _generating_feature(truth, row, rows) + rng.gauss(0.0, noise_sd)
                for row in rows
            ]
            selected = fit_candidate_models(rows, outcomes)["selected"]
            counts[truth][selected] += 1

    confusion = {
        truth: {candidate: counts[truth][candidate] for candidate in MODEL_NAMES}
        for truth in MODEL_NAMES
    }
    recovery = {
        truth: counts[truth][truth] / repetitions for truth in MODEL_NAMES
    }
    return {
        "design": design,
        "n_trials_per_replicate": len(rows),
        "repetitions_per_generating_model": repetitions,
        "noise_sd": noise_sd,
        "seed": seed,
        "synthetic_generating_parameters": {
            "timing": {"optimum_s": 2.0, "width_s": 0.7, "amplitude": 1.0},
            "memory": {"decay_rate_per_s": 0.35, "amplitude": 1.0},
            "expectancy": {"variance_cost_amplitude": 1.0},
        },
        "model_recovery_rate": recovery,
        "confusion_counts": confusion,
        "interpretation": (
            "Synthetic model-recovery results conditional on the declared "
            "candidate families, parameter values, noise, design, and BIC "
            "selection procedure. Not empirical evidence or a power analysis."
        ),
    }


def compare_designs(repetitions: int = 200, noise_sd: float = 0.5,
                    seed: int = 20261129) -> dict:
    return {
        "assumptions": {
            "repetitions": repetitions,
            "noise_sd": noise_sd,
            "seed": seed,
            "outcome": "continuous synthetic score with additive Gaussian noise",
            "fitting": "least-squares profile over shape grids; BIC selection",
        },
        "current": simulate_recovery("current", repetitions, noise_sd, seed),
        "expanded": simulate_recovery("expanded", repetitions, noise_sd, seed + 1),
    }




def _scenario_feature(kind: str, row: dict, rows: list[dict], parameters: dict) -> float:
    """Generate one outcome feature under an explicit robustness scenario."""
    delay = row["delay_s"]
    max_variance = max(r["policy_variance_s2"] for r in rows) or 1.0
    if kind == "timing":
        optimum = parameters["optimum_s"]
        width = parameters["width_s"]
        return math.exp(-0.5 * ((delay - optimum) / width) ** 2)
    if kind == "memory":
        return math.exp(-parameters["decay_rate_per_s"] * delay)
    if kind == "hybrid":
        timing_weight = parameters["timing_weight"]
        timing = math.exp(
            -0.5 * ((delay - parameters["optimum_s"]) / parameters["width_s"]) ** 2
        )
        memory = math.exp(-parameters["decay_rate_per_s"] * delay)
        return timing_weight * timing + (1.0 - timing_weight) * memory
    raise ValueError(f"unknown scenario generator: {kind}")


ROBUSTNESS_SCENARIOS = (
    {"name": "timing_optimum_1.0", "kind": "timing",
     "parameters": {"optimum_s": 1.0, "width_s": 0.7}, "noise_sd": 0.5},
    {"name": "timing_optimum_3.0", "kind": "timing",
     "parameters": {"optimum_s": 3.0, "width_s": 0.7}, "noise_sd": 0.5},
    {"name": "timing_narrow", "kind": "timing",
     "parameters": {"optimum_s": 2.0, "width_s": 0.4}, "noise_sd": 0.5},
    {"name": "timing_broad", "kind": "timing",
     "parameters": {"optimum_s": 2.0, "width_s": 1.5}, "noise_sd": 0.5},
    {"name": "memory_fast", "kind": "memory",
     "parameters": {"decay_rate_per_s": 0.2}, "noise_sd": 0.5},
    {"name": "memory_slow", "kind": "memory",
     "parameters": {"decay_rate_per_s": 0.75}, "noise_sd": 0.5},
    {"name": "timing_low_noise", "kind": "timing",
     "parameters": {"optimum_s": 2.0, "width_s": 0.7}, "noise_sd": 0.25},
    {"name": "timing_high_noise", "kind": "timing",
     "parameters": {"optimum_s": 2.0, "width_s": 0.7}, "noise_sd": 1.0},
    {"name": "memory_high_noise", "kind": "memory",
     "parameters": {"decay_rate_per_s": 0.35}, "noise_sd": 1.0},
    {"name": "hybrid_25pct_timing", "kind": "hybrid",
     "parameters": {"timing_weight": 0.25, "optimum_s": 2.0,
                    "width_s": 0.7, "decay_rate_per_s": 0.35}, "noise_sd": 0.5},
    {"name": "hybrid_50pct_timing", "kind": "hybrid",
     "parameters": {"timing_weight": 0.50, "optimum_s": 2.0,
                    "width_s": 0.7, "decay_rate_per_s": 0.35}, "noise_sd": 0.5},
    {"name": "hybrid_75pct_timing", "kind": "hybrid",
     "parameters": {"timing_weight": 0.75, "optimum_s": 2.0,
                    "width_s": 0.7, "decay_rate_per_s": 0.35}, "noise_sd": 0.5},
)


def simulate_robustness(repetitions: int = 50, seed: int = 20261130) -> dict:
    """Run parameter-stress and omitted-hybrid scenarios for both designs.

    Hybrid scenarios are deliberately outside the three fitted candidate
    families. Their selected labels are forced-choice approximations, not
    recovery of the true hybrid generator.
    """
    if repetitions < 1:
        raise ValueError("repetitions must be positive")
    results = {}
    for design_index, design in enumerate(("current", "expanded")):
        rows = build_design(design)
        design_results = {}
        for scenario_index, scenario in enumerate(ROBUSTNESS_SCENARIOS):
            rng = random.Random(seed + design_index * 100_000 + scenario_index)
            counts = {name: 0 for name in MODEL_NAMES}
            for _ in range(repetitions):
                features = [
                    _scenario_feature(
                        scenario["kind"], row, rows, scenario["parameters"]
                    )
                    for row in rows
                ]
                outcomes = [
                    feature + rng.gauss(0.0, scenario["noise_sd"])
                    for feature in features
                ]
                selected = fit_candidate_models(rows, outcomes)["selected"]
                counts[selected] += 1
            design_results[scenario["name"]] = {
                "generating_kind": scenario["kind"],
                "generating_parameters": scenario["parameters"],
                "noise_sd": scenario["noise_sd"],
                "selected_counts": counts,
                "selected_proportions": {
                    name: counts[name] / repetitions for name in MODEL_NAMES
                },
                "interpretation": (
                    "Forced-choice approximation among the three fitted candidates; "
                    "the hybrid generator is omitted from that candidate set."
                    if scenario["kind"] == "hybrid"
                    else "Parameter/noise stress result conditional on this synthetic generator."
                ),
            }
        results[design] = {
            "n_trials_per_replicate": len(rows),
            "scenarios": design_results,
        }
    return {
        "repetitions_per_scenario": repetitions,
        "seed": seed,
        "candidate_models": list(MODEL_NAMES),
        "results": results,
        "scientific_boundary": (
            "All results are synthetic. Hybrid scenarios are intentionally "
            "misspecified relative to the fitted candidate set; selection does "
            "not identify the hybrid mechanism or establish any biological process."
        ),
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions", type=int, default=200)
    parser.add_argument("--noise-sd", type=float, default=0.5)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--design", choices=("current", "expanded", "compare"),
                        default="compare")
    parser.add_argument("--robustness", action="store_true",
                        help="run NFOT-04 parameter and misspecification scenarios")
    args = parser.parse_args()
    if args.robustness:
        result = simulate_robustness(args.repetitions, args.seed)
    elif args.design == "compare":
        result = compare_designs(args.repetitions, args.noise_sd, args.seed)
    else:
        result = simulate_recovery(args.design, args.repetitions,
                                   args.noise_sd, args.seed)
    print(json.dumps(result, indent=2, sort_keys=True))
