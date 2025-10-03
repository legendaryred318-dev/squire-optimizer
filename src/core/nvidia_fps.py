import ctypes
from ctypes import c_uint, c_void_p
from PyQt5.QtCore import QObject, pyqtSignal


class NVIDIAFPSMonitor(QObject):
    fps_updated = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.nvml_lib = None
        self.device_handle = None
        self.initialized = False
        self.initialize_nvml()

    def initialize_nvml(self):
        """Initialize NVIDIA Management Library (simplified)."""
        try:
            self.nvml_lib = ctypes.windll.nvml
            result = self.nvml_lib.nvmlInit()
            if result != 0:
                raise Exception(f"NVML init failed: {result}")

            # Get first GPU handle
            count = c_uint(0)
            self.nvml_lib.nvmlDeviceGetCount(ctypes.byref(count))
            if count.value == 0:
                raise Exception("No NVIDIA GPUs found")

            handle = c_void_p()
            self.nvml_lib.nvmlDeviceGetHandleByIndex(0, ctypes.byref(handle))
            self.device_handle = handle
            self.initialized = True
            print("✅ NVIDIA GPU detected and NVML initialized")
        except Exception as e:
            print(f"❌ NVIDIA initialization failed: {e}")
            self.nvml_lib = None
            self.initialized = False

    def get_fps(self):
        """Estimate FPS from GPU utilization (approximation)."""
        if not self.nvml_lib or not self.device_handle:
            return -1
        try:
            class Utilization(ctypes.Structure):
                _fields_ = [("gpu", c_uint), ("memory", c_uint)]

            util = Utilization()
            self.nvml_lib.nvmlDeviceGetUtilizationRates(self.device_handle, ctypes.byref(util))
            gpu_util = util.gpu
            estimated_fps = int((gpu_util / 100.0) * 144)
            return max(30, estimated_fps)
        except Exception as e:
            print(f"❌ NVIDIA FPS read error: {e}")
            return -1

    def cleanup(self):
        try:
            if self.nvml_lib:
                self.nvml_lib.nvmlShutdown()
        except Exception:
            pass
import ctypes
import os
import sys
from ctypes import c_uint, c_void_p, Structure
from PyQt5.QtCore import QObject, pyqtSignal, QTimer

