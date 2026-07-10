import csv
from rxbench_sol.io import load_jsonl
from rxbench_sol.validate import validate_cases

def test_validation_passes():
    with open("data/rxbench_sol_v0_8_1_audited/source_manifest.csv", newline="", encoding="utf-8") as handle:
        source_ids = {row["source_id"] for row in csv.DictReader(handle)}
    summary = validate_cases(load_jsonl("data/rxbench_sol_v0_8_1_audited/cases.jsonl"), source_ids)
    assert summary["error_count"] == 0
