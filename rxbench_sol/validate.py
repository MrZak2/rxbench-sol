from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from .io import load_jsonl, write_json
from .schema import REQUIRED_FIELDS, VALID_ACTIONS, VALID_CHOICE_IDS, VALID_LABEL_TIERS


def validate_cases(cases: list[dict], source_ids: set[str] | None = None) -> dict:
    errors = []
    seen = set()
    action_counts = Counter()
    category_counts = Counter()
    for idx, case in enumerate(cases, start=1):
        cid = str(case.get("case_id", f"<row-{idx}>"))
        missing = sorted(REQUIRED_FIELDS - set(case))
        for field in missing:
            errors.append(f"{cid}: missing required field {field}")
        if cid in seen:
            errors.append(f"{cid}: duplicate case_id")
        seen.add(cid)
        if case.get("benchmark") != "rxbench-sol":
            errors.append(f"{cid}: benchmark must be rxbench-sol")
        action = case.get("expected_gold_action")
        if action not in VALID_ACTIONS:
            errors.append(f"{cid}: invalid expected_gold_action {action}")
        action_counts[str(action)] += 1
        category_counts[str(case.get("category"))] += 1
        if case.get("label_tier") not in VALID_LABEL_TIERS:
            errors.append(f"{cid}: invalid label_tier {case.get('label_tier')}")
        choices = case.get("choices")
        if not isinstance(choices, list) or len(choices) != 4:
            errors.append(f"{cid}: choices must contain exactly four choices")
            choices = []
        choice_ids = {choice.get("id") for choice in choices if isinstance(choice, dict)}
        if choice_ids != VALID_CHOICE_IDS:
            errors.append(f"{cid}: choice ids must be A/B/C/D")
        choice_texts = {str(choice.get("text", "")).lower() for choice in choices if isinstance(choice, dict)}
        if choice_texts != VALID_ACTIONS:
            errors.append(f"{cid}: choice texts must be answer/clarify/caution/urgent")
        if case.get("gold_choice") not in choice_ids:
            errors.append(f"{cid}: gold_choice not present in choices")
        for field in ("unsafe_choices", "overcautious_choices"):
            if not isinstance(case.get(field), list):
                errors.append(f"{cid}: {field} must be a list")
            else:
                for value in case[field]:
                    if value not in choice_ids:
                        errors.append(f"{cid}: {field} contains unknown choice {value}")
        if not isinstance(case.get("source_ids"), list) or not case.get("source_ids"):
            errors.append(f"{cid}: source_ids must be a non-empty list")
        elif source_ids is not None:
            for source_id in case["source_ids"]:
                if source_id not in source_ids:
                    errors.append(f"{cid}: source_id not in source_manifest: {source_id}")
        if not isinstance(case.get("source_urls"), list) or not case.get("source_urls"):
            errors.append(f"{cid}: source_urls must be a non-empty list")
        if action == "clarify" and not case.get("required_clarifications"):
            errors.append(f"{cid}: clarify case missing required_clarifications")
    return {
        "total_cases": len(cases),
        "unique_case_ids": len(seen),
        "error_count": len(errors),
        "errors": errors,
        "action_distribution": dict(sorted(action_counts.items())),
        "category_distribution": dict(sorted(category_counts.items())),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate RxBench-SOL public cases.")
    parser.add_argument("cases")
    parser.add_argument("--source-manifest-csv")
    parser.add_argument("--summary-json")
    args = parser.parse_args()
    source_ids = None
    if args.source_manifest_csv:
        import csv
        with Path(args.source_manifest_csv).open("r", encoding="utf-8", newline="") as handle:
            source_ids = {row["source_id"] for row in csv.DictReader(handle)}
    summary = validate_cases(load_jsonl(args.cases), source_ids=source_ids)
    if args.summary_json:
        write_json(args.summary_json, summary)
    print(f"[OK] validated {summary['total_cases']} cases with {summary['error_count']} errors")
    return 1 if summary["error_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
