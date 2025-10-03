import threading
from PyQt5.QtCore import QObject, pyqtSignal


class BulletproofHotkeyManager(QObject):
    hotkey_triggered = pyqtSignal(str)

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.is_running = False
        self._registered = False

    def start(self):
        """Start hotkey manager with guaranteed response"""
        if self.is_running:
            return
        try:
            import keyboard  # type: ignore
            self.is_running = True

            if not self._registered:
                keyboard.add_hotkey(
                    'ctrl+shift+o',
                    self._instant_toggle,
                    suppress=True,
                )
                self._registered = True

            print("✅ Bulletproof hotkey registered: Ctrl+Shift+O")
        except ImportError:
            print("❌ keyboard module not available")
        except Exception as e:
            print(f"❌ Hotkey setup failed: {e}")

    def _instant_toggle(self):
        """Instant hotkey response"""
        try:
            self.hotkey_triggered.emit("toggle_overlay")
        except Exception as e:
            print(f"❌ Hotkey handler failed: {e}")

    def stop(self):
        """Stop hotkey manager"""
        self.is_running = False
