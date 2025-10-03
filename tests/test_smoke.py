import subprocess
import sys

def test_cli_help():
    result = subprocess.run([sys.executable, "-m", "src.squire.cli", "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "Squire Optimizer" in result.stdout

def test_diagnose_bridge():
    from src.squire.cli import main
    assert main(["diagnose", "--quick"]) == 0
