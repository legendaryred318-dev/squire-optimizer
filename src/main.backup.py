import sys
import os
import logging
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

# Add the current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Now import using absolute paths
from gui.sidebar_window import SidebarMainWindow
from core.game_detector import GameDetector
from core.benchmark import PerformanceBenchmark
from utils.logger import setup_logging
from utils.config import Config
from core.system_monitor import SystemMonitor
from gui.medieval_theme import get_medieval_theme  # ADD THIS IMPORT

class SquireOptimizerApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.main_window = None
        self.system_monitor = SystemMonitor()
        self.game_detector = GameDetector()
        self.benchmark = PerformanceBenchmark()
        
        # Setup application
        self.setup_application()
        
    def setup_application(self):
        """Setup application configuration"""
        # Set application info
        self.app.setApplicationName("Squire Optimizer")
        self.app.setApplicationVersion("1.0.0")
        self.app.setOrganizationName("Squire Development")
        
        # Setup logging
        setup_logging()
        
        # Setup styles
        self.setup_styles()
        
    def setup_styles(self):
        """Setup application styles with medieval theme"""
        try:
            # Apply medieval theme
            medieval_theme = get_medieval_theme()
            self.app.setStyleSheet(medieval_theme)
            print("Medieval theme applied successfully")
        except Exception as e:
            print(f"Medieval theme failed: {e}, using default style")
            # Fallback to default style
            font = QFont("Segoe UI", 9)
            self.app.setFont(font)
            self.app.setStyle('Fusion')
        
    def create_main_window(self):
        """Create and setup main window"""
        self.main_window = SidebarMainWindow(self.system_monitor)
        self.main_window.show()
        
    def run(self):
        """Run the application"""
        try:
            self.create_main_window()
            return self.app.exec_()
        except Exception as e:
            logging.error(f"Application error: {e}")
            QMessageBox.critical(None, "Error", f"Application error: {e}")
            return 1

if __name__ == "__main__":
    app = SquireOptimizerApp()
    sys.exit(app.run())