import sys
import os
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTextEdit, QGroupBox, QGridLayout,
    QMessageBox, QComboBox, QStackedWidget
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

# Safe import handling for core modules
try:
    src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, src_dir)
    from core.system_monitor import SystemMonitor
    from core.optimizations import SystemOptimizations
except Exception:
    class SystemMonitor:
        def get_system_info(self):
            return {
                'cpu': {'cpu_usage': 0, 'total_cores': 0, 'physical_cores': 0},
                'memory': {'percentage': 0, 'total': 0, 'available': 0},
                'system': {'os': 'Windows', 'hostname': 'Unknown', 'boot_time': 'Unknown'},
                'timestamp': 'Unknown'
            }
    class SystemOptimizations:
        def optimize_specific_game(self, game_name):
            return {'status': 'success', 'message': f'Optimized {game_name} (stub)'}

class SidebarMainWindow(QMainWindow):
    def __init__(self, system_monitor: SystemMonitor):
        super().__init__()
        self.system_monitor = system_monitor
        self.optimizer = SystemOptimizations()

        self.setup_ui()
        self.setup_timers()

    def setup_ui(self):
        """Setup the main window UI with sidebar navigation"""
        self.setWindowTitle("Squire Optimizer 🏰")
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(1000, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main horizontal layout (sidebar + content)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Sidebar
        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar)

        # Content stack
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet(
            """
            QStackedWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2b1b17, stop:1 #3d2b1f);
                border-left: 2px solid #8b4513;
            }
            """
        )
        main_layout.addWidget(self.content_stack)

        # Pages
        self.setup_content_pages()

        # Initial page
        self.switch_page(0)

        self.statusBar().showMessage("Ready - Squire Optimizer Active")

    def create_sidebar(self):
        """Create the left-hand sidebar with navigation buttons"""
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet(
            """
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #5d4037, stop:1 #8d6e63);
                border-right: 3px solid #5d4037;
            }
            """
        )

        layout = QVBoxLayout(sidebar)
        layout.setSpacing(10)
        layout.setContentsMargins(0, 20, 0, 20)

        # Title
        title_layout = QHBoxLayout()
        title_icon = QLabel("⚔️")
        title_icon.setStyleSheet("font-size: 28px; padding: 10px;")
        title_text = QLabel("Squire\nOptimizer")
        title_text.setStyleSheet(
            """
            QLabel {
                color: #ffd700;
                font-size: 18px;
                font-weight: bold;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
            """
        )
        title_layout.addWidget(title_icon)
        title_layout.addWidget(title_text)
        layout.addLayout(title_layout)
        layout.addSpacing(20)

        # Nav buttons
        self.nav_buttons = []
        nav_items = [
            ("📊 Dashboard", "View system overview and quick actions"),
            ("⚡ Optimization", "Optimize your system performance"),
            ("🎮 Gaming", "Game-specific optimizations"),
            ("💻 System Info", "Detailed system information"),
            ("🤖 Smart Dashboard", "Auto-detection and benchmarking"),
            ("⚙️ Settings", "Configure application settings"),
        ]
        for i, (text, tooltip) in enumerate(nav_items):
            btn = QPushButton(text)
            btn.setToolTip(tooltip)
            btn.setFixedHeight(50)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(
                """
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #795548, stop:1 #6d4c41);
                    color: #ffd700;
                    border: 2px solid #5d4037;
                    border-radius: 8px;
                    padding: 10px;
                    font-weight: bold;
                    text-align: left;
                    font-size: 12px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #8d6e63, stop:1 #7d5e53);
                    border: 2px solid #ffd700;
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #5d4037, stop:1 #4d3027);
                }
                """
            )
            btn.clicked.connect(lambda checked, idx=i: self.switch_page(idx))
            layout.addWidget(btn)
            self.nav_buttons.append(btn)

        layout.addStretch()

        # Bottom status
        status_label = QLabel("System Status")
        status_label.setStyleSheet("color: #ffd700; font-weight: bold; font-size: 12px;")
        self.status_indicator = QLabel("🟢 Optimal")
        self.status_indicator.setStyleSheet(
            """
            QLabel {
                color: #90ee90;
                font-size: 11px;
                padding: 5px;
                background: rgba(0,0,0,0.3);
                border-radius: 5px;
            }
            """
        )
        layout.addWidget(status_label)
        layout.addWidget(self.status_indicator)

        return sidebar

    def setup_content_pages(self):
        self.dashboard_page = self.create_dashboard_content()
        self.content_stack.addWidget(self.dashboard_page)

        self.optimization_page = self.create_optimization_content()
        self.content_stack.addWidget(self.optimization_page)

        self.gaming_page = self.create_gaming_content()
        self.content_stack.addWidget(self.gaming_page)

        self.system_info_page = self.create_system_info_content()
        self.content_stack.addWidget(self.system_info_page)

        self.smart_page = self.create_smart_dashboard_content()
        self.content_stack.addWidget(self.smart_page)

        self.settings_page = self.create_settings_content()
        self.content_stack.addWidget(self.settings_page)

    def switch_page(self, index: int):
        self.content_stack.setCurrentIndex(index)
        for i, btn in enumerate(self.nav_buttons):
            if i == index:
                btn.setStyleSheet(
                    """
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #ffd700, stop:1 #ffed4e);
                        color: #5d4037;
                        border: 2px solid #ffd700;
                        border-radius: 8px;
                        padding: 10px;
                        font-weight: bold;
                        text-align: left;
                        font-size: 12px;
                    }
                    """
                )
            else:
                btn.setStyleSheet(
                    """
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #795548, stop:1 #6d4c41);
                        color: #ffd700;
                        border: 2px solid #5d4037;
                        border-radius: 8px;
                        padding: 10px;
                        font-weight: bold;
                        text-align: left;
                        font-size: 12px;
                    }
                    QPushButton:hover {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #8d6e63, stop:1 #7d5e53);
                        border: 2px solid #ffd700;
                    }
                    """
                )

    def create_dashboard_content(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        header = QLabel("📊 System Dashboard")
        header.setStyleSheet(
            """
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
            """
        )
        layout.addWidget(header)

        stats_grid = QGridLayout()
        stats_data = [
            ("⚡ CPU Usage", "-", "#ff6b6b"),
            ("💾 Memory", "-", "#4ecdc4"),
            ("💿 Disk", "-", "#45b7d1"),
            ("🌡️ Temperature", "-", "#f9ca24"),
        ]
        for i, (title, value, color) in enumerate(stats_data):
            stat_widget = self.create_stat_widget(title, value, color)
            stats_grid.addWidget(stat_widget, i // 2, i % 2)
        layout.addLayout(stats_grid)
        layout.addStretch()
        return page

    def create_optimization_content(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        header = QLabel("⚡ System Optimization")
        header.setStyleSheet(
            """
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
            """
        )
        layout.addWidget(header)

        optimize_btn = QPushButton("🚀 Run Full System Optimization")
        optimize_btn.setStyleSheet(self.get_button_style())
        try:
            optimize_btn.clicked.connect(self.on_basic_optimize)  # if available in existing logic
        except Exception:
            pass
        layout.addWidget(optimize_btn)

        layout.addStretch()
        return page

    def create_gaming_content(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        header = QLabel("🎮 Gaming Optimizations")
        header.setStyleSheet(
            """
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
            """
        )
        layout.addWidget(header)

        games = ["Minecraft", "Roblox", "Valorant", "CS2", "Fortnite"]
        for game in games:
            btn = QPushButton(f"🎯 Optimize {game}")
            btn.setStyleSheet(self.get_button_style())
            layout.addWidget(btn)
        layout.addStretch()
        return page

    def create_system_info_content(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        header = QLabel("💻 System Info")
        header.setStyleSheet(
            """
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
            """
        )
        layout.addWidget(header)

        info_group = QGroupBox("📋 System Summary")
        info_layout = QVBoxLayout(info_group)
        self.system_info_text = QTextEdit()
        self.system_info_text.setReadOnly(True)
        self.system_info_text.setMaximumHeight(200)
        info_layout.addWidget(self.system_info_text)
        layout.addWidget(info_group)

        layout.addStretch()
        return page

    def create_smart_dashboard_content(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        header = QLabel("🤖 Smart Dashboard")
        header.setStyleSheet(
            """
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
            """
        )
        layout.addWidget(header)
        layout.addWidget(QLabel("Smart detection and benchmarking controls appear here."))
        layout.addStretch()
        return page

    def create_settings_content(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        header = QLabel("⚙️ Settings")
        header.setStyleSheet("font-size: 20px; color: #ffd700; padding: 10px;")
        layout.addWidget(header)
        layout.addWidget(QLabel("Configure application settings here."))
        layout.addStretch()
        return page

    def create_stat_widget(self, title, value, color):
        widget = QWidget()
        widget.setStyleSheet(
            f"""
            QWidget {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {color}20, stop:1 {color}40);
                border: 1px solid {color}60;
                border-radius: 10px;
                padding: 15px;
            }}
            """
        )
        layout = QVBoxLayout(widget)
        title_label = QLabel(title)
        title_label.setStyleSheet("color: #cccccc; font-size: 14px;")
        value_label = QLabel(value)
        value_label.setStyleSheet(f"color: {color}; font-size: 24px; font-weight: bold;")
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        return widget

    def get_button_style(self):
        return (
            """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8b4513, stop:1 #a0522d);
                color: white;
                border: 2px solid #5d4037;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                font-size: 14px;
                margin: 5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #a0522d, stop:1 #b5651d);
                border: 2px solid #ffd700;
            }
            """
        )

    def setup_timers(self):
        """Setup timers for real-time updates"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_system_info)
        self.update_timer.start(2000)
        self.update_system_info()

    def update_system_info(self):
        try:
            system_info = self.system_monitor.get_system_info()
            if system_info:
                info_text = f"""
🛡️ SYSTEM INFORMATION
{'='*50}

OS: {system_info.get('system', {}).get('os', 'Unknown')}
Hostname: {system_info.get('system', {}).get('hostname', 'Unknown')}

CPU Usage: {system_info.get('cpu', {}).get('cpu_usage', 0)}%
Memory Used: {system_info.get('memory', {}).get('percentage', 0)}%
Available: {system_info.get('memory', {}).get('available', 0) / (1024**3):.1f} GB

Updated: {system_info.get('timestamp', 'Unknown')}
                """
                if hasattr(self, 'system_info_text'):
                    self.system_info_text.setText(info_text.strip())
        except Exception:
            pass
