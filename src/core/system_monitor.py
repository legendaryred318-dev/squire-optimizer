import psutil
import platform
from datetime import datetime
from typing import Dict, List, Any
import logging

# Import with graceful fallback
from utils.helpers import safe_import, GPU_AVAILABLE

# Try to import GPUtil if available
if GPU_AVAILABLE:
    try:
        import GPUtil
    except ImportError:
        GPU_AVAILABLE = False

class SystemMonitor:
    def __init__(self):
        self.cpu_usage = 0
        self.memory_usage = 0
        self.disk_usage = 0
        self.network_stats = {}
        self.gpu_info = {}
        
    def get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information with graceful fallbacks"""
        try:
            # CPU Information
            cpu_freq = psutil.cpu_freq()
            cpu_info = {
                'physical_cores': psutil.cpu_count(logical=False) or 1,
                'total_cores': psutil.cpu_count(logical=True) or 1,
                'max_frequency': cpu_freq.max if cpu_freq else 'N/A',
                'current_frequency': cpu_freq.current if cpu_freq else 'N/A',
                'cpu_usage': psutil.cpu_percent(interval=1),
            }
            
            # Memory Information
            virtual_memory = psutil.virtual_memory()
            memory_info = {
                'total': virtual_memory.total,
                'available': virtual_memory.available,
                'used': virtual_memory.used,
                'percentage': virtual_memory.percent,
            }
            
            # Disk Information
            disk_info = {}
            for partition in psutil.disk_partitions():
                try:
                    usage = psutil.disk_usage(partition.mountpoint)
                    disk_info[partition.mountpoint] = {
                        'total': usage.total,
                        'used': usage.used,
                        'free': usage.free,
                        'percent': usage.percent,
                    }
                except (PermissionError, OSError):
                    continue
            
            # Network Information
            net_info = psutil.net_io_counters()
            network_info = {
                'bytes_sent': net_info.bytes_sent,
                'bytes_recv': net_info.bytes_recv,
                'packets_sent': net_info.packets_sent,
                'packets_recv': net_info.packets_recv,
            }
            
            # GPU Information (if available)
            gpu_info = self._get_gpu_info() if GPU_AVAILABLE else []
            
            # System Information
            system_info = {
                'os': platform.system(),
                'os_version': platform.version(),
                'os_release': platform.release(),
                'architecture': platform.architecture()[0] if hasattr(platform, 'architecture') else 'N/A',
                'hostname': platform.node(),
                'boot_time': datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S"),
            }
            
            return {
                'cpu': cpu_info,
                'memory': memory_info,
                'disk': disk_info,
                'network': network_info,
                'gpu': gpu_info,
                'system': system_info,
                'timestamp': datetime.now().isoformat(),
            }
            
        except Exception as e:
            logging.error(f"Error getting system info: {e}")
            # Return minimal info instead of crashing
            return self._get_minimal_info()
    
    def _get_minimal_info(self) -> Dict[str, Any]:
        """Get minimal system information as fallback"""
        return {
            'cpu': {'cpu_usage': psutil.cpu_percent()},
            'memory': {'percentage': psutil.virtual_memory().percent},
            'system': {'os': 'Windows', 'hostname': 'Unknown'},
        }
    
    def _get_gpu_info(self) -> List[Dict[str, Any]]:
        """Get GPU information if available"""
        if not GPU_AVAILABLE:
            return []
            
        try:
            gpus = GPUtil.getGPUs()
            gpu_info = []
            
            for gpu in gpus:
                gpu_info.append({
                    'id': gpu.id,
                    'name': gpu.name,
                    'load': gpu.load * 100,
                    'memory_total': gpu.memoryTotal,
                    'memory_used': gpu.memoryUsed,
                    'memory_free': gpu.memoryFree,
                    'temperature': gpu.temperature,
                })
            
            return gpu_info
        except Exception as e:
            logging.warning(f"Could not get GPU info: {e}")
            return []
    
    def get_running_processes(self, sort_by='cpu_percent', limit=20):
        """Get list of running processes with error handling"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
                try:
                    processes.append(proc.info)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Sort and limit
            if sort_by == 'cpu_percent':
                processes.sort(key=lambda x: x.get('cpu_percent', 0) or 0, reverse=True)
            elif sort_by == 'memory_percent':
                processes.sort(key=lambda x: x.get('memory_percent', 0) or 0, reverse=True)
            
            return processes[:limit]
        except Exception as e:
            logging.error(f"Error getting processes: {e}")
            return []