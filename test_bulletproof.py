import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel
from PyQt5.QtCore import Qt, QTimer

from core.bulletproof_overlay import BulletproofOverlay
from core.instant_hotkey_manager import InstantHotkeyManager


class TestApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BULLETPROOF Overlay Test")
        self.setGeometry(200, 200, 500, 400)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        title = QLabel("🔧 BULLETPROOF OVERLAY TEST")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold; padding: 15px; color: #4CAF50;")
        layout.addWidget(title)

        btn_toggle = QPushButton("🚀 INSTANT Toggle (Ctrl+Shift+O)")
        btn_toggle.setStyleSheet("font-size: 14px; padding: 12px; background-color: #4CAF50; color: white;")
        btn_toggle.clicked.connect(self.toggle_overlay)
        layout.addWidget(btn_toggle)

        self.status_label = QLabel("Status: Ready for instant testing")
        self.status_label.setStyleSheet("font-size: 12px; padding: 10px; background-color: #333; color: white;")
        layout.addWidget(self.status_label)

        # Initialize systems
        self.overlay = BulletproofOverlay(self)
        self.hotkey_manager = InstantHotkeyManager()
        self.hotkey_manager.hotkey_triggered.connect(self.on_hotkey)
        self.hotkey_manager.register_hotkey('ctrl+shift+o', 'toggle')
        self.hotkey_manager.start()

        print("✅ BULLETPROOF TEST: System ready!")
        print("🎯 Test Ctrl+Shift+O - should respond INSTANTLY")
        print("🎯 Overlay should stay visible without blinking")

    def on_hotkey(self, action):
        print(f"⚡ HOTKEY RECEIVED: {action}")
        QTimer.singleShot(0, self.toggle_overlay)

    def toggle_overlay(self):
        print("🎯 TEST: Toggling...")
        success = self.overlay.toggle_overlay()
        state = "VISIBLE" if self.overlay.is_visible() else "HIDDEN"
        self.status_label.setText(f"Status: {state} | Success: {success}")
        print(f"✅ RESULT: {state}, Success: {success}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    print("=" * 50)
    print("🚀 BULLETPROOF OVERLAY TEST")
    print("🎯 Testing:")
    print("   • INSTANT hotkey response (no holding needed)")
    print("   • No blinking/disappearing overlay")
    print("   • Guaranteed visibility")
    print("=" * 50)

    window = TestApp()
    window.show()
    sys.exit(app.exec_())
