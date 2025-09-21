import sys
import logging
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

# Use relative imports within the src package
from .gui.main_window import MainWindow
from .utils.logger import setup_logging
from .utils.config import Config
from .core.system_monitor import SystemMonitor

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
        
        # Apply dark theme if configured
        if self.config.settings.get('theme') == 'dark':
            self.apply_dark_theme()
        
    def apply_dark_theme(self):
        """Apply dark theme to application"""
        dark_palette = self.app.palette()
        dark_palette.setColor(dark_palette.Window, QColor(53, 53, 53))
        dark_palette.setColor(dark_palette.WindowText, Qt.white)
        dark_palette.setColor(dark_palette.Base, QColor(25, 25, 25))
        dark_palette.setColor(dark_palette.AlternateBase, QColor(53, 53, 53))
        dark_palette.setColor(dark_palette.ToolTipBase, Qt.white)
        dark_palette.setColor(dark_palette.ToolTipText, Qt.white)
        dark_palette.setColor(dark_palette.Text, Qt.white)
        dark_palette.setColor(dark_palette.Button, QColor(53, 53, 53))
        dark_palette.setColor(dark_palette.ButtonText, Qt.white)
        dark_palette.setColor(dark_palette.BrightText, Qt.red)
        dark_palette.setColor(dark_palette.Link, QColor(42, 130, 218))
        dark_palette.setColor(dark_palette.Highlight, QColor(42, 130, 218))
        dark_palette.setColor(dark_palette.HighlightedText, Qt.black)
        self.app.setPalette(dark_palette)
        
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