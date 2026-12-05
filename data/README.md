# Data directory

This directory separates historical derived data from prototype-generated trial data.

## Contents

- `historical_bigp3bci/` — pooled historical trial table retained from the previous `StimulusAnalysis(final)` directory. Preserve its provenance and do not treat it as raw EDF data.
- `prototype/` — trial-level CSV output associated with the interactive timing prototype.

Two source-export CSV placeholders were removed because each contained only a blank line and no tabular data. If valid source exports are recovered, add them with their provenance and schema documented.

## Data-handling rules

1. Never overwrite original source data with cleaned or transformed data.
2. Record dataset source/version, checksums where practical, event semantics, timestamp units, inclusion criteria, and transformation steps.
3. Keep derived data clearly labelled as derived.
4. Do not commit identifiable or sensitive participant information.
5. Do not claim source-level reproducibility from a derived table alone.
6. Treat prototype task data separately from historical BCI data; the prototype does not reproduce the historical analysis.
