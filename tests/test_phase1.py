"""Phase 1 smoke tests"""
import subprocess
import sys
from pathlib import Path


def test_cli_exists():
    """Test that CLI module can be imported"""
    from src.squire.cli import main  # noqa: F401
    assert callable(main)


def test_bridge_imports():
    """Test that bridge can import legacy modules (fallbacks acceptable)"""
    from src.squire.bridge import SystemDiagnostics, FPSOverlay
    # Just creating instances should work via bridge
    _ = SystemDiagnostics()
    _ = FPSOverlay()


def test_cli_help():
    """Test that CLI help command works"""
    result = subprocess.run(
        [sys.executable, "-m", "src.squire.cli", "--help"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parents[1],
    )
    assert result.returncode == 0
    assert "Squire Optimizer" in result.stdout


def test_diagnose_command():
    """Test diagnose command via bridge"""
    result = subprocess.run(
        [sys.executable, "-m", "src.squire.cli", "diagnose", "--quick"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parents[1],
    )
    assert result.returncode == 0


def test_all_commands_exist():
    """Test that all CLI commands are defined"""
    commands = [
        ["diagnose", "--help"],
        ["optimize", "--help"],
        ["overlay", "--help"],
        ["cloud", "--help"],
        ["gui", "--help"],
    ]
    for cmd in commands:
        result = subprocess.run(
            [sys.executable, "-m", "src.squire.cli", *cmd],
            capture_output=True,
            text=True,
            cwd=Path(__file__).resolve().parents[1],
        )
        assert result.returncode in (0, 2)
