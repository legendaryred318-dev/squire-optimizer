import time
from PyQt5.QtCore import QObject, pyqtSignal


class StabilizedHotkeyManager(QObject):
    hotkey_triggered = pyqtSignal(str)

    def __init__(self, main_window=None, cooldown_seconds: float = 0.5):
        super().__init__()
        self.main_window = main_window
        self.is_running = False
        self.last_hotkey_time = 0.0
        self.hotkey_cooldown = float(cooldown_seconds)
        self._registered = False

    def start(self):
        """Start hotkey manager"""
        if self.is_running:
            return
        try:
            import keyboard  # type: ignore
            self.is_running = True
            if not self._registered:
                keyboard.add_hotkey('ctrl+shift+o', self._debounced_toggle)
                self._registered = True
            print("✅ Hotkey registered: Ctrl+Shift+O")
        except ImportError:
            print("❌ 'keyboard' module not installed. Hotkeys disabled.")
            print("💡 Install it with: pip install keyboard")
        except Exception as e:
            print(f"❌ Hotkey registration failed: {e}")

    def _debounced_toggle(self):
        """Hotkey with debouncing to prevent multiple rapid triggers"""
        current_time = time.time()
        if current_time - self.last_hotkey_time < self.hotkey_cooldown:
            print("⏳ Hotkey cooldown - ignoring rapid trigger")
            return
        self.last_hotkey_time = current_time
        print("⚡ Hotkey pressed: Ctrl+Shift+O")
        try:
            self.hotkey_triggered.emit("toggle_overlay")
        except Exception as e:
            print(f"❌ Hotkey handler failed: {e}")

    def stop(self):
        self.is_running = False
        print("🛑 Hotkey manager stopped")
