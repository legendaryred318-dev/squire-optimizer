import subprocess
import re
from PyQt5.QtCore import QObject, pyqtSignal, QTimer

class IntelFPSMonitor(QObject):
    fps_updated = pyqtSignal(int)
    
    def __init__(self):
        super().__init__()
        self.intel_gpu_detected = False
        self.fps_history = []
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_fps)
        self.detect_intel_gpu()
        
    def detect_intel_gpu(self):
        """Detect Intel GPU using multiple detection methods"""
        detection_methods = [
            self.detect_via_wmi,
            self.detect_via_pnpdevice,
            self.detect_via_dxdiag
        ]
        
        for method in detection_methods:
            if method():
                self.intel_gpu_detected = True
                self.timer.start(500)  # Update every 500ms
                return
        
        print("❌ No Intel GPU detected")
    
    def detect_via_wmi(self):
        """Detect Intel GPU via WMI"""
        try:
            result = subprocess.run([
                'powershell', 
                'Get-WmiObject -Class Win32_VideoController | Where-Object {$_.Name -like "*Intel*"} | Select-Object Name'
            ], capture_output=True, text=True, timeout=10, creationflags=subprocess.CREATE_NO_WINDOW)
            
            if "Intel" in result.stdout and "Name" in result.stdout:
                lines = result.stdout.split('\n')
                for line in lines:
                    if "Intel" in line and not line.strip().startswith('-'):
                        gpu_name = line.strip()
                        print(f"✅ Intel GPU detected via WMI: {gpu_name}")
                        return True
            return False
        except:
            return False
    
    def detect_via_pnpdevice(self):
        """Detect Intel GPU via PnpDevice"""
        try:
            result = subprocess.run([
                'powershell',
                'Get-PnpDevice -Class Display -Status OK | Where-Object {$_.FriendlyName -like "*Intel*"} | Select-Object FriendlyName'
            ], capture_output=True, text=True, timeout=10, creationflags=subprocess.CREATE_NO_WINDOW)
            
            if "Intel" in result.stdout:
                print("✅ Intel GPU detected via PnpDevice")
                return True
            return False
        except:
            return False
    
    def detect_via_dxdiag(self):
        """Detect Intel GPU via dxdiag (fallback)"""
        try:
            result = subprocess.run([
                'powershell',
                'dxdiag /t dxdiag_output.txt; Get-Content dxdiag_output.txt | Select-String "Intel"; Remove-Item dxdiag_output.txt'
            ], capture_output=True, text=True, timeout=15, creationflags=subprocess.CREATE_NO_WINDOW)
            
            if "Intel" in result.stdout:
                print("✅ Intel GPU detected via dxdiag")
                return True
            return False
        except:
            return False
    
    def update_fps(self):
        """Timer-based FPS update"""
        if not self.intel_gpu_detected:
            return
        
        fps = self.get_fps()
        if fps > 0:
            self.fps_updated.emit(fps)
    
    def get_fps(self):
        """Get FPS estimation for Intel integrated graphics"""
        if not self.intel_gpu_detected:
            return -1
        
        try:
            import psutil
            
            # Comprehensive system metrics for Intel integrated graphics
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            memory_used_gb = memory.used / (1024 ** 3)
            memory_available_gb = memory.available / (1024 ** 3)
            
            # Intel-specific performance characteristics
            base_fps = 60  # Base for Intel HD graphics
            
            # Memory pressure is critical for integrated graphics
            memory_pressure = 0
            if memory_used_gb > 6:  # High memory usage penalty
                memory_pressure = (memory_used_gb - 6) * 8
            elif memory_available_gb < 2:  # Low available memory penalty
                memory_pressure = (2 - memory_available_gb) * 10
            
            # CPU load penalty (integrated graphics share CPU resources)
            cpu_penalty = cpu_percent * 0.7
            
            # Memory percentage penalty
            memory_percent_penalty = memory_percent * 0.4
            
            # Total performance penalty
            total_penalty = memory_pressure + cpu_penalty + memory_percent_penalty
            
            # Calculate estimated FPS
            estimated_fps = max(1, base_fps - total_penalty)
            
            # Apply Intel-specific optimizations
            if cpu_percent < 30 and memory_percent < 60:
                estimated_fps = min(estimated_fps * 1.2, 90)  # Boost for good conditions
            
            # Smooth the FPS values
            self.fps_history.append(estimated_fps)
            if len(self.fps_history) > 15:  # Larger window for stability
                self.fps_history.pop(0)
            
            smoothed_fps = sum(self.fps_history) / len(self.fps_history)
            
            return int(smoothed_fps)
            
        except Exception as e:
            print(f"❌ Intel FPS estimation failed: {e}")
            return -1
    
    def cleanup(self):
        """Cleanup resources"""
        self.timer.stop()
        print("✅ Intel monitor cleaned up")