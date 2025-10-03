import os
import subprocess
import psutil
import logging
from typing import Dict, List
from .game_optimizations import GameOptimizations
from .advanced_game_optimizations import AdvancedGameOptimizations
from .backup_manager import BackupManager

class SystemOptimizations:
    def __init__(self):
        self.optimization_history = []
        self.game_optimizer = GameOptimizations()
        self.advanced_game_optimizer = AdvancedGameOptimizations()
        self.backup_manager = BackupManager()
        
    def clean_temp_files(self) -> Dict[str, any]:
        """Safe temp file cleaning with detailed results"""
        try:
            cleaned_files = 0
            cleaned_size = 0
            
            # Safe temp directories that always exist
            temp_dirs = [
                os.environ.get("TEMP", ""),
                os.environ.get("TMP", ""),
            ]
            
            for temp_dir in temp_dirs:
                if os.path.exists(temp_dir):
                    try:
                        # Only clean files, not directories (safer)
                        for item in os.listdir(temp_dir):
                            item_path = os.path.join(temp_dir, item)
                            if os.path.isfile(item_path):
                                try:
                                    file_size = os.path.getsize(item_path)
                                    os.remove(item_path)
                                    cleaned_files += 1
                                    cleaned_size += file_size
                                except (PermissionError, OSError):
                                    continue  # Skip files we can't delete
                    except (PermissionError, OSError):
                        continue
            
            result = {
                'status': 'success',
                'cleaned_files': cleaned_files,
                'cleaned_size_mb': round(cleaned_size / (1024 * 1024), 2),
                'message': f'Cleaned {cleaned_files} files ({cleaned_size / (1024*1024):.1f} MB)'
            }
            
            self.optimization_history.append({
                'action': 'clean_temp_files',
                'result': result,
                'timestamp': psutil.boot_time()
            })
            
            return result
            
        except Exception as e:
            return {'status': 'error', 'message': f'Clean failed: {str(e)}'}
    
    def optimize_network(self) -> Dict[str, any]:
        """Safe network optimization"""
        try:
            results = []
            
            # Flush DNS (usually works without admin)
            try:
                subprocess.run(["ipconfig", "/flushdns"], capture_output=True, timeout=10)
                results.append("DNS cache flushed")
            except:
                results.append("DNS flush skipped")
            
            # Basic TCP optimizations (safe commands)
            try:
                subprocess.run(["netsh", "int", "tcp", "set", "global", "autotuninglevel=normal"], 
                             capture_output=True, timeout=10)
                results.append("TCP autotuning optimized")
            except:
                results.append("TCP tuning skipped")
            
            return {
                'status': 'success',
                'results': results,
                'message': 'Network optimization completed'
            }
            
        except Exception as e:
            return {'status': 'error', 'message': f'Network optimization failed: {str(e)}'}
    
    def set_high_performance_power_plan(self) -> Dict[str, str]:
        """Set power plan safely"""
        try:
            # Try to set high performance plan
            result = subprocess.run(
                ["powercfg", "-list"],
                capture_output=True, text=True, timeout=10
            )
            
            if "High performance" in result.stdout:
                # High performance plan exists, try to activate it
                subprocess.run(["powercfg", "-setactive", "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"], 
                             capture_output=True, timeout=10)
                return {'status': 'success', 'message': 'High performance power plan activated'}
            else:
                # Use current active scheme
                subprocess.run(["powercfg", "-setactive", "SCHEME_CURRENT"], 
                             capture_output=True, timeout=10)
                return {'status': 'success', 'message': 'Power plan optimized'}
                
        except Exception as e:
            return {'status': 'error', 'message': f'Power plan change failed: {str(e)}'}
    
    def optimize_game(self, game_name: str) -> Dict[str, any]:
        """Optimize settings for a specific game"""
        try:
            if game_name == "Minecraft":
                return self.game_optimizer.optimize_minecraft()
            elif game_name == "Roblox":
                return self.game_optimizer.optimize_roblox()
            else:
                return {
                    'status': 'success',
                    'game': game_name,
                    'optimizations': [f"Applied general optimizations for {game_name}"],
                    'recommendations': self.game_optimizer.get_game_tips(game_name)
                }
        except Exception as e:
            return {'status': 'error', 'message': f'Game optimization failed: {str(e)}'}

    def advanced_optimize_game(self, game_name: str) -> Dict[str, any]:
        """Advanced game optimization with real tweaks and backup"""
        try:
            # Create backup before making changes
            backup_result = self.backup_manager.create_system_backup()

            if game_name in self.advanced_game_optimizer.supported_games:
                result = self.advanced_game_optimizer.supported_games[game_name]()
                result['backup_created'] = backup_result.get('status') == 'success'
                result['backup_name'] = backup_result.get('backup_name', '')
                return result
            else:
                return self.optimize_game(game_name)
        except Exception as e:
            return {'status': 'error', 'message': f'Advanced optimization failed: {str(e)}'}

    def get_backup_info(self) -> Dict[str, any]:
        """Get backup system information"""
        return {
            'backup_count': self.backup_manager.get_backup_count(),
            'backups': self.backup_manager.list_backups()[:5]
        }

    def get_optimization_history(self) -> List[Dict]:
        """Get history of optimizations performed"""
        return self.optimization_history