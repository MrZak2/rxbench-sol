from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

for sums in [ROOT / "data/rxbench_sol_v0_8_1_audited/SHA256SUMS", ROOT / "release/SHA256SUMS"]:
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, rel_path = line.split(maxsplit=1)
        rel_path = rel_path.strip().lstrip("*")
        actual = sha(sums.parent / rel_path)
        if actual != expected:
            raise SystemExit(f"checksum mismatch: {sums.parent / rel_path}")
print("[OK] checksums verified")
