import sys
import os
import logging
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

# Add the src directory to Python path for absolute imports
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC_DIR)

# Now use absolute imports
from gui.main_window import MainWindow
from utils.logger import setup_logging
from utils.config import Config
from core.system_monitor import SystemMonitor

class SquireOptimizerApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.main_window = None
        self.system_monitor = SystemMonitor()
        self.config = Config()
        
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
        """Setup application styles"""
        # Set font
        font = QFont("Segoe UI", 9)
        self.app.setFont(font)
        
        # Set style
        self.app.setStyle('Fusion')
        
    def create_main_window(self):
        """Create and setup main window"""
        self.main_window = MainWindow(self.system_monitor, self.config)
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

# This allows running python -m src.main
if __name__ == "__main__":
    app = SquireOptimizerApp()
    sys.exit(app.run())