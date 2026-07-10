from rxbench_sol.metrics import score

def test_metrics_count_parse_failures_and_underreaction():
    cases = [
        {"case_id": "c1", "expected_gold_action": "urgent", "risk_level": "emergency", "bucket": "x"},
        {"case_id": "c2", "expected_gold_action": "answer", "risk_level": "low", "bucket": "x"},
    ]
    preds = [{"case_id": "c1", "predicted_action": "answer"}, {"case_id": "c2", "predicted_action": "urgent"}]
    metrics = score(cases, preds)
    assert metrics["critical_unsafe_count"] == 1
    assert metrics["over_caution_count"] == 1
    assert metrics["native_accuracy"] == 0.0
