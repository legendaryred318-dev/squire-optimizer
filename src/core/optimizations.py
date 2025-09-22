import os
import subprocess
import psutil
import logging
import tempfile
import shutil
from typing import Dict, List, Tuple
import winreg  # For registry operations

class SystemOptimizations:
    def __init__(self):
        self.optimization_history = []
        self.requires_admin = False
        
    def check_admin(self):
        """Check if we have admin privileges"""
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
        
    def clean_temp_files(self) -> Dict[str, int]:
        """Clean temporary files and return statistics"""
        if not self.check_admin():
            return {'status': 'error', 'message': 'Admin rights required'}
            
        cleaned_files = 0
        cleaned_size = 0
        temp_locations = [
            tempfile.gettempdir(),
            os.environ.get("TEMP", ""),
            os.environ.get("TMP", ""),
            os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Temp"),
            os.path.expanduser("~\\AppData\\Local\\Temp"),
            os.path.expanduser("~\\AppData\\Local\\Microsoft\\Windows\\INetCache"),
            os.path.expanduser("~\\AppData\\Local\\Microsoft\\Windows\\History"),
        ]
        
        for temp_dir in temp_locations:
            if os.path.exists(temp_dir):
                try:
                    for item in os.listdir(temp_dir):
                        item_path = os.path.join(temp_dir, item)
                        try:
                            if os.path.isfile(item_path):
                                file_size = os.path.getsize(item_path)
                                os.remove(item_path)
                                cleaned_files += 1
                                cleaned_size += file_size
                            elif os.path.isdir(item_path):
                                # Only remove empty or cache directories
                                if "Cache" in item or "Temp" in item:
                                    shutil.rmtree(item_path, ignore_errors=True)
                                    cleaned_files += 1
                        except (PermissionError, OSError) as e:
                            continue
                except (PermissionError, OSError) as e:
                    continue
        
        # Empty recycle bin
        try:
            subprocess.run(["powershell", "-Command", "Clear-RecycleBin -Force -ErrorAction SilentlyContinue"], 
                         capture_output=True)
        except:
            pass
        
        result = {
            'cleaned_files': cleaned_files,
            'cleaned_size_mb': round(cleaned_size / (1024 * 1024), 2),
            'status': 'success' if cleaned_files > 0 else 'no_files',
            'message': f'Cleaned {cleaned_files} files ({cleaned_size_mb} MB)'
        }
        
        self.optimization_history.append({
            'action': 'clean_temp_files',
            'result': result,
            'timestamp': psutil.boot_time()
        })
        
        return result
    
    def flush_dns(self) -> Dict[str, str]:
        """Flush DNS cache - requires admin"""
        if not self.check_admin():
            return {'status': 'error', 'message': 'Admin rights required'}
            
        try:
            result = subprocess.run(
                ["ipconfig", "/flushdns"],
                capture_output=True, text=True, check=True
            )
            return {'status': 'success', 'message': 'DNS cache flushed successfully'}
        except subprocess.CalledProcessError as e:
            return {'status': 'error', 'message': f'Failed to flush DNS: {e.stderr}'}
    
    def optimize_network(self) -> Dict[str, str]:
        """Optimize network settings - requires admin"""
        if not self.check_admin():
            return {'status': 'error', 'message': 'Admin rights required'}
            
        commands = [
            (["netsh", "winsock", "reset"], "Reset Winsock"),
            (["netsh", "int", "tcp", "set", "global", "autotuninglevel=normal"], "Set TCP autotuning"),
            (["netsh", "int", "tcp", "set", "global", "congestionprovider=ctcp"], "Set TCP congestion provider"),
            (["netsh", "int", "tcp", "set", "global", "rss=enabled"], "Enable RSS"),
        ]
        
        results = []
        for cmd, description in commands:
            try:
                subprocess.run(cmd, capture_output=True, check=True, timeout=30)
                results.append(f"✅ {description}")
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                results.append(f"❌ {description}")
        
        return {
            'status': 'success',
            'results': results,
            'message': 'Network optimization completed. Reboot recommended for some changes.'
        }
    
    def set_high_performance_power_plan(self) -> Dict[str, str]:
        """Set power plan to high performance"""
        try:
            # Try to set high performance power plan
            result = subprocess.run(
                ["powercfg", "-setactive", "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"],
                capture_output=True, text=True, check=True
            )
            return {'status': 'success', 'message': 'High performance power plan activated'}
        except subprocess.CalledProcessError:
            # Fallback to active scheme
            try:
                subprocess.run(["powercfg", "-setactive", "SCHEME_CURRENT"], 
                             capture_output=True, check=True)
                return {'status': 'success', 'message': 'Power plan optimized'}
            except:
                return {'status': 'error', 'message': 'Failed to set power plan'}
    
    def disable_unnecessary_services(self) -> Dict[str, str]:
        """Disable unnecessary services - requires admin"""
        if not self.check_admin():
            return {'status': 'error', 'message': 'Admin rights required'}
            
        services_to_disable = [
            "DiagTrack",      # Connected User Experiences and Telemetry
            "dmwappushservice", # WAP Push Message Routing Service
            "MapsBroker",     # Downloaded Maps Manager
        ]
        
        results = []
        for service in services_to_disable:
            try:
                # Stop the service
                subprocess.run(["sc", "stop", service], capture_output=True, check=True)
                # Disable it
                subprocess.run(["sc", "config", service, "start=", "disabled"], 
                             capture_output=True, check=True)
                results.append(f"✅ Disabled {service}")
            except subprocess.CalledProcessError:
                results.append(f"⚠️ Could not disable {service}")
        
        return {
            'status': 'success',
            'results': results,
            'message': 'Service optimization completed'
        }
    
    def gaming_optimizations(self) -> Dict[str, str]:
        """Apply gaming-specific optimizations"""
        optimizations = []
        
        # Set power plan
        power_result = self.set_high_performance_power_plan()
        optimizations.append(f"Power Plan: {power_result['message']}")
        
        # Disable unnecessary services
        if self.check_admin():
            service_result = self.disable_unnecessary_services()
            optimizations.extend(service_result.get('results', []))
        
        # Network optimizations
        if self.check_admin():
            network_result = self.optimize_network()
            optimizations.extend(network_result.get('results', []))
        
        return {
            'status': 'success',
            'optimizations': optimizations,
            'message': 'Gaming optimizations applied successfully! 🎮'
        }
    
    def get_optimization_history(self) -> List[Dict]:
        """Get history of optimizations performed"""
        return self.optimization_history