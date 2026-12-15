from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "projects" / "madi_verse_start.py"


def test_introductory_program_runs_and_prints_expected_sections() -> None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "Welcome to MADIverse" in result.stdout
    assert "Global Healthcare and Deep Research" in result.stdout
    assert "Artificial Intelligence" in result.stdout
    assert "Quantum Computing" in result.stdout
    assert "MADIverse Project Started!" in result.stdout
