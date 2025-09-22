from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont
import psutil

class SystemMonitorWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.setup_timer()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # CPU Monitor
        cpu_layout = QHBoxLayout()
        self.cpu_label = QLabel("CPU: 0%")
        self.cpu_bar = QProgressBar()
        self.cpu_bar.setMaximum(100)
        cpu_layout.addWidget(QLabel("💻 CPU:"))
        cpu_layout.addWidget(self.cpu_bar)
        cpu_layout.addWidget(self.cpu_label)
        
        # Memory Monitor
        memory_layout = QHBoxLayout()
        self.memory_label = QLabel("RAM: 0%")
        self.memory_bar = QProgressBar()
        self.memory_bar.setMaximum(100)
        memory_layout.addWidget(QLabel("🧠 RAM:"))
        memory_layout.addWidget(self.memory_bar)
        memory_layout.addWidget(self.memory_label)
        
        # Disk Monitor
        disk_layout = QHBoxLayout()
        self.disk_label = QLabel("Disk: 0%")
        self.disk_bar = QProgressBar()
        self.disk_bar.setMaximum(100)
        disk_layout.addWidget(QLabel("💾 Disk:"))
        disk_layout.addWidget(self.disk_bar)
        disk_layout.addWidget(self.disk_label)
        
        layout.addLayout(cpu_layout)
        layout.addLayout(memory_layout)
        layout.addLayout(disk_layout)
        
    def setup_timer(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(1000)  # Update every second
        
    def update_stats(self):
        # CPU
        cpu_percent = psutil.cpu_percent()
        self.cpu_bar.setValue(int(cpu_percent))
        self.cpu_label.setText(f"{cpu_percent}%")
        
        # Memory
        memory = psutil.virtual_memory()
        self.memory_bar.setValue(int(memory.percent))
        self.memory_label.setText(f"{memory.percent}%")
        
        # Disk
        disk = psutil.disk_usage('/')
        self.disk_bar.setValue(int(disk.percent))
        self.disk_label.setText(f"{disk.percent}%")