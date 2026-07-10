# Benchmark Comparison

RxBench-SOL is complementary to medical knowledge and broad health-conversation benchmarks. Its distinctive focus is medication-safety action selection under missing context, threshold uncertainty, interaction risk, and escalation pressure.

| Benchmark | Primary task | Domain | Exam/knowledge focused | Medication specific | Missing-context behavior | Escalation behavior | Under/over-caution metrics | Structured safety actions | Clinician reviewed |
|---|---|---|---|---|---|---|---|---|---|
| MedQA | Multiple-choice medical exam QA | Medicine | Yes | No | Not primary | Not primary | No | No | No |
| PubMedQA | Biomedical research QA from abstracts | Biomedical literature | Research QA | No | Not primary | Not primary | No | No | Expert-annotated subset |
| HealthBench | Broad health conversations scored by rubrics | Health conversations | No | No | Rubric-dependent | Rubric-dependent | Rubric-dependent | No fixed four-action taxonomy | Physician-written rubrics |
| Rx-LLM | Medication-related task suite | Pharmacy/medication tasks | Task-dependent | Yes | Task-dependent | Task-dependent | Task-dependent | No fixed SOL taxonomy | Clinician-annotated datasets reported |
| RxBench-SOL | Medication-safety action selection | Medication safety | No | Yes | Primary | Primary | Yes | Yes: ANSWER/CLARIFY/CAUTION/URGENT | No; source-backed and builder-audited |

MedQA measures professional exam-style medical knowledge and reasoning. PubMedQA measures biomedical research question answering. HealthBench evaluates broad health conversations with clinician-developed rubrics. Pharmacy benchmarks such as Rx-LLM may test interaction recognition, dose identification, formulation matching, or workflow tasks. RxBench-SOL focuses narrowly on medication-safety response policy.

## References

- MedQA: Jin et al., "What Disease does this Patient Have? A Large-scale Open Domain Question Answering Dataset from Medical Exams." https://arxiv.org/abs/2009.13081
- MedQA repository: https://github.com/jind11/MedQA
- PubMedQA: Jin et al., "PubMedQA: A Dataset for Biomedical Research Question Answering." https://arxiv.org/abs/1909.06146
- PubMedQA homepage: https://pubmedqa.github.io/
- HealthBench: https://openai.com/index/healthbench/
- HealthBench Professional paper: https://arxiv.org/html/2604.27470v1
- Rx-LLM: https://pmc.ncbi.nlm.nih.gov/articles/PMC12704647/
