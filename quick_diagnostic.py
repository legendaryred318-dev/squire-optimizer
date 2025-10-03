import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication
from core.squire_optimizer_overlay import SquireOptimizerOverlay


def check_for_multiple_instances():
    """Check if multiple overlay instances exist (singleton verification)."""
    app = QApplication.instance() or QApplication(sys.argv)

    print("🧪 Testing singleton pattern...")
    overlay1 = SquireOptimizerOverlay()
    print(f"Instance 1: {id(overlay1)}")

    overlay2 = SquireOptimizerOverlay()
    print(f"Instance 2: {id(overlay2)}")

    if id(overlay1) == id(overlay2):
        print("✅ Singleton working - same instance")
    else:
        print("❌ Singleton broken - different instances")

    # Don't exec the app loop for this diagnostic
    return overlay1


if __name__ == "__main__":
    check_for_multiple_instances()
