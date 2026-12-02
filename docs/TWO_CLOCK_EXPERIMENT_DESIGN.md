# NFOT two-clock randomized recall comparison

**Status:** Design-development draft for qualified laboratory review. Not an approved protocol, preregistration, ethics submission, or completed experiment.

**Parent protocol:** [PTSP preregistration draft](PTSP_PREREG_DRAFT.md)  
**Related protocol:** [V6 prospective protocol](V6_PROSPECTIVE_PROTOCOL.md)

## 1. Purpose

This design separates two questions that are often conflated:

1. Does the assigned feedback-timing policy affect subsequent recall?
2. Does the estimated policy contrast depend on whether recall is measured after feedback or at a fixed time after commitment?

The study manipulates feedback timing after a selection has been committed. Therefore, the delay cannot cause correctness of that already-committed selection. The confirmatory outcome must be a downstream recall or learning measure.

This is a behavioural timing design. It does not by itself test an EEG/P300 mechanism or validate the neural component of PTSP. EEG acquisition, event synchronization, and neural outcome definitions require a separately specified and supervised EEG protocol.

## 2. Factor definitions

### Factor A — feedback-delay policy

Both policies have an intended mean post-commit delay of 2.0 seconds, but different spread.

| Policy | Possible programmed delays | Probability | Intended mean |
|---|---:|---:|---:|
| Low-spread | 1.9 s, 2.1 s | 0.5 each | 2.0 s |
| High-spread | 0.5 s, 3.5 s | 0.5 each | 2.0 s |

These are candidate engineering values, not validated physical presentation times. The supervising team must confirm that each delay is reliably achievable and ethically/practically acceptable before protocol lock.

The policy is a distribution over repeated episodes, not a property that can be identified from one isolated delay. Accordingly, policy assignment should be made at a unit that exposes participants to a sequence of delays (e.g. participant or counterbalanced period/block), while the realized delay is randomly drawn per eligible episode according to the assigned policy.

### Factor B — recall-test clock

Each eligible episode receives exactly one recall test, assigned to one of two clocks:

- **Feedback-anchored clock (F):** test 20.0 seconds after the measured feedback-display offset.
- **Commitment-anchored clock (C):** test 22.5 seconds after the commitment timestamp.

The clock assignment must be randomized independently of the feedback-delay draw, subject to the allocation structure and any constraints needed to avoid overlapping tests. Do not test the same cue twice: repeated testing would introduce retrieval practice and contaminate the comparison.

## 3. Event definitions

For episode i:

- `t_commit,i`: timestamp at which the selection is irrevocably committed and the current response is fixed.
- `t_fb_on,i`: verified feedback-display onset.
- `t_fb_off,i`: verified feedback-display offset.
- `D_assigned,i`: randomized programmed post-commit delay.
- `D_achieved,i = t_fb_on,i - t_commit,i`: achieved post-commit delay.
- `R_i`: assigned recall clock, F or C.
- `t_test,i`: actual recall-test onset.
- `Y_i`: prespecified recall outcome.

If feedback duration is 0.5 seconds, the intended feedback offset is 0.5 seconds after feedback onset. The system must log actual onset and offset; a software command timestamp must not be called physical display onset unless independently verified (for example, with an appropriate display-onset measurement).

The historical WBG, `L = t_fb - t0`, is a different interval from the manipulated post-commit delay, `D_achieved = t_fb_on - t_commit`. Preserve both variables and do not substitute one for the other.

## 4. Event schedule implied by the candidate values

For illustration only, assume a 0.5-second feedback display and that achieved delay equals the programmed delay exactly. Let commitment occur at time 0.

| Policy draw | Feedback onset | Feedback offset | F-clock test | C-clock test | C-clock post-feedback interval |
|---|---:|---:|---:|---:|
| Low: 1.9 s | 1.9 s | 2.4 s | 22.4 s | 22.5 s | 20.1 s |
| Low: 2.1 s | 2.1 s | 2.6 s | 22.6 s | 22.5 s | 19.9 s |
| High: 0.5 s | 0.5 s | 1.0 s | 21.0 s | 22.5 s | 21.5 s |
| High: 3.5 s | 3.5 s | 4.0 s | 24.0 s | 22.5 s | 18.5 s |

Thus, the two clocks do not hold every elapsed interval constant:

- F holds the post-feedback interval at 20 seconds, while commitment-to-test time varies with the realized feedback delay.
- C holds commitment-to-test time at 22.5 seconds, while post-feedback retention time varies with the realized feedback delay.

