import keyboard
from PyQt5.QtCore import QObject, pyqtSignal, QSettings


class ConfigurableHotkeys(QObject):
    overlay_toggle = pyqtSignal()
    performance_toggle = pyqtSignal()
    screenshot = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.settings = QSettings("Squire Technologies", "Squire Optimizer Hotkeys")
        self.default_hotkeys = {
            'overlay_toggle': 'f12',
            'performance_toggle': 'ctrl+shift+f',
            'screenshot': 'print screen',
        }
        self.current_hotkeys = {}
        self.load_hotkeys()

    def load_hotkeys(self):
        """Load hotkeys from QSettings and register them."""
        for action, default in self.default_hotkeys.items():
            saved = self.settings.value(f"hotkeys/{action}", default)
            self.current_hotkeys[action] = saved
        self.register_hotkeys()

    def register_hotkeys(self):
        """Register all current hotkeys with the keyboard library."""
        try:
            try:
                keyboard.unhook_all()
            except Exception:
                pass

            keyboard.add_hotkey(self.current_hotkeys['overlay_toggle'], self.overlay_toggle.emit)
            keyboard.add_hotkey(self.current_hotkeys['performance_toggle'], self.performance_toggle.emit)
            keyboard.add_hotkey(self.current_hotkeys['screenshot'], self.screenshot.emit)
            print("🎯 Configurable hotkeys registered!")
        except Exception as e:
            print(f"Hotkey registration error: {e}")

    def update_hotkey(self, action, new_hotkey):
        """Update a specific hotkey and persist it."""
        if action in self.default_hotkeys:
            self.current_hotkeys[action] = new_hotkey
            self.settings.setValue(f"hotkeys/{action}", new_hotkey)
            self.register_hotkeys()
            return True
        return False

    def get_hotkey(self, action):
        return self.current_hotkeys.get(action, '')

    def reset_to_defaults(self):
        for action, default in self.default_hotkeys.items():
            self.current_hotkeys[action] = default
            self.settings.setValue(f"hotkeys/{action}", default)
        self.register_hotkeys()
