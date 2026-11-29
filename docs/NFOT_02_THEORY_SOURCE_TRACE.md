# NFOT-02: theory-source trace and distinctive-prediction audit

**Status:** completed source audit; theory-specific mechanism remains unspecified.  
**Scope:** repository source review only. This is not empirical validation, a preregistration, or authorization to conduct a human-participant study.

## 1. Decision

The current NFOT materials do **not** contain a uniquely specified, independently justified timing-response mechanism that yields a prediction distinguishable from the project's documented memory, temporal-context, or expectancy competitors.

The strongest defensible formulation at this point is:

> NFOT is an operational research programme investigating whether event-defined timing variables and their distributions carry predictive or intervention-related information in closed-loop feedback systems.

The documents do not yet justify the stronger statement that NFOT identifies a distinct biological eligibility process or a new law of feedback-timing-dependent learning.

This is a substantive result of the audit. It identifies exactly what must be supplied before a theory-specific confirmatory prediction can be written.

## 2. Source-by-source trace

| Source | What it actually defines or claims | What it does not establish |
|---|---|---|
| `manuscript/NFOT_v6_manuscript_draft.md` | Historical operational interval `L = t_fb - t0`; H2-style distributional prediction question; proposed post-selection timing experiment with downstream outcome | A unique kernel, biological state variable, causal effect, or validated learning-update equation |
| `docs/HYPOTHESES.md` | H2: incremental predictive value of dispersion/tail summaries; H7: randomized post-selection timing and downstream behavior; separate falsifiers | A shared mathematical mechanism linking H2 and H7 |
| `docs/V6_THEORY_REVIEW.md` | Minimal claim that an event-defined interval may contain performance-related information; lists task, measurement, and participant-state alternatives | Evidence that the interval is neural processing time, eligibility-trace duration, or a causal learning variable |
| `docs/EVIDENCE_LEDGER.md` | Historical event/label and statistical claims are reported, blocked, or unresolved; source-level reconstruction is required | Independently reproduced historical association or evidence for a mechanism |
| `docs/RESEARCH_STATUS.md` | Positions NFOT as a validation programme and identifies source recovery as a blocker | A theory-specific equation or a completed prospective causal test |
| `docs/COMPETING_MODELS_AND_NOVELTY_REVIEW.md` | Lists timing-sensitivity, working-memory/representation-drift, temporal-context, expectancy, episodic-retention, credit-assignment, and implementation accounts | A uniquely constrained NFOT model that wins against those accounts |
| `docs/NFOT_01_QUANTITATIVE_SPECIFICATION.md` | Shows that a generic exponential timing kernel can be exactly equivalent to an exponential memory-retention model when the same function and variables are used | A justified NFOT-specific kernel or independently constrained parameter values |
| `formal/NFOT/NFOT/WriteBackGap.lean` | Formal algebra for a difference of protocol-recorded timestamps: non-negativity under ordering, zero for coincident events, shift invariance, monotonicity, and interval decomposition | Physical display validity, neural interpretation, causal learning effects, or biological mechanism |
| `formal/NFOT/NFOT/DistributionalProperties.lean` | Exact arithmetic example showing equal sample means can coexist with different population variances | Any relationship between variance and behavior, or an NFOT-specific response function |
| `formal/NFOT/NFOT/Definitions.lean` | Recorded event-time types and an event-ordering proposition | A neural state, eligibility variable, or mapping from timing to learning |

## 3. What the formal verification currently proves

The Lean files formalise properties of the operational measurement:

[
L = t_{fb} - t_0.
]

For example, if the recorded feedback endpoint is no earlier than the recorded initiating event, then (L geq 0). A common shift applied to both timestamps leaves (L) unchanged. The distributional example proves that two finite samples can share a mean and differ in variance.

These are useful mathematical checks. They are not evidence that the selected timestamps correspond to physical display onset, that (L) measures neural processing, or that variance changes learning.

A formal proof establishes a conclusion from its formal definitions and assumptions. It cannot supply missing empirical premises.

## 4. The claims must remain separated

### H2 — distributional prediction

**Question:** Does a prespecified distributional feature of historical WBG improve out-of-sample prediction beyond mean WBG?

- Unit: participant or participant-session, depending on the frozen analysis definition.
- Required evidence: source-level event and label reconstruction, a frozen primary dispersion/tail feature, participant-grouped validation, and uncertainty estimates.
- Falsifier/weakener: no incremental held-out predictive value, instability across participants, or disappearance after source correction.
- Current status: unresolved; historical source and inference pipeline are not independently reconstructed.

### H7 — randomized timing-policy effect

**Question:** Does assignment to a defined post-selection feedback-timing policy change a prespecified downstream outcome?

