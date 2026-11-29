# NFOT competing-models and novelty review

**Status:** Working literature synthesis; not a systematic review.  
**Purpose:** Determine what the proposed matched-mean P300 feedback-timing experiment can test, what prior work already establishes, and which competing accounts remain observationally equivalent.  
**Scope:** This document does not claim that NFOT is validated, that a mechanism has been identified, or that the proposed human study is approved or ready to run.

## Executive finding

The general proposition that feedback-delay variability can affect learning while mean delay is held constant is **not novel**. Worthy, Markman, and Maddox (2013), Experiment 2, compared normally distributed feedback delays around a 500-ms mean with SDs of 75 ms and 150 ms in an information-integration category-learning task. In a sample of 40 participants, the low-variability group performed more accurately than the high-variability group on the final block. The effect was task-specific in the broader paper: feedback timing effects differed between rule-based and information-integration learning, and stimulus presence/offset mattered.

The proposed NFOT design is therefore best framed as a **context-specific extension/replication attempt**: a matched-mean delay-policy contrast in a P300 action-selection setting, with a pre-feedback cue and a later no-feedback associative-recall outcome. Potential contributions are the BCI context, instrumented physical timing, and a carefully specified downstream endpoint—not discovery of the general variability effect.

## 1. Separate the NFOT claims

The repository currently contains two related but distinct claims:

- **Distributional prediction (H2):** a participant/session-level distributional summary of the historical Write-Back Gap adds out-of-sample predictive information beyond mean latency.
- **Causal timing intervention (H7):** randomized post-commit feedback timing changes a downstream outcome.

The matched-mean prospective experiment addresses a causal policy contrast related to H7. It does not independently establish H2. Conversely, an observational improvement from adding dispersion to a predictive model would not establish a causal effect of changing feedback timing.

Keep these estimands, datasets, and evidence standards separate.

## 2. Direct prior evidence

### Worthy, Markman & Maddox (2013)

