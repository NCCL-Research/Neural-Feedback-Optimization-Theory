# Competing-model identifiability: computational milestone

**Status:** completed as an analytical/simulation prototype; not empirical validation, not preregistered, and not a participant study.

## Question

Can the proposed matched-mean two-policy design identify an NFOT-specific mechanism, rather than merely estimate the total effect of assigning one timing policy instead of another?

## Fixed design contrast

- Low spread: delays 1.9 and 2.1 s with equal probability.
- High spread: delays 0.5 and 3.5 s with equal probability.
- Both means are 2.0 s.
- Population variances are 0.01 s² and 2.25 s², respectively.

## Three competing model families

Let policy \(p\) assign delay \(D\), and let the policy-level latent score be the expectation of a delay-response function.

### 1. Timing-sensitivity kernel

\[
S_T(p;\mu,\sigma)=\mathbb{E}_{D\sim p}
\left[\exp\left(-\frac{(D-\mu)^2}{2\sigma^2}\right)\right].
\]

Here \(\mu\) is a task-specific preferred delay and \(\sigma\) is the width of the sensitivity window. These parameters are unknown and are not estimated from existing NFOT data.

**Key result:** the high-minus-low contrast can be positive or negative depending on \(\mu\) and \(\sigma\). A high-spread benefit is possible when one arm's support overlaps a narrow early optimum; a high-spread cost is possible when the optimum is near the common mean. Therefore, “greater spread helps” is not a prediction of this model without a prespecified kernel.

### 2. Exponential memory-retention account

\[
S_M(p;\lambda)=\mathbb{E}_{D\sim p}[\exp(-\lambda D)],
\qquad \lambda\geq 0.
\]

This is a deliberately simple monotone retention proxy. For any positive \(\lambda\), the more dispersed two-point policy has a **higher** expected score under this particular function: \(e^{-\lambda D}\) is convex, so Jensen's inequality gives \(\mathbb{E}[e^{-\lambda D}]\geq e^{-\lambda\mathbb{E}[D]}\). This does not establish that real recall follows this function. It demonstrates that a conventional monotone memory-decay account can produce a high-spread benefit under a matched mean, because the benefit from the shorter delay outweighs the cost from the longer delay in this mathematical model.

### 3. Temporal-uncertainty / expectancy account

A minimal variance-cost model is

\[
C_E(p)=\operatorname{Var}_p(D).
\]

The proposed policies differ by 2.24 s² in this cost. This is only a proxy for temporal uncertainty, not a complete hazard-learning or attention model. In particular, the two policies have the same two-point Shannon entropy (\(\log 2\)); a proper expectancy account would need to specify whether participants learn the support, hazard function, or trial-history-dependent temporal distribution. The current protocol does not measure subjective timing expectations.

## Executable result

The file src/competing_models.py calculates the policy expectations over transparent sensitivity grids. It deliberately reports latent scores, not recall probabilities, because no empirical link function or parameter estimates are available. tests/test_competing_models.py checks equal means, unequal variances, sign reversal in the timing-kernel family, and the convexity-based retention contrast.

Run:

    python -m unittest discover -s tests -v
    python src/competing_models.py --pretty

Only the Python standard library is required.

## What this establishes—and what it does not

1. **The current two-policy contrast is not mechanism-identifying.** Different model families can produce a policy difference, and the timing-kernel family can produce either sign. An observed high-minus-low difference alone cannot select NFOT over memory or expectancy accounts.
2. **Equal means do not isolate variance as a mechanism.** The policies also differ in support, tail locations, temporal predictability, and the commitment-to-test interval distribution if recall is scheduled a fixed time after feedback offset.
3. **The current NFOT mechanism is not yet quantitatively specified.** A theory-specific model must provide a fixed mapping from measured event history to a numerical outcome prediction before data are examined. Without that, “NFOT predicts” is not testable.
4. **No parameter values here are empirical.** The grid is an identifiability demonstration, not a fit, power analysis, or estimate of likely effect size.

## Next discriminating-design requirements

Before any confirmatory human study is considered by a qualified institution:

- Define one quantitative NFOT response kernel and its parameters independently of the outcome data, or derive them from a defensible independent source.
- Fix the choice-to-test clock separately from feedback offset, or explicitly define the target as the total timing-policy effect and model the altered retention interval.
- Add timing conditions that separate delay level from spread (for example, multiple means crossed with multiple spreads), rather than relying on one matched-mean pair.
- Specify and measure the temporal-expectancy account (e.g. trial-wise expected-time reports or a separately validated expectation measure); do not infer expectancy from delay assignment alone.
- Compare models on preregistered out-of-sample predictions, with participant-level grouping and an analysis plan that respects repeated measures.
- Keep the historical H2 predictive claim separate from this prospective H7 causal-policy question.

## Decision

**Milestone passed:** the executable analysis demonstrates that the current two-policy design estimates a total policy contrast but does not, by itself, identify an NFOT-specific mechanism. This is a useful design result: it prevents an underidentified experiment from being presented as a decisive theory test.

**Next milestone:** write a quantitative NFOT model that makes a directional, falsifiable prediction for a design with at least two mean-delay levels and two spread levels, then test whether that prediction differs from the prespecified memory and expectancy competitors before proposing any human data collection.
