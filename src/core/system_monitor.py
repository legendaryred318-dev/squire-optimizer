import psutil
import platform
from datetime import datetime
from typing import Dict, List, Any
import logging

class SystemMonitor:
    def __init__(self):
        self.cpu_usage = 0
        self.memory_usage = 0
        self.disk_usage = 0
        self.network_stats = {}
        
    def get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information"""
        try:
            # CPU Information
            cpu_freq = psutil.cpu_freq()
            cpu_info = {
                'physical_cores': psutil.cpu_count(logical=False) or 1,
                'total_cores': psutil.cpu_count(logical=True) or 1,
                'max_frequency': f"{cpu_freq.max:.1f} MHz" if cpu_freq else 'N/A',
                'current_frequency': f"{cpu_freq.current:.1f} MHz" if cpu_freq else 'N/A',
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
                'system': system_info,
                'timestamp': datetime.now().isoformat(),
            }
            
        except Exception as e:
            logging.error(f"Error getting system info: {e}")
            return self._get_minimal_info()
    
    def _get_minimal_info(self) -> Dict[str, Any]:
        """Get minimal system information as fallback"""
        return {
            'cpu': {'cpu_usage': psutil.cpu_percent()},
            'memory': {'percentage': psutil.virtual_memory().percent},
            'system': {'os': 'Windows', 'hostname': 'Unknown'},
        }
    
    def get_basic_system_info(self):
        """Get basic system info that's guaranteed to work"""
        try:
            return {
                'cpu': {
                    'cpu_usage': psutil.cpu_percent(interval=1),
                    'physical_cores': psutil.cpu_count(logical=False) or 1,
                    'total_cores': psutil.cpu_count(logical=True) or 1,
                },
                'memory': {
                    'percentage': psutil.virtual_memory().percent,
                    'used_gb': round(psutil.virtual_memory().used / (1024**3), 1),
                    'total_gb': round(psutil.virtual_memory().total / (1024**3), 1),
                },
                'system': {
                    'os': 'Windows',
                    'status': 'Normal'
                }
            }
        except Exception as e:
            # Fallback that always works
            return {
                'cpu': {'cpu_usage': 0},
                'memory': {'percentage': 0},
                'system': {'os': 'Windows', 'status': 'Basic mode'}
            }

    def get_running_processes(self, sort_by='cpu_percent', limit=20):
        """Get list of running processes"""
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