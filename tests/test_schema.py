from rxbench_sol.io import load_jsonl

def test_primary_case_count():
    rows = load_jsonl("data/rxbench_sol_v0_8_1_audited/cases.jsonl")
    assert len(rows) == 1100
    assert len({row["case_id"] for row in rows}) == 1100
