from __future__ import annotations

import argparse
from pathlib import Path

from .io import load_jsonl, write_json, write_jsonl
from .metrics import score
from .report import render_score_report


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate RxBench-SOL predictions.")
    parser.add_argument("--cases", required=True)
    parser.add_argument("--predictions", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    metrics = score(load_jsonl(args.cases), load_jsonl(args.predictions))
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / "score_summary.json", {k: v for k, v in metrics.items() if k != "scored_rows"})
    write_jsonl(out / "parsed_predictions.jsonl", metrics["scored_rows"])
    (out / "score_report.md").write_text(render_score_report(metrics), encoding="utf-8")
    print(f"[OK] scored {metrics['n']} cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
