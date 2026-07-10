from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

commands = [
    [sys.executable, "-m", "rxbench_sol.validate", "data/rxbench_sol_v0_8_1_audited/cases.jsonl", "--source-manifest-csv", "data/rxbench_sol_v0_8_1_audited/source_manifest.csv", "--summary-json", "validation_summary.json"],
    [sys.executable, "scripts/verify_checksums.py"],
    [sys.executable, "-m", "pytest", "-q"],
]
for cmd in commands:
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)
