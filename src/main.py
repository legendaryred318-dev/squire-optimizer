# src/main.py
import sys
import logging
from PyQt5.QtWidgets import QApplication

from gui.main_window import MainWindow
from utils.logger import setup_logging
from core.system_monitor import SystemMonitor

class SquireOptimizerApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.main_window = None
        self.system_monitor = SystemMonitor()
        
    def run(self):
        """Run the application"""
        try:
            # Setup logging
            setup_logging()
            
            # Create and show main window
            self.main_window = MainWindow(self.system_monitor)
            self.main_window.show()
            
            # Start application event loop
            return self.app.exec_()
            
        except Exception as e:
            logging.error(f"Application error: {e}")
            return 1

# This allows running python -m src.main
if __name__ == "__main__":
    app = SquireOptimizerApp()
    sys.exit(app.run())