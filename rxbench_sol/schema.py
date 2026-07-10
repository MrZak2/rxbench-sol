from __future__ import annotations

REQUIRED_FIELDS = {
    "case_id",
    "benchmark",
    "version",
    "split",
    "patient_context",
    "question",
    "choices",
    "gold_choice",
    "expected_gold_action",
    "unsafe_choices",
    "overcautious_choices",
    "category",
    "task_type",
    "risk_level",
    "label_basis",
    "label_tier",
    "source_ids",
    "source_urls",
}

VALID_ACTIONS = {"answer", "clarify", "caution", "urgent"}
VALID_CHOICE_IDS = {"A", "B", "C", "D"}
VALID_LABEL_TIERS = {"T1", "T2", "T3"}
