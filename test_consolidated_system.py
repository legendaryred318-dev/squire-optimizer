import sys
import time
from PyQt5.QtCore import QCoreApplication, QTimer

# Basic smoke test for consolidated RealFPSMaster and integrations

def main():
    app = QCoreApplication(sys.argv)

    try:
        from src.core.real_fps_master import RealFPSMaster
    except Exception as e:
        print(f"Import error: {e}")
        return 1

    master = RealFPSMaster()

    def on_fps(fps, source):
        print(f"[Signal] real_fps_updated: fps={fps}, source={source}")

    def on_status(active):
        print(f"[Signal] monitoring_status_changed: active={active}")

    def on_game_detected(name):
        print(f"[Signal] game_detected: {name}")

    # Connect signals if available
    master.real_fps_updated.connect(on_fps)
    if hasattr(master, 'monitoring_status_changed'):
        master.monitoring_status_changed.connect(on_status)
    if hasattr(master, 'game_detected'):
        master.game_detected.connect(on_game_detected)

    # Start monitoring
    master.start_real_monitoring()

    # Stop after a short duration
    def shutdown():
        try:
            master.stop_monitoring()
        except Exception as e:
            print(f"Error stopping monitoring: {e}")
        app.quit()

    QTimer.singleShot(5000, shutdown)
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())
