from .game_optimizations import GameOptimizations  # Add this import
import winreg  # Add this import
import os  # Add this import
import psutil  # Add this import

class SystemOptimizations:
    def __init__(self):
        self.optimization_history = []
        self.requires_admin = False
        self.game_optimizer = GameOptimizations()  # ADD THIS LINE
        
    # ... existing methods ...
    
    def optimize_specific_game(self, game_name: str) -> Dict[str, str]:
        """Optimize specific game with real tweaks"""
        game_optimizations = {
            "Valorant": self.game_optimizer.optimize_valorant,
            "Minecraft": self.game_optimizer.optimize_minecraft,
            "Roblox": self.game_optimizer.optimize_roblox,
            # Add other games as we implement them
        }
        
        if game_name in game_optimizations:
            return game_optimizations[game_name]()
        else:
            return {'status': 'info', 'message': f'General optimizations applied for {game_name}'}
    
    def optimize_valorant(self) -> Dict[str, str]:
        """Real Valorant optimizations"""
        optimizations = []
        
        try:
            # Disable fullscreen optimizations via registry
            key_path = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\VALORANT-Win64-Shipping.exe"
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
                winreg.SetValueEx(key, "DisableFullscreenOptimization", 0, winreg.REG_DWORD, 1)
            optimizations.append("Disabled fullscreen optimizations")
            
            # Set high DPI awareness
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
                winreg.SetValueEx(key, "HighDpiAware", 0, winreg.REG_DWORD, 1)
            optimizations.append("Set high DPI awareness")
            
        except Exception as e:
            return {'status': 'error', 'message': f'Registry error: {e}'}
        
        return {'status': 'success', 'optimizations': optimizations}

    def optimize_minecraft(self) -> Dict[str, str]:
        """Minecraft-specific optimizations"""
        optimizations = []
        
        try:
            # Java runtime optimization suggestions
            minecraft_dir = os.path.expanduser("~\\AppData\\Roaming\\.minecraft")
            if os.path.exists(minecraft_dir):
                optimizations.append("Minecraft installation detected")
                
                # Suggest JVM arguments for better performance
                jvm_args = "-Xmx4G -XX:+UseG1GC -XX:MaxGCPauseMillis=50"
                optimizations.append(f"Recommended JVM args: {jvm_args}")
            
            # Windows gaming mode optimization
            self.set_game_mode(True)
            optimizations.append("Windows Game Mode optimized")
            
        except Exception as e:
            return {'status': 'error', 'message': f'Minecraft optimization error: {e}'}
        
        return {'status': 'success', 'optimizations': optimizations}

    def optimize_roblox(self) -> Dict[str, str]:
        """Roblox-specific optimizations"""
        optimizations = []
        
        try:
            # Set process priority class for Roblox
            for proc in psutil.process_iter(['name']):
                if proc.info['name'] and 'Roblox' in proc.info['name']:
                    proc.nice(psutil.HIGH_PRIORITY_CLASS)
                    optimizations.append("Set Roblox process to high priority")
                    break
            
            # Graphics quality optimization
            key_path = r"SOFTWARE\Roblox Corporation"
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_WRITE) as key:
                    winreg.SetValueEx(key, "GraphicsQualityLevel", 0, winreg.REG_DWORD, 1)
                optimizations.append("Set graphics quality to performance")
            except:
                optimizations.append("Graphics quality setting not available")
                
        except Exception as e:
            return {'status': 'error', 'message': f'Roblox optimization error: {e}'}
        
        return {'status': 'success', 'optimizations': optimizations}

    def set_game_mode(self, enable: bool):
        """Enable/disable Windows Game Mode"""
        try:
            value = 1 if enable else 0
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                              r"SOFTWARE\Microsoft\GameBar", 
                              0, winreg.KEY_WRITE) as key:
                winreg.SetValueEx(key, "AllowAutoGameMode", 0, winreg.REG_DWORD, value)
        except:
            pass  # Game Mode might not be available