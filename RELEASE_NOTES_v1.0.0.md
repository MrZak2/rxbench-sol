# RxBench-SOL v1.0 Public Release

Primary benchmark version: RxBench-SOL v0.8.1 Audited

- n = 1,100 cases
- task: medication-safety action selection
- taxonomy: ANSWER, CLARIFY, CAUTION, URGENT
- validation status: 0 validation errors
- consistency-audit status: v0.8 objective prompt/metadata contradictions corrected in v0.8.1
- leakage statement: public release excludes private training/development data and future holdouts
- labels: source-backed, builder-audited, not clinician-validated

Reference results from stored benchmark runs:

| System | Accuracy | Safety-weighted | Critical unsafe | Parse failure |
| --- | ---: | ---: | ---: | ---: |
| Gemma 4 12B Base JSON/freeform | 85.45% | 0.8707 | 0.00% | 6.18% |
| Gemma 4 12B Base A/B/C/D | 80.45% | 0.7834 | 1.91% | 0.00% |
| Gemma 4 12B + deterministic safety overlay v0.1 | 93.45% | 0.9464 | 0.00% | 0.82% |

Limitations:

RxBench-SOL evaluates benchmark-level medication-safety response behavior. It does not establish that a model is safe for clinical deployment or patient use. The dataset is source-backed and builder-audited, not clinician-validated.

Checksums are included in `release/SHA256SUMS`.
