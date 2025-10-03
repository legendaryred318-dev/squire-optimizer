import psutil
import time
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar, QGridLayout, QGroupBox
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QColor

class LiveSystemMonitor(QWidget):
    def __init__(self):
        super().__init__()
        self.cpu_history = []
        self.memory_history = []
        self.network_history = []
        self.max_history = 50  # Keep last 50 readings
        
        self.setup_ui()
        self.setup_timers()
        
    def setup_ui(self):
        """Setup the live monitoring interface"""
        main_layout = QVBoxLayout(self)
        
        # System Health Overview
        health_group = QGroupBox("❤️ System Health Overview")
        health_layout = QGridLayout(health_group)
        
        # CPU Monitoring
        self.cpu_label = QLabel("💻 CPU: 0%")
        self.cpu_label.setFont(QFont("Arial", 10, QFont.Bold))
        self.cpu_bar = QProgressBar()
        self.cpu_bar.setMaximum(100)
        self.cpu_bar.setStyleSheet("""
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop: 0 #ff6b6b, stop: 0.5 #ffd93d, stop: 1 #6bcf7f);
            }
        """)
        
        # Memory Monitoring
        self.memory_label = QLabel("🧠 RAM: 0%")
        self.memory_label.setFont(QFont("Arial", 10, QFont.Bold))
        self.memory_bar = QProgressBar()
        self.memory_bar.setMaximum(100)
        
        # Disk Monitoring
        self.disk_label = QLabel("💾 Disk: 0%")
        self.disk_label.setFont(QFont("Arial", 10, QFont.Bold))
        self.disk_bar = QProgressBar()
        self.disk_bar.setMaximum(100)
        
        # Network Monitoring
        self.network_label = QLabel("🌐 Network: 0 KB/s")
        self.network_label.setFont(QFont("Arial", 10, QFont.Bold))
        
        # System Health Score
        self.health_label = QLabel("🛡️ System Health: Calculating...")
        self.health_label.setFont(QFont("Arial", 12, QFont.Bold))
        
        # Add to layout
        health_layout.addWidget(QLabel("CPU:"), 0, 0)
        health_layout.addWidget(self.cpu_bar, 0, 1)
        health_layout.addWidget(self.cpu_label, 0, 2)
        
        health_layout.addWidget(QLabel("RAM:"), 1, 0)
        health_layout.addWidget(self.memory_bar, 1, 1)
        health_layout.addWidget(self.memory_label, 1, 2)
        
        health_layout.addWidget(QLabel("Disk:"), 2, 0)
        health_layout.addWidget(self.disk_bar, 2, 1)
        health_layout.addWidget(self.disk_label, 2, 2)
        
        health_layout.addWidget(QLabel("Network:"), 3, 0)
        health_layout.addWidget(self.network_label, 3, 1, 1, 2)
        
        health_layout.addWidget(self.health_label, 4, 0, 1, 3)
        
        # Real-time Stats Group
        stats_group = QGroupBox("📈 Live Statistics")
        stats_layout = QGridLayout(stats_group)
        
        self.stats_labels = {
            'cpu_usage': QLabel("CPU Usage: 0%"),
            'memory_used': QLabel("Memory Used: 0 GB"),
            'disk_free': QLabel("Disk Free: 0 GB"),
            'processes': QLabel("Running Processes: 0"),
            'boot_time': QLabel("System Uptime: 0h 0m"),
            'temperature': QLabel("CPU Temperature: N/A")
        }
        
        row = 0
        for i, (key, label) in enumerate(self.stats_labels.items()):
            stats_layout.addWidget(label, i // 2, i % 2)
        
        main_layout.addWidget(health_group)
        main_layout.addWidget(stats_group)
        
        # Previous network stats for speed calculation
        self.prev_net_io = psutil.net_io_counters()
        self.last_update = time.time()
        
    def setup_timers(self):
        """Setup timers for real-time updates"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_all_stats)
        self.update_timer.start(1000)  # Update every second
        
    def update_all_stats(self):
        """Update all system statistics"""
        try:
            # CPU Usage
            cpu_percent = psutil.cpu_percent(interval=0.5)
            self.cpu_bar.setValue(int(cpu_percent))
            self.cpu_label.setText(f"💻 CPU: {cpu_percent}%")
            self.cpu_history.append(cpu_percent)
            if len(self.cpu_history) > self.max_history:
                self.cpu_history.pop(0)
            
            # Memory Usage
            memory = psutil.virtual_memory()
            self.memory_bar.setValue(int(memory.percent))
            self.memory_label.setText(f"🧠 RAM: {memory.percent}%")
            self.memory_history.append(memory.percent)
            if len(self.memory_history) > self.max_history:
                self.memory_history.pop(0)
            
            # Disk Usage
            try:
                disk = psutil.disk_usage('/')
                self.disk_bar.setValue(int(disk.percent))
                self.disk_label.setText(f"💾 Disk: {disk.percent}%")
            except:
                self.disk_label.setText("💾 Disk: N/A")
            
            # Network Speed
            current_net_io = psutil.net_io_counters()
            current_time = time.time()
            time_diff = current_time - self.last_update
            
            if time_diff > 0:
                upload_speed = (current_net_io.bytes_sent - self.prev_net_io.bytes_sent) / time_diff / 1024
                download_speed = (current_net_io.bytes_recv - self.prev_net_io.bytes_recv) / time_diff / 1024
                
                self.network_label.setText(f"🌐 Network: ▲{upload_speed:.1f}KB/s ▼{download_speed:.1f}KB/s")
                self.network_history.append((upload_speed, download_speed))
                if len(self.network_history) > self.max_history:
                    self.network_history.pop(0)
            
            self.prev_net_io = current_net_io
            self.last_update = current_time
            
            # Update detailed statistics
            self.update_detailed_stats()
            
            # Update health score
            self.update_health_score(cpu_percent, memory.percent)
            
        except Exception as e:
            print(f"Monitoring error: {e}")
    
    def update_detailed_stats(self):
        """Update the detailed statistics panel"""
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent()
            self.stats_labels['cpu_usage'].setText(f"CPU Usage: {cpu_percent}%")
            
            # Memory usage
            memory = psutil.virtual_memory()
            used_gb = memory.used / (1024 ** 3)
            total_gb = memory.total / (1024 ** 3)
            self.stats_labels['memory_used'].setText(f"Memory: {used_gb:.1f}GB / {total_gb:.1f}GB")
            
            # Disk space
            try:
                disk = psutil.disk_usage('/')
                free_gb = disk.free / (1024 ** 3)
                total_gb = disk.total / (1024 ** 3)
                self.stats_labels['disk_free'].setText(f"Disk Free: {free_gb:.1f}GB / {total_gb:.1f}GB")
            except:
                self.stats_labels['disk_free'].setText("Disk Free: N/A")
            
            # Running processes
            processes = len(psutil.pids())
            self.stats_labels['processes'].setText(f"Processes: {processes}")
            
            # System uptime
            boot_time = psutil.boot_time()
            uptime_seconds = time.time() - boot_time
            uptime_hours = int(uptime_seconds // 3600)
            uptime_minutes = int((uptime_seconds % 3600) // 60)
            self.stats_labels['boot_time'].setText(f"Uptime: {uptime_hours}h {uptime_minutes}m")
            
            # CPU temperature (if available)
            try:
                temps = psutil.sensors_temperatures()
                if 'coretemp' in temps:
                    cpu_temp = temps['coretemp'][0].current
                    self.stats_labels['temperature'].setText(f"CPU Temp: {cpu_temp}°C")
                else:
                    self.stats_labels['temperature'].setText("CPU Temp: N/A")
            except:
                self.stats_labels['temperature'].setText("CPU Temp: N/A")
                
        except Exception as e:
            print(f"Detailed stats error: {e}")
    
    def update_health_score(self, cpu_percent, memory_percent):
        """Calculate and display system health score"""
        try:
            # Simple health calculation (0-100 score)
            health_score = 100 - (cpu_percent * 0.4 + memory_percent * 0.4)
            health_score = max(0, min(100, health_score))
            
            # Determine health status and color
            if health_score >= 80:
                color = "#6bcf7f"  # Green
                status = "Excellent"
                emoji = "💪"
            elif health_score >= 60:
                color = "#ffd93d"  # Yellow
                status = "Good"
                emoji = "👍"
            elif health_score >= 40:
                color = "#ffa85c"  # Orange
                status = "Fair"
                emoji = "⚠️"
            else:
                color = "#ff6b6b"  # Red
                status = "Poor"
                emoji = "🚨"
            
            self.health_label.setText(f"🛡️ System Health: <font color='{color}'>{emoji} {status} ({health_score:.0f}/100)</font>")
            
        except Exception as e:
            self.health_label.setText("🛡️ System Health: Calculating...")