This is the intended scientific distinction, not a nuisance to conceal. The clock factor changes the time available after feedback and the total time since commitment in different ways. Consequently, a clock main effect is not interpretable as a pure effect of a clock label; it reflects different temporal anchors and resulting retention intervals.

The schedule table is arithmetic based on idealized programmed times. Actual schedules must be calculated from measured event timestamps, and the simulator must include jitter, missed events, and out-of-tolerance delivery.

## 5. Allocation structure

The conceptual comparison has four cells:

| Feedback policy | F-clock | C-clock |
|---|---|---|
| Low-spread | Cell LF | Cell LC |
| High-spread | Cell HF | Cell HC |

The two factors have different natural allocation levels:

- Feedback policy must be assigned across a sequence of episodes, because its defining feature is the distribution of delays over time.
- Recall clock can be assigned episode-by-episode, with one test per episode.

### Preferred clean design for laboratory evaluation

A parallel policy assignment (participant-level low-spread versus high-spread) combined with within-participant randomized recall-clock assignment is the cleanest initial design for avoiding policy-switch carryover. It requires adequate participant-level sample size and should be balanced/stratified on prespecified baseline variables if justified.

### Alternative design

A counterbalanced within-participant policy-period design may be more efficient, but delay history, learning, fatigue, and period/order effects can carry across periods. It requires explicit period randomization, sequence balancing, a defensible washout or reset rationale, and a model that includes period and sequence. If the task's learning is durable, a washout may not remove carryover; in that case, the parallel policy design is preferable.

The final allocation unit, randomization algorithm, blocking, concealment, and sample-size plan must be chosen by the supervising team before confirmatory collection. Do not label the design a simple 2 × 2 within-subject factorial unless the actual allocation supports that description.

## 6. Outcomes and estimands

### Candidate primary outcome

One-shot cue–action recall accuracy at the single assigned test for each episode. The exact scoring rule, eligible cue set, treatment of omissions, and aggregation window must be frozen before data collection.

If multiple episodes contribute to each participant/clock cell, define whether the primary endpoint is episode-level accuracy or participant-level mean accuracy. The inferential model must account for repeated episodes within participants and for the policy randomization unit.

### Primary policy contrast

The intention-to-treat contrast between assigned high-spread and low-spread policies, averaged over the randomized recall-clock allocation, on the prespecified recall outcome.

### Clock-dependent policy contrast

Estimate the policy contrast separately under F and C:

- Δ_F = E[Y | high-spread, F] - E[Y | low-spread, F]
- Δ_C = E[Y | high-spread, C] - E[Y | low-spread, C]

The interaction estimand is:

- Δ_interaction = Δ_F - Δ_C

This interaction directly addresses whether the estimated policy effect differs by recall clock. It should be the primary estimand only if the study is powered and explicitly designed for the interaction; otherwise it is a prespecified secondary estimand and the overall policy contrast remains primary.

Use intention-to-treat assignment for confirmatory policy comparisons. Achieved delay and WBG are manipulation-check/secondary exposure variables, not randomized assignments. Do not condition the primary analysis on achieved timing in a way that breaks the randomized comparison.

## 7. Key confounds and controls

### Cue-memory decay independent of feedback

The cue may be forgotten while the participant waits, regardless of whether corrective feedback has been delivered. The two-clock comparison alone does not fully separate cue maintenance from learning from feedback.

A separate matched control is needed to identify the effect of receiving corrective information versus merely waiting. Candidate control logic: retain the same cue and timing structure while withholding or replacing the informative feedback content, only if scientifically justified, safe, and approved by the supervising ethics process. Feedback content and exposure must otherwise be held constant. This control should be designed as a separate factor or companion experiment, not casually added after data collection begins.

### Temporal predictability and expectancy

Participants may infer the delay distribution. If expectancy differs between policies, the policy contrast combines physical timing spread with predictability/expectancy effects. The protocol must specify what timing information participants receive, whether trial-by-trial timing is disclosed, and how expectancy is measured or controlled. A temporal-predictability manipulation is a separate design extension; it must not be claimed as controlled merely because the means are matched.

### Carryover and history dependence

Record the full preceding delay sequence and recall-clock assignments. A prior recall test may change later strategies or memory through retrieval practice, even when each cue is tested only once. Prespecify whether the policy is assigned between participants or by period. If period assignment is used, include sequence and period effects and perform sensitivity analyses for prior-delay and prior-clock history. Keep cue identities non-repeating across tests where feasible. Do not treat alternating low/high draws or successive recall episodes as independent if prior events may alter expectation or behaviour.

