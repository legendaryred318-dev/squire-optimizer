#!/usr/bin/env python3
"""Main entry point - smart migration bridge"""
import sys
import os


def should_use_cli():
    """Determine if we should use new CLI or old GUI"""
    # Use CLI if command line arguments are provided
    if len(sys.argv) > 1:
        first_arg = sys.argv[1]
        if not first_arg.endswith('.py') and first_arg not in ['--help', '-h']:
            return True
    return False


def main():
    print("Squire Optimizer - Migration Bridge")

    # Ensure src is importable
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

    if should_use_cli():
        print("Using new CLI system...")
        try:
            from squire.cli import main as cli_main  # type: ignore
            return cli_main(sys.argv[1:])
        except Exception as e:
            print(f"CLI system not ready: {e}")
            print("Falling back to GUI...")

    # Fall back to original GUI in old_code
    print("Launching legacy GUI...")
    try:
        from PyQt5.QtWidgets import QApplication  # type: ignore
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'old_code'))
        from main import MainWindow  # type: ignore

        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        return app.exec_()
    except Exception as e:
        print(f"Failed to launch GUI: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())