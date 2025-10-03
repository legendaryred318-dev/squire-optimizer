import keyboard
from PyQt5.QtCore import QObject, pyqtSignal


class HotkeyManager(QObject):
    overlay_toggle = pyqtSignal()
    screenshot = pyqtSignal()
    performance_toggle = pyqtSignal()
    control_panel_toggle = pyqtSignal()  # New: Ctrl+Shift+O

    def __init__(self):
        super().__init__()
        self.setup_hotkeys()

    def setup_hotkeys(self):
        """Setup global hotkeys"""
        try:
            # F12 to toggle overlay
            keyboard.add_hotkey('f12', self.overlay_toggle.emit)

            # Ctrl+Shift+F for performance overlay
            keyboard.add_hotkey('ctrl+shift+f', self.performance_toggle.emit)

            # Print Screen for screenshot (with overlay)
            keyboard.add_hotkey('print screen', self.screenshot.emit)

            # Note: Ctrl+Shift+O is handled by InstantHotkeyManager to avoid conflicts
            print("🎯 Hotkeys: F12 Overlay | Ctrl+Shift+F Performance | Print Screen Screenshot")

        except Exception as e:
            print(f"Hotkey setup error: {e}")


# Global hotkey manager
hotkey_manager = HotkeyManager()
