# NFOT feedback-delay identifiability audit

Run against the historical derived trial table:

```bash
python analysis/identifiability_audit.py "data/historical_bigp3bci/pooled_trials_full (1).csv" --output results/identifiability_audit.json
pytest tests/test_identifiability_audit.py
```

This analysis tests whether the historical feedback-delay variable (`L_s`) can
be statistically separated from `n_flashes`. It checks the affine relation
and the rank of the two-predictor design both globally and after
within-participant centring.

A perfect alias means the historical table cannot estimate separate
coefficients for delay and flash count. It does **not** show that feedback
timing has no effect. It means the dataset does not contain the independent
variation needed to distinguish the two explanations.

The input table is derived data. This audit does not validate the original
event markers, reconstruct EEG, establish causality, or test a neural
mechanism.
