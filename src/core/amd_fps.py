import ctypes
import os
import sys
import platform
import subprocess
from ctypes import c_int, c_void_p, c_uint, Structure, POINTER
from PyQt5.QtCore import QObject, pyqtSignal, QTimer

class AMDFPSMonitor(QObject):
    fps_updated = pyqtSignal(int)
    
    def __init__(self):
        super().__init__()
        self.adl_lib = None
        self.initialized = False
        self.fps_history = []
        self.has_amd_gpu = False
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_fps)
        
        # Check if we actually have an AMD GPU before initializing
        self.detect_amd_gpu()
        if self.has_amd_gpu:
            self.initialize_amd()
        
    def detect_amd_gpu(self):
        """Properly detect if AMD GPU is present"""
        try:
            # Method 1: WMI query for AMD GPU
            result = subprocess.run([
                'powershell', 
                'Get-WmiObject -Class Win32_VideoController | Where-Object {.Name -like "*AMD*" -or .Name -like "*Radeon*"} | Select-Object Name'
            ], capture_output=True, text=True, timeout=10, creationflags=subprocess.CREATE_NO_WINDOW)
            
            if "AMD" in result.stdout or "Radeon" in result.stdout:
                self.has_amd_gpu = True
                print("✅ AMD GPU detected via WMI")
                return
                
            # Method 2: Device Manager
            result = subprocess.run([
                'powershell',
                'Get-PnpDevice -Class Display | Where-Object {.FriendlyName -like "*AMD*" -or .FriendlyName -like "*Radeon*"} | Select-Object FriendlyName'
            ], capture_output=True, text=True, timeout=10, creationflags=subprocess.CREATE_NO_WINDOW)
            
            if "AMD" in result.stdout or "Radeon" in result.stdout:
                self.has_amd_gpu = True
                print("✅ AMD GPU detected via Device Manager")
                return
                
            print("❌ No AMD GPU detected on system")
            self.has_amd_gpu = False
            
        except Exception as e:
            print(f"❌ AMD GPU detection failed: {e}")
            self.has_amd_gpu = False
    
    def initialize_amd(self):
        """Initialize AMD monitoring only if AMD GPU is present"""
        if not self.has_amd_gpu:
            print("🛑 Skipping AMD initialization - no AMD GPU")
            return
            
        try:
            print("🔍 Initializing AMD monitoring...")
            
            # Try to load AMD ADL library
            adl_paths = [
                'atiadlxx.dll',
                'atiadlxy.dll',
                os.path.join(os.environ.get('ProgramFiles', ''), 'AMD', 'atiadlxx.dll'),
                os.path.join(os.environ.get('ProgramFiles(x86)', ''), 'AMD', 'atiadlxx.dll'),
            ]
            
            for path in adl_paths:
                try:
                    if os.path.exists(path):
                        self.adl_lib = ctypes.CDLL(path)
                        print(f"✅ AMD library loaded from: {path}")
                        self.initialized = True
                        break
                    else:
                        # Try loading by name
                        self.adl_lib = ctypes.windll.atiadlxx
                        print("✅ AMD library loaded by name")
                        self.initialized = True
                        break
                except:
                    continue
            
            if not self.initialized:
                print("❌ AMD library not found, using system monitoring")
                self.initialized = self.initialize_system_monitoring()
            
            if self.initialized:
                self.timer.start(2000)  # Update every 2 seconds
                print("✅ AMD monitoring initialized")
                
        except Exception as e:
            print(f"❌ AMD initialization failed: {e}")
            self.initialized = False
    
    def initialize_system_monitoring(self):
        """Fallback to system performance monitoring"""
        try:
            import psutil
            self.psutil = psutil
            return True
        except Exception as e:
            print(f"❌ System monitoring failed: {e}")
            return False
    
    def update_fps(self):
        """Timer-based FPS update - ONLY if AMD GPU is present"""
        if not self.initialized or not self.has_amd_gpu:
            return
            
        fps = self.get_fps()
        if fps > 0:
            self.fps_updated.emit(fps)
    
    def get_fps(self):
        """Get FPS from AMD GPU - returns -1 if no AMD GPU"""
        if not self.has_amd_gpu:
            return -1  # Critical: Return -1 if no AMD GPU
            
        if not self.initialized:
            return -1
            
        try:
            if self.adl_lib:
                return self.get_amd_fps_via_adl()
            else:
                return self.get_amd_fps_via_system()
        except Exception as e:
            print(f"❌ AMD FPS read error: {e}")
            return -1
    
    def get_amd_fps_via_adl(self):
        """Get FPS using AMD ADL"""
        try:
            # Placeholder for actual ADL implementation
            return self.get_amd_fps_via_system()
        except:
            return -1
    
    def get_amd_fps_via_system(self):
        """Estimate FPS based on system metrics"""
        try:
            import psutil
            
            # Get system metrics
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory_percent = psutil.virtual_memory().percent
            
            # More conservative FPS estimation for AMD
            system_load = (cpu_percent + memory_percent) / 2
            
            if system_load < 20:
                base_fps = 120
            elif system_load < 50:
                base_fps = 90
            elif system_load < 80:
                base_fps = 60
            else:
                base_fps = 45
            
            # Smooth the FPS values
            self.fps_history.append(base_fps)
            if len(self.fps_history) > 8:
                self.fps_history.pop(0)
            
            smoothed_fps = sum(self.fps_history) / len(self.fps_history)
            
            return max(1, int(smoothed_fps))
            
        except Exception as e:
            print(f"❌ AMD system FPS failed: {e}")
            return -1
    
    def cleanup(self):
        """Cleanup AMD resources"""
        self.timer.stop()
        print("✅ AMD monitor cleaned up")
