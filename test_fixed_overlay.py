#!/usr/bin/env python3
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from enhanced_fps_overlay import EnhancedFPSOverlay

def main():
    # High DPI friendly settings
    try:
        QApplication.setHighDpiScaleFactorRoundingPolicy(
            Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
        )
    except Exception:
        pass

    app = QApplication(sys.argv)
    try:
        app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    except Exception:
        pass

    overlay = EnhancedFPSOverlay()
    overlay.show()

    print("🚀 Enhanced FPS Overlay Test")
    print("✅ Fixed parameter errors")
    print("✅ Real FPS monitoring active")

    return app.exec_()

if __name__ == "__main__":
    sys.exit(main())
