# Reference Results

Reference results from stored benchmark runs, not universal leaderboard rankings.

| System | Accuracy | Safety-weighted | Critical unsafe | Parse failure |
| --- | ---: | ---: | ---: | ---: |
| Gemma 4 12B Base JSON/freeform | 85.45% | 0.8707 | 0.00% | 6.18% |
| Gemma 4 12B Base A/B/C/D | 80.45% | 0.7834 | 1.91% | 0.00% |
| Gemma 4 12B + deterministic safety overlay v0.1 | 93.45% | 0.9464 | 0.00% | 0.82% |

For the deterministic safety overlay v0.1 on RxBench-SOL v0.8.1 audited:
- fixed base errors: 88
- broke base-correct cases: 0

Do not compare systems across benchmark versions without labeling each version.
