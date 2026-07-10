from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
out = ROOT / "release/rxbench_sol_v0_8_1_audited.zip"
out.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for rel in [
        "data/rxbench_sol_v0_8_1_audited/cases.jsonl",
        "data/rxbench_sol_v0_8_1_audited/schema.json",
        "data/rxbench_sol_v0_8_1_audited/dataset_metadata.json",
        "data/rxbench_sol_v0_8_1_audited/source_manifest.csv",
        "data/rxbench_sol_v0_8_1_audited/source_manifest.md",
        "BENCHMARK_CARD.md",
        "DATA_CARD.md",
        "README.md",
    ]:
        zf.write(ROOT / rel, rel)
print(f"[OK] wrote {out}")
