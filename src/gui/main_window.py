import sys
import os
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QLabel, QPushButton, QTextEdit, 
                             QProgressBar, QGroupBox, QGridLayout, QMessageBox)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont

# Simple imports - let Python handle the path
try:
    from core.system_monitor import SystemMonitor
    from core.optimizations import SystemOptimizations
    from utils.config import Config
except ImportError:
    # Fallback: Add the parent directory to path
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from core.system_monitor import SystemMonitor
    from core.optimizations import SystemOptimizations
    from utils.config import Config

class MainWindow(QMainWindow):
    # ... rest of your MainWindow class code remains the same