# test_fixed_fps.py
import sys
import os
import time

# Add the src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import QTimer, Qt
from core.real_fps_master import RealFPSMaster

class SimpleTestWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_fps_monitoring()
        
    def init_ui(self):
        self.setWindowTitle("Fixed FPS Monitor Test")
        self.setGeometry(100, 100, 400, 200)
        
        layout = QVBoxLayout()
        
        self.fps_label = QLabel("FPS: -- (Source: --)")
        self.status_label = QLabel("Status: Initializing...")
        self.monitor_info = QLabel("Monitors: --")
        
        self.test_button = QPushButton("Test FPS Update")
        self.test_button.clicked.connect(self.test_fps_update)
        
        layout.addWidget(self.fps_label)
        layout.addWidget(self.status_label)
        layout.addWidget(self.monitor_info)
        layout.addWidget(self.test_button)
        
        self.setLayout(layout)
        
    def setup_fps_monitoring(self):
        try:
            self.fps_master = RealFPSMaster()
            self.fps_master.real_fps_updated.connect(self.on_fps_updated)
            self.fps_master.monitoring_status_changed.connect(self.on_status_changed)
            self.fps_master.start_real_monitoring()
            
            # Update initial status
            self.update_monitor_info()
            
        except Exception as e:
            self.status_label.setText(f"Error: {str(e)}")
            print(f"❌ FPS monitoring setup failed: {e}")
        
    def on_fps_updated(self, fps, source):
        self.fps_label.setText(f"FPS: {fps} (Source: {source})")
        self.update_monitor_info()
        
    def on_status_changed(self, monitoring):
        status = "Active" if monitoring else "Inactive"
        self.status_label.setText(f"Status: {status}")
        
    def update_monitor_info(self):
        try:
            status = self.fps_master.get_monitor_status()
            info_lines = []
            for monitor, data in status.items():
                status_icon = "✅" if data['active'] else "❌"
                info_lines.append(f"{monitor}: {status_icon} ({data['fps']} FPS)")
            
            self.monitor_info.setText(" | ".join(info_lines))
        except:
            self.monitor_info.setText("Monitor info unavailable")
        
    def test_fps_update(self):
        """Manually trigger FPS update for testing"""
        fps, source = self.fps_master.get_best_available_fps()
        self.fps_label.setText(f"Manual Test: {fps} FPS (Source: {source})")
        
    def closeEvent(self, event):
        if hasattr(self, 'fps_master'):
            self.fps_master.stop_monitoring()
        super().closeEvent(event)

if __name__ == "__main__":
    # Enable high DPI scaling for better appearance
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    app = QApplication(sys.argv)
    
    # Set application properties to avoid rendering issues
    app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    window = SimpleTestWindow()
    window.show()
    
    print("🚀 Fixed FPS Monitor Test Started")
    print("✅ Missing signal added")
    print("✅ Layered window fixes applied")
    print("✅ Testing real FPS monitoring...")
    
    sys.exit(app.exec_())
