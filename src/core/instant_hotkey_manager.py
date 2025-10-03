import threading
import time
from PyQt5.QtCore import QObject, pyqtSignal


class InstantHotkeyManager(QObject):
    hotkey_triggered = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.hotkeys = {}
        self.is_running = False

    def start(self):
        """Start the hotkey manager with instant response"""
        if self.is_running:
            return
        try:
            import keyboard  # type: ignore
            self.is_running = True
            # Register all hotkeys with instant response
            for hotkey, action in self.hotkeys.items():
                keyboard.add_hotkey(
                    hotkey,
                    lambda a=action: self._emit_hotkey(a),
                    suppress=True,
                )
            print(f"✅ Instant hotkeys registered: {list(self.hotkeys.keys())}")
        except ImportError:
            print("❌ keyboard module not available")
        except Exception as e:
            print(f"❌ Hotkey setup failed: {e}")

    def _emit_hotkey(self, action: str):
        """Emit hotkey signal instantly"""
        try:
            self.hotkey_triggered.emit(action)
        except Exception as e:
            print(f"❌ Hotkey emit failed: {e}")

    def register_hotkey(self, hotkey: str, action: str):
        """Register a hotkey for instant response"""
        self.hotkeys[hotkey] = action
        # If already running, register immediately
        if self.is_running:
            try:
                import keyboard  # type: ignore
                keyboard.add_hotkey(hotkey, lambda: self._emit_hotkey(action), suppress=True)
            except Exception:
                pass

    def stop(self):
        """Stop the hotkey manager"""
        self.is_running = False
