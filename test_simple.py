#!/usr/bin/env python3
"""
Minimal test to identify the error source
"""

import sys
import os


def test_basic_qt():
    """Test if basic PyQt5 works"""
    try:
        from PyQt5.QtWidgets import QApplication, QLabel
        from PyQt5.QtCore import Qt
        print("✅ PyQt5 basic imports work")
        return True
    except Exception as e:
        print(f"❌ PyQt5 error: {e}")
        return False


def test_core_modules():
    """Test core modules one by one"""
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    sys.path.insert(0, src_path)

    modules_to_test = [
        'core.game_detector',
        'core.benchmark',
        'core.sound_manager',
        'core.animations',
        'core.fps_overlay'
    ]

    for module_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✅ {module_name} loads successfully")
        except Exception as e:
            print(f"❌ {module_name} error: {e}")
            return False
    return True


def test_minimal_app():
    """Test a minimal version of the app"""
    try:
        from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
        from PyQt5.QtCore import Qt

        app = QApplication(sys.argv)

        window = QMainWindow()
        window.setWindowTitle("Squire Test")
        window.setGeometry(100, 100, 400, 300)

        label = QLabel("🧪 Basic test successful!", window)
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("font-size: 16px; color: blue;")
        window.setCentralWidget(label)

        window.show()

        print("✅ Minimal app test passed!")
        return app.exec_()

    except Exception as e:
        print(f"❌ Minimal app error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    print("🧪 Running diagnostic tests...")

    if test_basic_qt():
        if test_core_modules():
            print("🚀 Starting minimal app test...")
            sys.exit(test_minimal_app())
        else:
            print("❌ Core module import test failed")
            sys.exit(1)
    else:
        print("❌ Basic Qt test failed - check PyQt5 installation")
        input("Press Enter to exit...")
        sys.exit(1)
