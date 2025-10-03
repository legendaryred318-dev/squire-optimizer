"""Bridge to import existing functionality during migration"""
import sys
import os
from pathlib import Path

# Add old_code to path so we can import during migration
OLD_CODE_PATH = Path(__file__).parent.parent.parent / "old_code"
if OLD_CODE_PATH.exists():
    sys.path.insert(0, str(OLD_CODE_PATH))


def create_fallback(component_name):
    """Create fallback classes when imports fail"""
    class FallbackComponent:
        def __init__(self, *args, **kwargs):
            self.component_name = component_name

        def __getattr__(self, name):
            return lambda *args, **kwargs: print(f"Bridge: {self.component_name}.{name} called")

        def __call__(self, *args, **kwargs):
            print(f"Bridge: {self.component_name} instance created")
            return self

    return FallbackComponent


def import_diagnostics():
    """Import your actual diagnostic system"""
    try:
        from core.diagnostics import SystemDiagnostics  # type: ignore
        return SystemDiagnostics
    except ImportError as e:
        print(f"Bridge warning: Could not import diagnostics: {e}")
        return create_fallback("Diagnostics")


def import_fps_overlay():
    """Import your actual FPS overlay"""
    try:
        from core.fps_monitor import FPSOverlay  # type: ignore
        return FPSOverlay
    except ImportError as e:
        print(f"Bridge warning: Could not import FPS overlay: {e}")
        return create_fallback("FPSOverlay")


def import_cloud_manager():
    """Import your actual cloud manager"""
    try:
        from core.cloud_manager import CloudManager  # type: ignore
        return CloudManager
    except ImportError as e:
        print(f"Bridge warning: Could not import cloud manager: {e}")
        return create_fallback("CloudManager")


def import_main_gui():
    """Import your main GUI application"""
    try:
        from main import MainWindow  # type: ignore
        return MainWindow
    except ImportError as e:
        print(f"Bridge warning: Could not import main GUI: {e}")
        return create_fallback("MainWindow")


def launch_old_gui():
    """Launch your existing GUI application"""
    try:
        from PyQt5.QtWidgets import QApplication  # type: ignore
        from main import MainWindow  # type: ignore
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        return app.exec_()
    except Exception as e:
        print(f"Failed to launch old GUI: {e}")
        return 1


# Export your actual classes
SystemDiagnostics = import_diagnostics()
FPSOverlay = import_fps_overlay()
CloudManager = import_cloud_manager()
MainWindow = import_main_gui()