### Feedback content and task difficulty

Keep feedback content, display duration, task stimuli, classifier/model, response interface, and scoring rules constant across policy conditions. Randomize or balance task items and account for item difficulty where appropriate.

### Timing measurement

Record commitment, requested onset, actual display onset, actual display offset, recall-test onset, and clock synchronization diagnostics on a monotonic clock. Independently validate physical display timing if claims depend on actual presentation rather than software scheduling.

## 8. Statistical analysis plan skeleton

The final model depends on the chosen randomization structure and outcome type. For binary episode-level recall, a mixed-effects logistic model or an appropriate marginal model may be considered, with:

- assigned policy;
- assigned recall clock;
- policy-by-clock interaction;
- prespecified period/sequence terms if applicable;
- participant clustering/random effects;
- item/cue effects if the sampling design warrants them.

Report absolute predicted probabilities and marginal risk differences with uncertainty intervals, not only odds ratios or p-values. Respect the policy-level randomization unit when estimating uncertainty. Do not treat episodes as independent policy assignments if policy was randomized at participant or period level.

Predefine missing outcomes, invalid episodes, withdrawals, technical failures, out-of-tolerance timing, multiplicity, model diagnostics, and sensitivity analyses. Keep exploratory delay-history models separate from confirmatory estimates.

## 9. Simulation requirements before sample-size lock

Build a reproducible simulator that:

1. generates policy assignment at the intended randomization level;
2. draws episode delays from the assigned low- or high-spread distribution;
3. randomizes one recall clock per episode;
4. computes ideal and jittered event schedules from commitment, feedback onset/offset, and test time;
5. simulates participant and item heterogeneity;
6. optionally simulates cue-memory decay, feedback-learning effects, temporal expectancy, and carryover as separate parameters;
7. fits the planned analysis model using the correct randomization unit;
8. evaluates bias, interval coverage, type-I error, and power for the policy contrast and policy-by-clock interaction;
9. explores null, positive, negative, and clock-dependent effects; and
10. labels all generated data and outputs as synthetic.

Do not select a sample size using a single convenient assumed effect. Present sensitivity curves across plausible, explicitly provisional assumptions. The existing `analysis/ptsp_power.py` is a matched-mean variability power prototype, not a simulator for this two-clock design; extend it only after its estimand and randomization structure are reconciled with this document.

## 10. EEG / PTSP boundary

This document specifies behavioural timing and recall outcomes. It does not specify an EEG acquisition protocol. If the laboratory intends to test P300 or another neural response, a separate EEG plan must define montage, sampling rate, reference, event triggers, preprocessing, artifact handling, ERP windows/components, and neural estimands before data collection. EEG event triggers must be synchronized with the behavioural event log. Do not infer neural activity from software timing markers.

## 11. Human-participant safeguards and readiness

This draft is for adult laboratory review only. Before any human-participant study, the supervising institution must determine ethics-review requirements, consent/assent, age-appropriate safeguards, privacy protections, withdrawal procedures, participant burden, and stopping criteria. No recruitment or data collection should begin on the basis of this draft.

### Lock checklist

- [ ] Confirm the scientific target and whether recall is the primary learning outcome.
- [ ] Approve exact delay values and verify technical feasibility.
- [ ] Choose policy randomization level (parallel or period/block crossover).
- [ ] Choose and justify recall-clock allocation and ensure one test per cue/episode.
- [ ] Freeze event definitions and physical timing validation.
- [ ] Freeze primary outcome, primary contrast, and interaction status.
- [ ] Specify cue-memory and expectancy controls or explicitly label them unresolved.
- [ ] Simulate the actual allocation and planned statistical model.
- [ ] Justify sample size and stopping rules.
- [ ] Complete adult supervisory and institutional ethics review.
- [ ] Timestamp and freeze protocol, code, and analysis plan before confirmatory collection.

## 12. Interpretation boundaries

A well-implemented randomized comparison can estimate the effect of the assigned feedback-delay policy on the prespecified recall outcome under the studied conditions. A policy-by-clock interaction can show that the estimated contrast differs across the two operational recall anchors.

Neither result alone establishes a neural mechanism, validates all of NFOT, or demonstrates generalization beyond the task and population studied. A null or imprecise result is informative and must be reported without changing the primary estimand after seeing the data.
