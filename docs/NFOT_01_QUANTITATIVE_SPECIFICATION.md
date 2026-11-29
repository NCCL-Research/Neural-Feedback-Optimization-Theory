# NFOT-01: quantitative specification and identifiability gate

**Status:** analytical specification milestone. No empirical parameters fitted; no human study conducted or authorized.

## 1. Why a theory-specific equation cannot yet be honestly claimed

The current NFOT v6 manuscript defines the operational WBG as \(L=t_{fb}-t_0\), and H2 asks whether distributional summaries of historical \(L\) improve prediction beyond its mean. H7 separately asks whether randomized post-selection feedback timing changes a downstream outcome.

Neither the manuscript nor the current prospective protocol specifies a unique quantitative mapping from a measured timing distribution to a downstream learning update. In particular, there is no independently justified kernel, parameter value, or mapping from the software WBG to a biological eligibility trace. Choosing such a kernel now and calling it “the NFOT equation” would add an unsupported assumption.

## 2. A candidate model form—and its limitation

A generic timing-weighted update model can be written:

\[
\Delta w_i = \alpha\,x_i\,K(J_i;\theta),
\qquad
\mathbb{E}[\Delta w\mid p]
=\alpha\,\mathbb{E}_{J\sim p}[xK(J;\theta)].
\]

Here \(J_i=t_{on,i}-t_{commit,i}\) is the physically measured post-commit feedback delay, \(x_i\) is a prespecified task-relevant eligibility/association term, and \(K\) is a timing kernel. This is a candidate mathematical family, **not an established NFOT mechanism**. The current evidence does not identify \(K\), \(\theta\), or \(x_i\).

For illustration only, suppose:

\[
K(J;\tau)=e^{-J/\tau}.
\]

A conventional memory-retention account can use exactly the same mathematical function:

\[
M(J;\tau)=e^{-J/\tau}.
\]

Then \(K(J;\tau)\equiv M(J;\tau)\) for every delay and every \(\tau\). Their policy-level predictions are exactly equal. No sample size, statistical test, or additional delay arm can distinguish two models that make identical predictions under the measured variables. Calling one “eligibility” and the other “memory” does not make them different models.

A theory-specific NFOT model therefore needs a constraint on the kernel or a distinct observable consequence that is justified independently of the outcome data.

## 3. The present timing protocol has an additional interval confound

With feedback duration \(d_f=0.5\) s and recall beginning 20 s after feedback offset:

\[
T_{commit\rightarrow test}=J+d_f+20.
\]

The low-spread policy therefore produces commitment-to-test intervals 22.4 and 22.6 s; the high-spread policy produces 21.0 and 24.0 s. Both average 22.5 s, but their distributions differ. Thus the intervention changes both feedback delay and the distribution of time from commitment to recall.

A schedule anchored to commitment,

\[
T_{test}=T_{commit}+22.5\text{ s},
\]

would hold commitment-to-test constant across assigned delays. It would not magically remove every memory or consolidation explanation, because feedback-to-test time would then vary. It does, however, remove the specific commitment-to-test distribution difference and makes the remaining temporal assumptions explicit.

## 4. What a discriminating NFOT test requires

Before a confirmatory experiment is designed, the theory must choose and justify:

1. **Target interval:** historical WBG \(L=t_{fb}-t_0\), or prospective post-commit delay \(J=t_{on}-t_{commit}\). They are not interchangeable.
2. **Kernel:** a fixed functional form \(K\), including its support and shape, with parameter constraints obtained independently of the outcome data.
3. **Eligibility term:** an observable and prespecified \(x_i\), rather than a latent biological trace inferred from software timestamps.
4. **Outcome mapping:** a defined link from accumulated update to a behavioral endpoint, with parameters calibrated independently or frozen before confirmatory testing.
5. **Competitor constraints:** memory and expectancy models specified with their own independently justified inputs and parameters.
6. **Distinctive prediction:** at least one design condition where NFOT and its strongest competitor predict meaningfully different outcomes before data collection.

A factorial design crossing multiple delay means with multiple spreads may help characterize a response surface, but more conditions alone do not solve model equivalence. Identifiability comes from different predictions plus independent constraints, not merely a larger experiment.

## 5. H2 and H7 must remain separate

- **H2:** does historical WBG distribution add out-of-sample predictive information beyond mean WBG? This requires source-level event/label reconstruction and participant-grouped validation.
- **H7:** does randomized post-selection timing affect a downstream outcome? This requires a prospective randomized intervention and a downstream endpoint.

A successful H7 experiment would not automatically validate H2. A successful H2 prediction would not establish a causal effect. Neither alone establishes a biological eligibility trace.

## 6. Computational artifact

The file src/nfot_identifiability.py computes illustrative policy-level exponential scores, demonstrates exact equivalence when two model labels use the same kernel, and compares the current test schedule with a commitment-anchored schedule.

Run:

    python -m unittest discover -s tests -v
    python src/nfot_identifiability.py --pretty

The accompanying tests check equal means, the current schedule's varying commitment-to-test intervals, the fixed commitment-anchored interval, and exact same-kernel model equivalence. All calculations are design algebra, not empirical estimates.

## Decision

**NFOT-01 passes as a specification/identifiability gate, not as a validated theory model.** We have established that the existing documents do not yet determine a unique NFOT equation, and that a generic exponential timing kernel is indistinguishable from an exponential memory model if both use the same measured interval.

**Next decision:** recover the intended theoretical mechanism from the actual NFOT authorship/specification—not infer it from desired results—then write its kernel and parameter constraints. If no independent basis exists, NFOT should be framed as an operational predictive framework until evidence supports a stronger mechanism.