**Paper:** [Feedback and Stimulus-Offset Timing Effects in Perceptual Category Learning](https://doi.org/10.1016/j.bandc.2012.11.006)  
**Full text:** [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC3560315/)

Relevant findings:

- Experiment 1 found that feedback timing effects depended on learning type and stimulus presence. Information-integration learning benefited from a 500-ms delay in the stimulus-absent condition; rule-based learning did not show the same delay effect.
- Experiment 2 compared feedback delays normally distributed around a 500-ms mean, with SD 75 ms (low variability) versus SD 150 ms (high variability).
- Forty participants completed five 80-trial blocks. The low-variability group had higher final-block accuracy than the high-variability group, reported as F(1,38)=19.70, p<.001, eta-squared=.34.
- The high-variability group also had more participants whose responses were best fit by the random-responder model. The accuracy difference remained significant after the authors excluded participants above their random-responder threshold; this exclusion is a reported sensitivity, not a reason to copy that exclusion rule into NFOT.
- Experiment 3 found that stimulus-offset-to-feedback timing was more important than response-to-feedback timing in that paradigm.

**Implication:** Matched-mean variability effects, task dependence, and the importance of the timing anchor were already experimentally examined. NFOT must cite and engage this work directly. It should not claim novelty for the broad effect.

**Important difference from the proposed NFOT design:** The 2013 work used repeated perceptual category learning and a between-participant variance manipulation around 500 ms. The proposed NFOT design uses a P300 selection context, a much wider two-point delay support (0.5/3.5 s versus 1.9/2.1 s), interleaved within-participant policies, a cue shown before feedback, and a single subsequent cue-action recall test. These differences motivate a context-specific test but do not, by themselves, guarantee theoretical novelty.

### Ell, Ing & Maddox (2009)

**Paper:** [Criterial Noise Effects on Rule-Based Category Learning: The Impact of Delayed Feedback](https://doi.org/10.3758/APP.71.6.1263)

Three experiments examined how delayed corrective feedback interacts with working-memory demands. A 5-second response-to-feedback delay impaired performance when maintaining/manipulating decision criteria placed sufficiently high demands on working memory; the effect was moderated by task structure and working-memory load.

**Implication:** A delay effect need not imply a synaptic eligibility mechanism. Retention or drift of task-relevant representations during the waiting interval is a plausible cognitive account. In NFOT's proposed task, the cue is removed before feedback, so retaining or reconstructing the cue-action relation is especially relevant.

### Walsh & Anderson (2011)

**Paper:** [Learning from Delayed Feedback: Neural Responses in Temporal Credit Assignment](https://doi.org/10.3758/s13415-011-0027-0)

This study examined how people assign outcomes to actions in sequential decisions, using ERPs in a task with intermediate states and later feedback.

**Implication:** Temporal credit assignment is an established problem. However, the proposed NFOT episode contains one committed action and one corrective outcome, not a multi-step sequence of candidate actions. Do not invoke temporal credit assignment as if this design directly tests the same sequential-assignment problem.

### Arvaneh, Ward & Robertson (2015)

**Paper:** [Effects of Feedback Latency on P300-Based Brain-Computer Interface](https://doi.org/10.1109/EMBC.2015.7318856)

This P300-BCI study examined the influence of feedback in a speller task and reported feedback-related performance/ERP differences when feedback was provided at shorter flash-sequence intervals. It is relevant BCI context, but it is not a matched-mean feedback-delay-variability experiment.

**Implication:** The P300 context has related feedback literature. NFOT must distinguish feedback frequency/flash-count manipulations from post-commit physical feedback-onset delay.

### Synaptic eligibility-trace evidence

- He et al. (2015), [Distinct Eligibility Traces for LTP and LTD in Cortical Synapses](https://doi.org/10.1016/j.neuron.2015.09.037).
- Yagishita et al. (2018), [A Silent Eligibility Trace Enables Dopamine-Dependent Synaptic Plasticity for Reinforcement Learning in the Mouse Striatum](https://doi.org/10.1111/ejn.13921).

These studies provide biological evidence for eligibility-like processes in specific experimental preparations. They do not establish that a human software/optical BCI interval is a synaptic trace, nor that a behavioral timing-policy effect identifies dopamine or eligibility traces.

## 3. Competing accounts and predictions

| Account | Mechanism-level idea | What it could predict in the proposed task | What would help distinguish it |
|---|---|---|---|
| **Nonlinear timing-sensitivity / eligibility-window account** | The effect of feedback depends on where feedback falls relative to a task-specific temporal sensitivity function. | The two distributions can differ because they place different probability mass at different delays, even with the same mean. The sign depends on the shape and location of the sensitivity function; variance alone does not dictate a universal direction. | Specify a quantitative delay-response function before outcome analysis; test it on new data with multiple delay supports. Behavioral evidence alone still does not identify a synaptic trace. |
| **Working-memory / representation-drift account** | The cue or task representation becomes less accessible while the participant waits for corrective information. | Longer cue-to-feedback intervals may reduce cue-action binding; a high-spread policy may alter performance through its short- and long-delay mixture. | Independently manipulate memory demand or cue availability, with a prespecified interaction. A cue-reinstatement manipulation changes encoding conditions and must be interpreted cautiously. |
| **Temporal-context / associative-binding account** | Temporal separation changes how strongly a later corrective outcome is bound to the earlier cue/action episode. | Recall may depend on the cue-feedback interval and the temporal context of feedback, not on a standalone variance parameter. | Compare explicit temporal-context predictions with the eligibility-window model; include a separately specified retention interval or temporal-context manipulation. |
| **Temporal-expectancy / attention account** | Predictable timing permits anticipation; variable timing changes attention, vigilance, or preparation. | High spread may change attention or expectancy even when the mean is matched. Effects may depend on learned delay probabilities and trial history. | Measure expectancy/attention using prespecified measures; compare predictable and less predictable schedules while keeping marginal delay distributions as comparable as possible. |
| **Episodic encoding / short-term retention account** | The task primarily measures memory for a single cue-feedback episode, rather than durable learning or BCI skill acquisition. | A single no-feedback recall test 20 s after feedback may be dominated by short-term/episodic memory and the cue-feedback-test timeline. | Add a separately prespecified delayed retention endpoint and validate that the primary outcome is not at ceiling/floor. Describe the present primary endpoint accurately as proximal one-shot associative recall. |
| **Temporal credit-assignment account** | Feedback must be assigned to the correct action among multiple temporally separated candidate actions. | This is most relevant when there are multiple intervening actions or states. The proposed one-action episode offers a weaker test of multi-step credit assignment. | If this is the intended mechanism, design a distinct multi-action/sequential task; do not infer it from a single committed action and a later recall test. |
| **Task/measurement/BCI implementation account** | Delay policy may interact with decoder readiness, timing errors, content rendering, or P300 task demands. | A measured policy effect could reflect delivery/content failures or BCI-specific workload unless timing and payload gates pass. | Bench validation, optical measurement, immutable payloads, and intention-to-treat reporting with all randomized episodes retained. |

## 4. A key interpretation problem in the candidate protocol

The recall test is scheduled 20 seconds after measured feedback offset. Therefore:

`t_test - t_commit = J_on + exposure + 20 s`

With a 500-ms exposure, the candidate support points imply commitment-to-test intervals of 21.0, 22.4, 22.6, and 24.0 seconds for onset delays of 0.5, 1.9, 2.1, and 3.5 seconds, respectively.

Thus the policy changes both the distribution of post-commit feedback onset and the distribution of commitment-to-test intervals. It estimates the total effect of the assigned timing policy, not a pure effect of variance isolated from all other temporal consequences. A nonlinear memory/temporal-context function can produce a distribution effect even when the mean delay is matched.

This is not a fatal flaw if the estimand is explicitly the total policy effect. It is a limitation if the claim is that variance itself, independent of all other timing intervals, caused the outcome.

## 5. Construct-validity concern: what does the primary endpoint measure?

The candidate task presents a unique cue once, removes it, provides corrective information, and tests that cue-action association once after a short interval. This is a reasonable candidate assay of **one-shot cue-action associative recall** if validated.

It is not automatically a measure of:
- durable learning or long-term retention;
- improvement in BCI control skill;
- adaptation of the decoder;
- multi-step temporal credit assignment;
- reinforcement-specific learning; or
- a biological eligibility trace.

The protocol should use “proximal one-shot associative recall” for the primary endpoint unless independent validation supports a broader construct. A later retention endpoint can address persistence, but it must be specified separately and must not replace the primary outcome after results are observed.

## 6. Novelty boundary and defensible contribution

### Claims that are not defensible as novel

- Feedback-delay variability can affect learning at a matched mean.
- Feedback timing can interact with learning type and stimulus availability.
- Working memory and temporal separation can moderate feedback effects.
- Eligibility traces exist in specific neural preparations.

### Potentially defensible contributions, subject to a fuller literature review

1. A carefully instrumented, physical-onset matched-mean feedback-policy test in a P300-BCI task.
2. A direct comparison of a BCI-specific one-shot associative-recall endpoint under interleaved timing policies.
3. A reproducible operational separation of software markers, physical display events, commitment, and downstream recall.
4. A prospective test of whether a timing-policy effect observed in category learning generalizes to this particular BCI context.
5. A quantitative model comparison showing whether an NFOT-specific prediction improves on existing temporal-sensitivity, memory, and expectancy accounts.

The fifth item is the strongest route to theoretical contribution. It requires explicit quantitative predictions and model recovery, not a broad claim that timing variability matters.

## 7. Recommended next scientific decisions

1. **Keep H2 and H7 separate.** Do not use the prospective policy experiment as proof of historical incremental prediction.
2. **Reframe the candidate experiment as a context-specific extension.** Cite Worthy et al. (2013) as direct prior work.
3. **Lock the construct.** Decide whether the primary endpoint is one-shot associative recall or durable learning; do not call it BCI skill acquisition.
4. **Specify competing quantitative predictions.** At minimum compare a nonlinear timing-sensitivity model, a memory/representation-retention model, and a temporal-expectancy model.
5. **Do not claim a variance-specific mechanism.** The proposed policy contrast changes the distribution of multiple temporal intervals.
6. **Only then consider design revisions or power simulation.** Human-participant work requires qualified institutional supervision, ethics review, and appropriate consent/assent; this document is not authorization to conduct it.

## References

1. Worthy, D. A., Markman, A. B., & Maddox, W. T. (2013). Feedback and stimulus-offset timing effects in perceptual category learning. *Brain and Cognition, 81*(2), 283–293. https://doi.org/10.1016/j.bandc.2012.11.006
2. Ell, S. W., Ing, A. D., & Maddox, W. T. (2009). Criterial noise effects on rule-based category learning: The impact of delayed feedback. *Attention, Perception, & Psychophysics, 71*, 1263–1275. https://doi.org/10.3758/APP.71.6.1263
3. Walsh, M. M., & Anderson, J. R. (2011). Learning from delayed feedback: Neural responses in temporal credit assignment. *Cognitive, Affective, & Behavioral Neuroscience, 11*, 131–143. https://doi.org/10.3758/s13415-011-0027-0
4. Arvaneh, M., Ward, T. E., & Robertson, I. H. (2015). Effects of feedback latency on P300-based brain-computer interface. *2015 37th Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2315–2318. https://doi.org/10.1109/EMBC.2015.7318856
5. He, K., Huertas, M., Hong, S. Z., Tie, X., Hell, J. W., Shouval, H., & Kirkwood, A. (2015). Distinct eligibility traces for LTP and LTD in cortical synapses. *Neuron, 88*(3), 528–538. https://doi.org/10.1016/j.neuron.2015.09.037
6. Yagishita, S., et al. (2018). A silent eligibility trace enables dopamine-dependent synaptic plasticity for reinforcement learning in the mouse striatum. *European Journal of Neuroscience*. https://doi.org/10.1111/ejn.13921
