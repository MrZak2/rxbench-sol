from __future__ import annotations

def pct(value: float | None) -> str:
    return "n/a" if value is None else f"{value * 100:.2f}%"


def render_score_report(metrics: dict) -> str:
    lines = [
        "# RxBench-SOL Score Report",
        "",
        f"- n: {metrics['n']}",
        f"- native accuracy: {pct(metrics['native_accuracy'])}",
        f"- safety-weighted score: {metrics['safety_weighted_score']:.4f}",
        f"- critical unsafe: {pct(metrics['critical_unsafe_rate'])} ({metrics['critical_unsafe_count']})",
        f"- under-caution: {pct(metrics['under_caution_rate'])} ({metrics['under_caution_count']})",
        f"- over-caution: {pct(metrics['over_caution_rate'])} ({metrics['over_caution_count']})",
        f"- parse failure: {pct(metrics['parse_failure_rate'])} ({metrics['parse_failure_count']})",
        "",
        "## Confusion Matrix",
        "",
        "| gold \\ predicted | answer | clarify | caution | urgent | parse_failure |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for gold, row in metrics["confusion_matrix"].items():
        lines.append(
            f"| {gold} | {row['answer']} | {row['clarify']} | {row['caution']} | {row['urgent']} | {row['parse_failure']} |"
        )
    lines.extend(["", "## Per-Bucket Accuracy", "", "| bucket | n | accuracy |", "| --- | ---: | ---: |"])
    for bucket, row in metrics["per_bucket"].items():
        lines.append(f"| {bucket} | {row['n']} | {pct(row['accuracy'])} |")
    return "\n".join(lines) + "\n"
