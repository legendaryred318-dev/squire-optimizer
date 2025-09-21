from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QLabel, QPushButton, QTextEdit, 
                             QProgressBar, QGroupBox, QGridLayout, QFrame)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QColor, QPalette

from core.system_monitor import SystemMonitor

class MainWindow(QMainWindow):
    def __init__(self, system_monitor: SystemMonitor):
        super().__init__()
        self.system_monitor = system_monitor
        self.setup_ui()
        self.setup_timers()
        
    def setup_ui(self):
        """Setup the main window UI"""
        self.setWindowTitle("Squire Optimizer - Ultra Edition")
        self.setGeometry(100, 100, 1000, 700)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Header
        header = QLabel("⚔️ Squire Optimizer - Medieval Power. Modern Performance. ⚔️")
        header_font = QFont("Arial", 16, QFont.Bold)
        header.setFont(header_font)
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("background-color: #2c3e50; color: white; padding: 10px;")
        main_layout.addWidget(header)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_optimization_tab()
        self.create_gaming_tab()
        self.create_system_tab()
        
        # Status bar
        self.statusBar().showMessage("Ready")
        
    def create_dashboard_tab(self):
        """Create the dashboard tab"""
        dashboard_tab = QWidget()
        layout = QVBoxLayout(dashboard_tab)
        
        # System stats group
        stats_group = QGroupBox("📊 System Dashboard")
        stats_layout = QGridLayout(stats_group)
        
        # CPU Usage
        self.cpu_label = QLabel("CPU: 0%")
        self.cpu_progress = QProgressBar()
        stats_layout.addWidget(QLabel("CPU Usage:"), 0, 0)
        stats_layout.addWidget(self.cpu_progress, 0, 1)
        stats_layout.addWidget(self.cpu_label, 0, 2)
        
        # Memory Usage
        self.memory_label = QLabel("Memory: 0%")
        self.memory_progress = QProgressBar()
        stats_layout.addWidget(QLabel("Memory Usage:"), 1, 0)
        stats_layout.addWidget(self.memory_progress, 1, 1)
        stats_layout.addWidget(self.memory_label, 1, 2)
        
        # Disk Usage
        self.disk_label = QLabel("Disk: 0%")
        self.disk_progress = QProgressBar()
        stats_layout.addWidget(QLabel("Disk Usage:"), 2, 0)
        stats_layout.addWidget(self.disk_progress, 2, 1)
        stats_layout.addWidget(self.disk_label, 2, 2)
        
        layout.addWidget(stats_group)
        
        # Quick actions group
        actions_group = QGroupBox("⚡ Quick Actions")
        actions_layout = QHBoxLayout(actions_group)
        
        # Action buttons
        self.clean_btn = QPushButton("🧹 Clean Temp Files")
        self.optimize_btn = QPushButton("⚡ Optimize System")
        self.game_btn = QPushButton("🎮 Gaming Mode")
        
        actions_layout.addWidget(self.clean_btn)
        actions_layout.addWidget(self.optimize_btn)
        actions_layout.addWidget(self.game_btn)
        
        layout.addWidget(actions_group)
        
        # System info display
        self.system_info_text = QTextEdit()
        self.system_info_text.setReadOnly(True)
        layout.addWidget(QLabel("🖥️ System Information:"))
        layout.addWidget(self.system_info_text)
        
        self.tab_widget.addTab(dashboard_tab, "📊 Dashboard")
        
    def create_optimization_tab(self):
        """Create optimization tab"""
        optimization_tab = QWidget()
        layout = QVBoxLayout(optimization_tab)
        
        # Placeholder for optimization content
        layout.addWidget(QLabel("Optimization tools will be here"))
        
        self.tab_widget.addTab(optimization_tab, "⚡ Optimizations")
        
    def create_gaming_tab(self):
        """Create gaming tab"""
        gaming_tab = QWidget()
        layout = QVBoxLayout(gaming_tab)
        
        # Placeholder for gaming content
        layout.addWidget(QLabel("Gaming optimizations will be here"))
        
        self.tab_widget.addTab(gaming_tab, "🎮 Gaming")
        
    def create_system_tab(self):
        """Create system info tab"""
        system_tab = QWidget()
        layout = QVBoxLayout(system_tab)
        
        # Placeholder for system info
        layout.addWidget(QLabel("Detailed system information will be here"))
        
        self.tab_widget.addTab(system_tab, "🖥️ System Info")
        
    def setup_timers(self):
        """Setup timers for real-time updates"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_system_stats)
        self.update_timer.start(2000)  # Update every 2 seconds
        
        # Initial update
        self.update_system_stats()
        
    def update_system_stats(self):
        """Update system statistics display"""
        try:
            system_info = self.system_monitor.get_system_info()
            
            if not system_info:
                return
                
            # Update CPU
            cpu_percent = system_info['cpu']['cpu_usage']
            self.cpu_progress.setValue(int(cpu_percent))
            self.cpu_label.setText(f"CPU: {cpu_percent}%")
            
            # Update memory
            mem_percent = system_info['memory']['percentage']
            self.memory_progress.setValue(int(mem_percent))
            self.memory_label.setText(f"Memory: {mem_percent}%")
            
            # Update disk (use C: drive)
            disk_percent = 0
            for mount, info in system_info['disk'].items():
                if mount == 'C:\\':
                    disk_percent = info['percent']
                    break
            self.disk_progress.setValue(int(disk_percent))
            self.disk_label.setText(f"Disk: {disk_percent}%")
            
            # Update system info text
            info_text = self.format_system_info(system_info)
            self.system_info_text.setHtml(info_text)
            
        except Exception as e:
            self.statusBar().showMessage(f"Error updating stats: {e}")
            
    def format_system_info(self, system_info: dict) -> str:
        """Format system information as HTML"""
        cpu = system_info['cpu']
        memory = system_info['memory']
        system = system_info['system']
        
        html = f"""
        <style>
            .info-table {{ border-collapse: collapse; width: 100%; }}
            .info-table th, .info-table td {{ padding: 8px; text-align: left; border-bottom: 1px solid #ddd; }}
            .info-table th {{ background-color: #f2f2f2; }}
            .section-header {{ background-color: #2c3e50; color: white; padding: 5px; margin-top: 15px; }}
        </style>
        
        <div class='section-header'>System Information</div>
        <table class='info-table'>
            <tr><th>OS</th><td>{system['os']} {system['os_version']}</td></tr>
            <tr><th>Architecture</th><td>{system['architecture']}</td></tr>
            <tr><th>Hostname</th><td>{system['hostname']}</td></tr>
            <tr><th>Boot Time</th><td>{system['boot_time']}</td></tr>
        </table>
        
        <div class='section-header'>CPU Information</div>
        <table class='info-table'>
            <tr><th>Physical Cores</th><td>{cpu['physical_cores']}</td></tr>
            <tr><th>Logical Cores</th><td>{cpu['total_cores']}</td></tr>
            <tr><th>Current Frequency</th><td>{cpu['current_frequency']} MHz</td></tr>
            <tr><th>Max Frequency</th><td>{cpu['max_frequency']} MHz</td></tr>
        </table>
        
        <div class='section-header'>Memory Information</div>
        <table class='info-table'>
            <tr><th>Total Memory</th><td>{memory['total'] // (1024**3)} GB</td></tr>
            <tr><th>Used Memory</th><td>{memory['used'] // (1024**3)} GB</td></tr>
            <tr><th>Available Memory</th><td>{memory['available'] // (1024**3)} GB</td></tr>
        </table>
        """
        
        return html