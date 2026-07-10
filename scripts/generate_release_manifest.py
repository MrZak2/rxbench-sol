from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
files = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)
(ROOT / "release_manifest.json").write_text(json.dumps({"files": files}, indent=2) + "\n", encoding="utf-8")
print(f"[OK] wrote release_manifest.json with {len(files)} files")
