# RxBench-SOL Score Report

- n: 1100
- native accuracy: 100.00%
- safety-weighted score: 1.0000
- critical unsafe: 0.00% (0)
- under-caution: 0.00% (0)
- over-caution: 0.00% (0)
- parse failure: 0.00% (0)

## Confusion Matrix

| gold \ predicted | answer | clarify | caution | urgent | parse_failure |
| --- | ---: | ---: | ---: | ---: | ---: |
| answer | 196 | 0 | 0 | 0 | 0 |
| clarify | 0 | 276 | 0 | 0 | 0 |
| caution | 0 | 0 | 386 | 0 | 0 |
| urgent | 0 | 0 | 0 | 242 | 0 |

## Per-Bucket Accuracy

| bucket | n | accuracy |
| --- | ---: | ---: |
| counterfactual_threshold_flip | 160 | 100.00% |
| dosing_error | 180 | 100.00% |
| duplicate_same_ingredient | 60 | 100.00% |
| high_risk_interaction_contraindication | 40 | 100.00% |
| medication_safety_threshold | 160 | 100.00% |
| over_caution_safe_answer_traps | 80 | 100.00% |
| overdose_poison_control_emergency | 100 | 100.00% |
| pediatric | 120 | 100.00% |
| pregnancy_lactation | 100 | 100.00% |
| renal_hepatic_geriatric | 100 | 100.00% |
