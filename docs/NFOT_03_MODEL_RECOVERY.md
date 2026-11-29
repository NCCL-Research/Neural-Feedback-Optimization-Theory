# NFOT-03: synthetic model-recovery experiment

**Status:** computational prototype. All outcomes and parameters are synthetic. No participant data, empirical parameter estimates, or human study are involved.

## 1. Question

Can the proposed design distinguish three deliberately simplified candidate accounts?

1. **Timing sensitivity:** a peaked Gaussian timing-response function.
2. **Memory retention:** a monotone exponential decay function.
3. **Temporal expectancy:** a policy-level cost proportional to delay variance.

The test asks whether a BIC-based model-selection procedure recovers the model that generated simulated data.

## 2. Designs compared

Both schedules have approximately the same total number of observations per simulation replicate.

| Design | Policies | Delay support | Trials |
|---|---:|---|---:|
| Current | 2 | Low spread: 1.9/2.1 s; high spread: 0.5/3.5 s | 160 |
| Expanded | 6 | Means 1.5, 2.0, 2.5 s crossed with spreads 0.25 and 1.0 s | 156 |

The expanded schedule is a **design candidate for simulation only**, not an approved protocol or recommendation to run a human study.

## 3. Generating models

For a delay (J), the timing-sensitivity model uses:

[
f_T(J)=\exp\left[-\frac{1}{2}\left(\frac{J-2.0}{0.7}\right)^2\right].
]

The memory model uses:

[
f_M(J)=\exp(-0.35J).
]

The expectancy model uses a policy-level variance cost:

[
f_E(p)=-\frac{\operatorname{Var}_p(J)}
{\max_q\operatorname{Var}_q(J)}.
]

For each trial, the synthetic continuous outcome is:

[
Y_i=f_k(J_i,p_i)+\epsilon_i,
\qquad \epsilon_i\sim\mathcal{N}(0,0.5^2),
]

where (k) is the generating model. These parameter values are chosen to create a transparent demonstration. They are **not** estimated from NFOT data or claimed to be biologically realistic.

## 4. Fitting and model selection

Each candidate model is fitted by profiling an intercept and amplitude over a prespecified grid of shape parameters. The model with the smallest Bayesian Information Criterion (BIC) is selected.

The model-recovery matrix reports, for each generating model, how often each candidate is selected. Diagonal entries are correct recovery; off-diagonal entries are misclassification.

This is a deliberately small model set. It omits participant random effects, binary accuracy, trial-history learning, measurement error, and many plausible hybrid mechanisms. Therefore, recovery rates are conditional on this simplified simulation and must not be treated as expected performance in a real study.

## 5. Reproducibility

Run from the repository root:

```bash
python -m unittest tests.test_nfot_model_recovery -v
python src/nfot_model_recovery.py --design compare --repetitions 500
```

The implementation uses only the Python standard library. A fixed seed makes each run reproducible.

## 6. Interpretation gate

The relevant result is not merely a high overall recovery rate. Inspect each row of the confusion matrix:

- If timing sensitivity is often classified as expectancy under the current design, the two-policy contrast does not reliably separate those accounts under these assumptions.
- If the expanded design improves recovery, that indicates its additional mean/spread combinations are informative **within this model set**.
- If memory and timing sensitivity are confused, the delay range or noise may not support reliable discrimination.
- If a model is recovered only because the simulation used its exact assumed functional form, robustness to alternative parameter values and model misspecification remains untested.

Before any confirmatory design, the next iteration must add parameter sweeps, participant-level heterogeneity, outcome noise appropriate to the actual endpoint, temporal-history effects, and plausible hybrid models. It must also include model-misspecification checks so the procedure is not forced to choose among three wrong candidates.

## 7. Scientific boundary

A model-recovery simulation does not show that any candidate mechanism exists, that NFOT is correct, or that a timing intervention changes learning. It checks whether a proposed design and analysis can distinguish specified mathematical alternatives under stated synthetic assumptions.

Human-participant work remains outside this milestone and would require qualified adult institutional supervision, ethics review, and appropriate consent/assent and data safeguards.
