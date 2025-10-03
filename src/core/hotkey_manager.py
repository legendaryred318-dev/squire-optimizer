import threading
import time
from typing import Callable, Dict

try:
    from PyQt5.QtCore import QTimer  # type: ignore
except Exception:  # Fallback stub if PyQt5 not available during static analysis
    QTimer = None  # type: ignore


class ThreadSafeHotkeyManager:
    """
    Keyboard-based global hotkey manager that ensures callbacks run on the UI thread
    by scheduling them via QTimer.singleShot(0, ...).
    """

    def __init__(self, ui_scheduler: Callable[[Callable], None] | None = None):
        # ui_scheduler: function that takes a callback and schedules it on the UI/main thread
        # If None, we will attempt to use QTimer.singleShot(0, cb)
        self._ui_scheduler = ui_scheduler or self._default_scheduler
        self._hotkeys: Dict[str, Callable] = {}
        self._running = False
        self._thread: threading.Thread | None = None

    def start(self):
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        print("✅ ThreadSafeHotkeyManager started")

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=1.0)
        print("🛑 ThreadSafeHotkeyManager stopped")

    def register_hotkey(self, hotkey: str, callback: Callable):
        self._hotkeys[hotkey] = callback
        print(f"✅ Hotkey registered: {hotkey}")

    def _loop(self):
        try:
            import keyboard  # type: ignore
            print("⌨️ keyboard module loaded, hotkeys active")

            # Register
            for combo, cb in self._hotkeys.items():
                keyboard.add_hotkey(combo, lambda c=cb: self._schedule(c))

            while self._running:
                time.sleep(0.1)
        except ImportError:
            print("❌ keyboard module not available. Hotkeys disabled.")
            print("💡 Install with: pip install keyboard")
        except Exception as e:
            print(f"❌ Hotkey loop error: {e}")

    def _schedule(self, cb: Callable):
        try:
            self._ui_scheduler(cb)
        except Exception as e:
            print(f"❌ Scheduling hotkey callback failed: {e}")

    @staticmethod
    def _default_scheduler(cb: Callable):
        if QTimer is None:
            # Last resort: call directly (unsafe for UI), but avoids crash
            cb()
            return
        # Post into the Qt main event loop
        QTimer.singleShot(0, cb)
