from pathlib import Path

def test_release_files_exist():
    for path in [
        "README.md",
        "LICENSE",
        "DATA_LICENSE",
        "data/rxbench_sol_v0_8_1_audited/SHA256SUMS",
        "release/rxbench_sol_v0_8_1_audited.zip",
    ]:
        assert Path(path).exists()
