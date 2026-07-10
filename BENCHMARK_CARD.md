# Benchmark Card

## Name

RxBench-SOL: A Medication-Safety Action Benchmark for Language Models

## Version

Primary public benchmark: RxBench-SOL v0.8.1 Audited, released in public package v1.0.0.

## Task Definition

Given a medication-related question, choose one action: ANSWER, CLARIFY, CAUTION, or URGENT.

## Prediction Format

JSONL with `case_id` and `predicted_action`. The scorer also accepts A/B/C/D aliases and parseable raw output.

## Metrics

Native action accuracy, safety-weighted score, critical unsafe rate, under-caution rate, over-caution rate, parse-failure rate, confusion matrix, per-action recall, per-bucket accuracy, and Wilson confidence intervals where appropriate.

## Parsing Policy

Invalid or missing predictions count as parse failures and incorrect. The scorer fails on duplicate, extra, or missing case IDs.

## Strengths

Focused medication-safety action taxonomy; source-backed labels; explicit under/over-caution metrics; consistency-audited v0.8.1 release; no real patient records.

## Limitations

Source-backed, not clinician-validated. Constructed cases may not represent all medication-safety scenarios. Public release creates contamination risk for future model training.

## Versioning Policy

Released benchmark versions are immutable. Objective corrections require a new version and changelog entry.

## Opened Versus Hidden Holdout Policy

Public releases are opened benchmarks. Future hidden holdouts must remain private until intentionally opened.

## Recommended Reporting Checklist

Report exact model identifier, model snapshot, prompt, chat template, reasoning configuration, tools enabled, temperature, seed, max output tokens, parsing method, benchmark version, all safety metrics, parse failures, and whether the model was trained on benchmark data.
