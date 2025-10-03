import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QLabel, QPushButton
from PyQt5.QtCore import Qt, QTimer

from core.squire_optimizer_overlay import SquireOptimizerOverlay
from core.stabilized_hotkey_manager import StabilizedHotkeyManager


class DebugTestApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HOTKEY DEBUG TEST - FIXED")
        self.setGeometry(300, 300, 500, 400)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        title = QLabel("🔧 HOTKEY DEBUG TEST - FIXED")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #4CAF50; padding: 10px;")
        layout.addWidget(title)

        # Test buttons
        btn_test = QPushButton("🧪 TEST Show Overlay")
        btn_test.clicked.connect(self.test_show)
        layout.addWidget(btn_test)

        btn_hide = QPushButton("🔒 TEST Hide Overlay")
        btn_hide.clicked.connect(self.test_hide)
        layout.addWidget(btn_hide)

        btn_toggle = QPushButton("🔄 TEST Toggle Overlay")
        btn_toggle.clicked.connect(self.test_toggle)
        layout.addWidget(btn_toggle)

        # Status
        self.status_label = QLabel("Status: Ready for testing")
        self.status_label.setStyleSheet("background-color: #2d2d2d; color: white; padding: 10px; border-radius: 5px;")
        layout.addWidget(self.status_label)

        # Initialize overlay - pass self as parent instance
        print("🎯 Initializing overlay...")
        self.overlay = SquireOptimizerOverlay(self)

        # Initialize hotkey manager
        print("⌨️ Initializing hotkey manager...")
        self.hotkey_manager = StabilizedHotkeyManager(self)
        self.hotkey_manager.hotkey_triggered.connect(self.on_hotkey)
        self.hotkey_manager.start()

        print("=" * 60)
        print("🔧 HOTKEY DEBUG TEST STARTED - FIXED VERSION")
        print("• Press Ctrl+Shift+O to test hotkey")
        print("• Use buttons to test manual control")
        print("• Check console for detailed logs")
        print("=" * 60)

    def on_hotkey(self, action):
        print("⚡⚡⚡ HOTKEY TRIGGERED IN DEBUG TEST ⚡⚡⚡")
        if action == "toggle_overlay":
            QTimer.singleShot(0, self.test_toggle)

    def test_show(self):
        print("🧪 MANUAL TEST: Showing overlay...")
        success = self.overlay.show_overlay()
        state = self.overlay.is_visible() if hasattr(self.overlay, 'is_visible') else "Unknown"
        self.status_label.setText(f"Show Result: {success}, State: {state}")
        print(f"✅ MANUAL SHOW: Success={success}, State={state}")

    def test_hide(self):
        print("🧪 MANUAL TEST: Hiding overlay...")
        success = self.overlay.hide_overlay()
        state = self.overlay.is_visible() if hasattr(self.overlay, 'is_visible') else "Unknown"
        self.status_label.setText(f"Hide Result: {success}, State: {state}")
        print(f"✅ MANUAL HIDE: Success={success}, State={state}")

    def test_toggle(self):
        print("🧪 MANUAL TEST: Toggling overlay...")
        success = self.overlay.toggle_overlay()
        state = self.overlay.is_visible() if hasattr(self.overlay, 'is_visible') else "Unknown"
        self.status_label.setText(f"Toggle Result: {success}, State: {state}")
        print(f"✅ MANUAL TOGGLE: Success={success}, State={state}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DebugTestApp()
    window.show()
    sys.exit(app.exec_())