class NVIDIAFPSMonitor(QObject):
    fps_updated = pyqtSignal(int)
    
    def __init__(self):
        super().__init__()
        self.nvml_lib = None
        self.device_handle = None
        self.fps_history = []
        self.initialized = False
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_fps)
        self.initialize_nvml()
        
    def initialize_nvml(self):
        """Initialize NVIDIA Management Library with robust error handling"""
        try:
            # Try multiple possible NVML library paths
            nvml_paths = [
                'nvml.dll',  # Standard path
                os.path.join(os.environ.get('ProgramFiles', ''), 'NVIDIA Corporation', 'NVSMI', 'nvml.dll'),
                os.path.join(os.environ.get('SystemRoot', ''), 'System32', 'nvml.dll')
            ]
            
            for path in nvml_paths:
                try:
                    if os.path.exists(path):
                        self.nvml_lib = ctypes.WinDLL(path)
                        print(f"✅ NVIDIA library loaded from: {path}")
                        break
                    else:
                        # Try loading by name only (relies on PATH)
                        self.nvml_lib = ctypes.windll.nvml
                        print("✅ NVIDIA library loaded by name")
                        break
                except Exception as e:
                    continue
            else:
                print("❌ NVIDIA library not found")
                return
            
            # Define NVML function signatures
            self.nvml_lib.nvmlInit_v2.argtypes = []
            self.nvml_lib.nvmlInit_v2.restype = ctypes.c_int
            
            self.nvml_lib.nvmlShutdown.argtypes = []
            self.nvml_lib.nvmlShutdown.restype = ctypes.c_int
            
            self.nvml_lib.nvmlDeviceGetCount.argtypes = [ctypes.POINTER(ctypes.c_uint)]
            self.nvml_lib.nvmlDeviceGetCount.restype = ctypes.c_int
            
            self.nvml_lib.nvmlDeviceGetHandleByIndex.argtypes = [ctypes.c_uint, ctypes.POINTER(ctypes.c_void_p)]
            self.nvml_lib.nvmlDeviceGetHandleByIndex.restype = ctypes.c_int
            
            # Define UtilizationRates structure
            class UtilizationRates(Structure):
                _fields_ = [
                    ("gpu", ctypes.c_uint),    # GPU utilization
                    ("memory", ctypes.c_uint), # Memory utilization
                ]
            
            self.UtilizationRates = UtilizationRates
            self.nvml_lib.nvmlDeviceGetUtilizationRates.argtypes = [ctypes.c_void_p, ctypes.POINTER(UtilizationRates)]
            self.nvml_lib.nvmlDeviceGetUtilizationRates.restype = ctypes.c_int
            
            # Initialize NVML
            result = self.nvml_lib.nvmlInit_v2()
            if result != 0:
                error_msg = self.get_nvml_error_string(result)
                raise Exception(f"NVML init failed: {error_msg} (code: {result})")
            
            # Get device count
            device_count = c_uint(0)
            result = self.nvml_lib.nvmlDeviceGetCount(ctypes.byref(device_count))
            if result != 0:
                raise Exception(f"Failed to get device count: {result}")
            
            if device_count.value == 0:
                print("❌ No NVIDIA GPU devices found")
                return
            
            # Get handle for first GPU
            handle = c_void_p()
            result = self.nvml_lib.nvmlDeviceGetHandleByIndex(0, ctypes.byref(handle))
            if result != 0:
                raise Exception(f"Failed to get device handle: {result}")
            
            self.device_handle = handle
            self.initialized = True
            
            # Get GPU name for verification
            try:
                self.nvml_lib.nvmlDeviceGetName.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint]
                self.nvml_lib.nvmlDeviceGetName.restype = ctypes.c_int
                
                name_buffer = ctypes.create_string_buffer(64)
                result = self.nvml_lib.nvmlDeviceGetName(handle, name_buffer, ctypes.sizeof(name_buffer))
                if result == 0:
                    gpu_name = name_buffer.value.decode('utf-8')
                    print(f"✅ NVIDIA GPU detected: {gpu_name}")
                else:
                    print("✅ NVIDIA GPU detected (unknown model)")
            except:
                print("✅ NVIDIA GPU detected (model unknown)")
            
            # Start monitoring
            self.timer.start(500)  # Update every 500ms
            
        except Exception as e:
            print(f"❌ NVIDIA initialization failed: {e}")
            self.nvml_lib = None
    
    def get_nvml_error_string(self, error_code):
        """Convert NVML error code to string"""
        try:
            self.nvml_lib.nvmlErrorString.argtypes = [ctypes.c_int]
            self.nvml_lib.nvmlErrorString.restype = ctypes.c_char_p
            
            error_str = self.nvml_lib.nvmlErrorString(error_code)
            return error_str.decode('utf-8') if error_str else f"Unknown error {error_code}"
        except:
            return f"Error {error_code}"
    
    def update_fps(self):
        """Timer-based FPS update"""
        if not self.initialized:
            return
        
        fps = self.get_fps()
        if fps > 0:
            self.fps_updated.emit(fps)
            
    def get_gpu_utilization(self):
        """Get GPU utilization percentage"""
        if not self.nvml_lib or not self.device_handle:
            return -1
            
        try:
            # Create structure for utilization rates
            class Utilization(ctypes.Structure):
                _fields_ = [("gpu", c_uint), ("memory", c_uint)]
            
            utilization = Utilization()
            result = self.nvml_lib.nvmlDeviceGetUtilizationRates(
                self.device_handle, ctypes.byref(utilization)
            )
            
            if result == 0:
                return utilization.gpu
            else:
                return -1
                
        except Exception as e:
            print(f"❌ NVIDIA utilization read error: {e}")
            return -1
            
    def get_gpu_temperature(self):
        """Get GPU temperature"""
        if not self.nvml_lib or not self.device_handle:
            return -1
            
        try:
            temp = c_uint()
            result = self.nvml_lib.nvmlDeviceGetTemperature(
                self.device_handle, 0, ctypes.byref(temp)  # 0 = GPU temperature
            )
            
            if result == 0:
                return temp.value
            else:
                return -1
                
        except Exception as e:
            print(f"❌ NVIDIA temperature read error: {e}")
            return -1
            
    def get_gpu_memory_info(self):
        """Get GPU memory information"""
        if not self.nvml_lib or not self.device_handle:
            return None
            
        try:
            class MemoryInfo(ctypes.Structure):
                _fields_ = [
                    ("total", c_ulong),
                    ("free", c_ulong),
                    ("used", c_ulong)
                ]
            
            memory_info = MemoryInfo()
            result = self.nvml_lib.nvmlDeviceGetMemoryInfo(
                self.device_handle, ctypes.byref(memory_info)
            )
            
            if result == 0:
                return {
                    'total': memory_info.total,
                    'free': memory_info.free,
                    'used': memory_info.used
                }
            else:
                return None
                
        except Exception as e:
            print(f"❌ NVIDIA memory read error: {e}")
            return None
            
    def get_fps(self):
        """Get estimated FPS from NVIDIA GPU utilization"""
        if not self.initialized or not self.device_handle:
            return -1
        
        try:
            # Get GPU utilization rates
            utilization = self.UtilizationRates()
            result = self.nvml_lib.nvmlDeviceGetUtilizationRates(self.device_handle, ctypes.byref(utilization))
            
            if result != 0:
                return -1
            
            gpu_util = utilization.gpu
            
            # Enhanced FPS estimation algorithm
            if gpu_util < 2:  # Idle state
                estimated_fps = 30
            elif gpu_util < 10:  # Very light load (menus, desktop)
                estimated_fps = 60
            elif gpu_util < 40:  # Light gaming
                estimated_fps = 80 + (gpu_util - 10) * 1.2
            elif gpu_util < 70:  # Medium gaming
                estimated_fps = 116 + (gpu_util - 40) * 0.8
            elif gpu_util < 90:  # Heavy gaming
                estimated_fps = 140 + (gpu_util - 70) * 0.5
            else:  # Maximum load
                estimated_fps = 150 + (gpu_util - 90) * 0.2
            
            # Smooth the FPS values using moving average
            self.fps_history.append(estimated_fps)
            if len(self.fps_history) > 10:
                self.fps_history.pop(0)
            
            smoothed_fps = sum(self.fps_history) / len(self.fps_history)
            
            return max(1, int(smoothed_fps))
            
        except Exception as e:
            print(f"❌ NVIDIA FPS read error: {e}")
            return -1
            
    def start_monitoring(self, interval_ms=500):
        """Start continuous FPS monitoring"""
        if not self.nvml_lib or not self.device_handle:
            return False
            
        self.monitoring = True
        self.monitor_timer = QTimer()
        self.monitor_timer.timeout.connect(self.monitor_fps)
        self.monitor_timer.start(interval_ms)
        print("🎮 NVIDIA FPS monitoring started")
        return True
        
    def stop_monitoring(self):
        """Stop FPS monitoring"""
        self.monitoring = False
        if self.monitor_timer:
            self.monitor_timer.stop()
            self.monitor_timer = None
        print("🛑 NVIDIA FPS monitoring stopped")
        
    def monitor_fps(self):
        """Monitor FPS and emit signal"""
        if not self.monitoring:
            return
            
        fps = self.get_fps()
        if fps > 0:
            self.fps_updated.emit(fps)
            
    def get_gpu_info(self):
        """Get comprehensive GPU information"""
        if not self.nvml_lib or not self.device_handle:
            return None
            
        try:
            info = {}
            
            # Device name
            name_buffer = ctypes.create_string_buffer(64)
            self.nvml_lib.nvmlDeviceGetName(self.device_handle, name_buffer, 64)
            info['name'] = name_buffer.value.decode('utf-8')
            
            # Driver version
            version_buffer = ctypes.create_string_buffer(80)
            self.nvml_lib.nvmlSystemGetDriverVersion(version_buffer, 80)
            info['driver_version'] = version_buffer.value.decode('utf-8')
            
            # Utilization
            info['utilization'] = self.get_gpu_utilization()
            
            # Temperature
            info['temperature'] = self.get_gpu_temperature()
            
            # Memory info
            info['memory'] = self.get_gpu_memory_info()
            
            return info
            
        except Exception as e:
            print(f"❌ NVIDIA info read error: {e}")
            return None
            
    def cleanup(self):
        """Cleanup NVML resources"""
        self.timer.stop()
        
        if self.nvml_lib and self.initialized:
            try:
                self.nvml_lib.nvmlShutdown()
                self.initialized = False
                print("✅ NVIDIA monitor cleaned up")
            except Exception as e:
                print(f"❌ NVIDIA cleanup error: {e}")