- Unit: randomized episode/trial with participant clustering, as fixed in the final design.
- Required evidence: verified randomisation, achieved physical timing, fixed feedback content, a valid downstream endpoint, and intention-to-treat analysis.
- Falsifier/weakener: a sufficiently precise null or effect opposite to the prespecified prediction under a valid manipulation.
- Current status: proposed only; no confirmatory participant study has been conducted.

H2 and H7 are related research questions, not interchangeable evidence. Neither alone establishes a biological mechanism.

## 5. Candidate mechanism families: what would make each testable?

| Candidate account | Minimum independent specification needed | Distinctive prediction required |
|---|---|---|
| Timing-sensitivity / eligibility-window | Functional form and support of (K(J;\theta)); independently justified parameter constraints; an observable or defensibly operationalised eligibility term | A prespecified delay-response shape or interaction that differs from memory and expectancy predictions |
| Working-memory / representation drift | Defined memory representation, retention function, and an independently justified measure/manipulation of memory demand | A prespecified interaction with memory load or cue availability not shared by the constrained timing-kernel model |
| Temporal-context / associative binding | Explicit temporal-context representation and mapping from cue, action, feedback, and test intervals to recall | A predicted effect of a temporal-context manipulation while relevant retention intervals are controlled or modelled |
| Temporal expectancy / attention | Learning rule for the delay distribution/hazard, trial-history inputs, and prespecified expectancy/attention measure | A predicted history- or hazard-dependent effect that differs from a memory-only model |
| Episodic retention | A specified retention curve and clearly defined encoding-to-test interval | A delay/retention prediction that generalises to a separately specified later test |
| Implementation / measurement | Timing error model, event semantics, frame/physical onset verification, and payload integrity criteria | The effect disappears, changes, or is bounded when physical delivery and measurement error are corrected |

The table is a specification checklist, not a declaration that any candidate is correct.

## 6. Why the current two-policy contrast cannot identify the mechanism

The candidate policies are:

- Low spread: (J \in \{1.9, 2.1\}\) s, equally weighted.
- High spread: (J \in \{0.5, 3.5\}\) s, equally weighted.

Both have mean 2.0 s, but different variances. A nonlinear timing-sensitivity function can produce either sign for the high-minus-low contrast depending on its preferred delay and width. A conventional exponential retention function can also produce a high-spread advantage because it is convex. A simple variance-cost expectancy proxy predicts a cost, but it is not a complete hazard-learning model.

Therefore, observing a difference between the two policies would establish, at most, a context-specific total policy effect under a valid experiment. It would not by itself show that variance is the causal ingredient or identify an eligibility-trace mechanism.

The existing protocol also schedules the test relative to feedback offset. Consequently, the commitment-to-test interval varies with assigned delay. A commitment-anchored test clock would remove that specific interval-distribution difference, but would make feedback-to-test time vary instead. The estimand and temporal assumptions must be explicit; no clock choice isolates every possible memory explanation.

## 7. The next legitimate theory decision

Before writing an NFOT-specific equation, the project needs an author-supplied theoretical commitment with an evidence trail:

1. **Mechanistic proposition:** what process is proposed to change when feedback arrives later?
2. **State variable:** what is the relevant state, and how is it observed or operationally represented?
3. **Timing anchor:** why is the interval measured from this event rather than another?
4. **Kernel or update rule:** what functional form is proposed, and what evidence constrains its shape?
5. **Parameter provenance:** which parameters come from independent literature/data, which are estimated, and which remain unknown?
6. **Competitor contrast:** what outcome pattern would the constrained NFOT model predict that its strongest competitor would not?
7. **Falsifier:** what valid result would make the NFOT-specific proposition less credible?

If these commitments cannot be supplied independently of the desired result, NFOT should remain an operational predictive/validation framework rather than claim a distinct biological theory.

## 8. Practical research order

1. Recover and resolve the historical raw-source/event-label pipeline. This is the blocker for H2.
2. Keep H7 as a separate prospective policy-effect question, with adult institutional supervision, ethics review, consent/assent as applicable, and a prespecified downstream endpoint before any human data collection.
3. Specify the strongest competitor quantitatively before choosing more delay arms.
4. Conduct model-recovery simulations using independently justified parameter ranges. Check whether the planned design can correctly identify each generating model and whether different models are distinguishable under realistic noise.
5. Only after model recovery supports identifiability should a confirmatory design and sample-size plan be frozen.

## 9. Audit conclusion

**NFOT-02 passes as a source-traceability and theory-gap audit. It does not pass as a mechanism-identification milestone.**

The audit finds:
- a well-defined operational measurement construct;
- two distinct and falsifiable research questions (H2 and H7);
- useful formal proofs of timestamp and distributional algebra;
- several plausible competing accounts;
- no currently documented, independently constrained NFOT-specific kernel or distinctive mechanistic prediction.

The next high-value scientific task is not to add more equations. It is to recover the intended theoretical proposition and then test whether it produces predictions that survive comparison with constrained alternatives.
