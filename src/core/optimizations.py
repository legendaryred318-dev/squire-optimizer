import os
import subprocess
import psutil
import logging
from typing import Dict, List

class SystemOptimizations:
    def __init__(self):
        self.optimization_history = []
        
    def clean_temp_files(self) -> Dict[str, int]:
        """Clean temporary files and return statistics"""
        cleaned_files = 0
        cleaned_size = 0
        
        temp_dirs = [
            os.environ.get("TEMP", ""),
            os.environ.get("TMP", ""),
            os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Temp"),
            os.path.expanduser("~\\AppData\\Local\\Temp")
        ]
        
        for temp_dir in temp_dirs:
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
                        except (PermissionError, OSError):
                            continue
                except (PermissionError, OSError):
                    continue
        
        result = {
            'cleaned_files': cleaned_files,
            'cleaned_size': cleaned_size,
            'status': 'success' if cleaned_files > 0 else 'no_files'
        }
        
        self.optimization_history.append({
            'action': 'clean_temp_files',
            'result': result,
            'timestamp': psutil.boot_time()
        })
        
        return result
    
    def flush_dns(self) -> Dict[str, str]:
        """Flush DNS cache"""
        try:
            result = subprocess.run(
                ["ipconfig", "/flushdns"],
                capture_output=True, text=True, check=True
            )
            return {'status': 'success', 'message': 'DNS cache flushed successfully'}
        except subprocess.CalledProcessError as e:
            return {'status': 'error', 'message': f'Failed to flush DNS: {e.stderr}'}
    
    def optimize_network(self) -> Dict[str, str]:
        """Optimize network settings"""
        commands = [
            ["netsh", "winsock", "reset"],
            ["netsh", "int", "tcp", "set", "global", "autotuninglevel=normal"],
            ["netsh", "int", "tcp", "set", "global", "congestionprovider=ctcp"]
        ]
        
        results = []
        for cmd in commands:
            try:
                subprocess.run(cmd, capture_output=True, check=True)
                results.append(f"{cmd[0]}: success")
            except subprocess.CalledProcessError:
                results.append(f"{cmd[0]}: failed")
        
        return {
            'status': 'success',
            'results': results,
            'message': 'Network optimization completed'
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
            return {'status': 'error', 'message': 'Failed to set high performance power plan'}
    
    def get_optimization_history(self) -> List[Dict]:
        """Get history of optimizations performed"""
        return self.optimization_history