import sys
import os
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QLabel, QPushButton, QTextEdit, 
                             QProgressBar, QGroupBox, QGridLayout, QMessageBox)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont

# Add the src directory to Python path
src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, src_dir)

# Now import using absolute paths
from core.system_monitor import SystemMonitor
from core.optimizations import SystemOptimizations

class MainWindow(QMainWindow):
    def __init__(self, system_monitor: SystemMonitor):
        super().__init__()
        self.system_monitor = system_monitor
        self.optimizer = SystemOptimizations()
        
        self.setup_ui()
        self.setup_timers()
        self.connect_signals()
        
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
        header.setStyleSheet("background-color: #2c3e50; color: white; padding: 10px; border-radius: 5px;")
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
        self.cpu_progress.setMaximum(100)
        stats_layout.addWidget(QLabel("CPU Usage:"), 0, 0)
        stats_layout.addWidget(self.cpu_progress, 0, 1)
        stats_layout.addWidget(self.cpu_label, 0, 2)
        
        # Memory Usage
        self.memory_label = QLabel("Memory: 0%")
        self.memory_progress = QProgressBar()
        self.memory_progress.setMaximum(100)
        stats_layout.addWidget(QLabel("Memory Usage:"), 1, 0)
        stats_layout.addWidget(self.memory_progress, 1, 1)
        stats_layout.addWidget(self.memory_label, 1, 2)
        
        # Disk Usage
        self.disk_label = QLabel("Disk: 0%")
        self.disk_progress = QProgressBar()
        self.disk_progress.setMaximum(100)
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
        self.services_btn = QPushButton("🔧 Disable Services")  # NEW BUTTON
        
        actions_layout.addWidget(self.clean_btn)
        actions_layout.addWidget(self.optimize_btn)
        actions_layout.addWidget(self.game_btn)
        actions_layout.addWidget(self.services_btn)  # ADDED
        
        layout.addWidget(actions_group)
        
        # System info display
        info_group = QGroupBox("🖥️ System Information")
        info_layout = QVBoxLayout(info_group)
        self.system_info_text = QTextEdit()
        self.system_info_text.setReadOnly(True)
        info_layout.addWidget(self.system_info_text)
        
        layout.addWidget(info_group)
        
        self.tab_widget.addTab(dashboard_tab, "📊 Dashboard")
        
    def create_optimization_tab(self):
        """Create optimization tab"""
        optimization_tab = QWidget()
        layout = QVBoxLayout(optimization_tab)
        
        # Optimization buttons
        clean_btn = QPushButton("Clean Temporary Files")
        clean_btn.clicked.connect(self.on_clean_temp_files)
        
        network_btn = QPushButton("Optimize Network")
        network_btn.clicked.connect(self.on_optimize_network)
        
        power_btn = QPushButton("Set High Performance Power Plan")
        power_btn.clicked.connect(self.on_set_power_plan)
        
        disable_services_btn = QPushButton("Disable Unnecessary Services")  # NEW
        disable_services_btn.clicked.connect(self.on_disable_services)  # NEW
        
        layout.addWidget(clean_btn)
        layout.addWidget(network_btn)
        layout.addWidget(power_btn)
        layout.addWidget(disable_services_btn)  # ADDED
        layout.addStretch()
        
        self.tab_widget.addTab(optimization_tab, "⚡ Optimizations")
        
    def create_gaming_tab(self):
        """Create gaming tab"""
        gaming_tab = QWidget()
        layout = QVBoxLayout(gaming_tab)
        
        # Add gaming-specific buttons
        gaming_mode_btn = QPushButton("🎮 Activate Gaming Mode")
        gaming_mode_btn.clicked.connect(self.on_gaming_mode)
        
        valorant_btn = QPushButton("🎯 Valorant Optimizations")
        cs2_btn = QPushButton("🔫 CS2 Optimizations")
        fortnite_btn = QPushButton("🏰 Fortnite Optimizations")
        
        layout.addWidget(gaming_mode_btn)
        layout.addWidget(QLabel("Game-specific optimizations (coming soon):"))
        layout.addWidget(valorant_btn)
        layout.addWidget(cs2_btn)
        layout.addWidget(fortnite_btn)
        layout.addStretch()
        
        self.tab_widget.addTab(gaming_tab, "🎮 Gaming")
        
    def create_system_tab(self):
        """Create system info tab"""
        system_tab = QWidget()
        layout = QVBoxLayout(system_tab)
        
        layout.addWidget(QLabel("📋 Detailed system information coming soon!"))
        layout.addWidget(QLabel("Features will include:"))
        layout.addWidget(QLabel("• Process manager"))
        layout.addWidget(QLabel("• Service manager"))
        layout.addWidget(QLabel("• Startup programs"))
        layout.addStretch()
        
        self.tab_widget.addTab(system_tab, "🖥️ System Info")
        
    def setup_timers(self):
        """Setup timers for real-time updates"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_system_stats)
        self.update_timer.start(2000)  # Update every 2 seconds
        
        # Initial update
        self.update_system_stats()
        
    def connect_signals(self):
        """Connect button signals"""
        self.clean_btn.clicked.connect(self.on_clean_temp_files)
        self.optimize_btn.clicked.connect(self.on_optimize_system)
        self.game_btn.clicked.connect(self.on_gaming_mode)
        self.services_btn.clicked.connect(self.on_disable_services)  # NEW CONNECTION
        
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
            .section-header {{ background-color: #2c3e50; color: white; padding: 5px; margin-top: 15px; border-radius: 3px; }}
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
            <tr><th>Current Frequency</th><td>{cpu['current_frequency']}</td></tr>
            <tr><th>Max Frequency</th><td>{cpu['max_frequency']}</td></tr>
        </table>
        
        <div class='section-header'>Memory Information</div>
        <table class='info-table'>
            <tr><th>Total Memory</th><td>{memory['total'] // (1024**3)} GB</td></tr>
            <tr><th>Used Memory</th><td>{memory['used'] // (1024**3)} GB</td></tr>
            <tr><th>Available Memory</th><td>{memory['available'] // (1024**3)} GB</td></tr>
        </table>
        """
        
        return html
        
    # ===== OPTIMIZATION METHODS =====
    
    def on_clean_temp_files(self):
        """Handle clean temp files button click"""
        result = self.optimizer.clean_temp_files()
        if result['status'] == 'success':
            QMessageBox.information(self, "Success", 
                                  f"Cleaned {result['cleaned_files']} temporary files! ({result['cleaned_size_mb']} MB)")
        elif result['status'] == 'error':
            QMessageBox.warning(self, "Admin Required", result['message'])
        else:
            QMessageBox.information(self, "Info", "No temporary files to clean.")
            
    def on_optimize_network(self):
        """Handle optimize network button click"""
        result = self.optimizer.optimize_network()
        if result['status'] == 'error':
            QMessageBox.warning(self, "Admin Required", result['message'])
        else:
            message = "Network optimization completed!\n\n" + "\n".join(result['results'])
            QMessageBox.information(self, "Network Optimization", message)
        
    def on_set_power_plan(self):
        """Handle set power plan button click"""
        result = self.optimizer.set_high_performance_power_plan()
        QMessageBox.information(self, "Power Plan", result['message'])
        
    def on_disable_services(self):
        """Handle disable services button click"""
        result = self.optimizer.disable_unnecessary_services()
        if result['status'] == 'success':
            message = "Services optimized:\n" + "\n".join(result['results'])
            QMessageBox.information(self, "Services Optimized", message)
        else:
            QMessageBox.warning(self, "Admin Required", result['message'])
        
    def on_gaming_mode(self):
        """Handle gaming mode button click"""
        result = self.optimizer.gaming_optimizations()
        message = "Gaming optimizations applied:\n" + "\n".join(result['optimizations'])
        QMessageBox.information(self, "Gaming Mode Activated", message)
        
    def on_optimize_system(self):
        """Handle optimize system button click"""
        # Run multiple optimizations
        self.on_clean_temp_files()
        self.on_optimize_network()
        self.on_set_power_plan()
        QMessageBox.information(self, "System Optimized", "System optimization completed!")