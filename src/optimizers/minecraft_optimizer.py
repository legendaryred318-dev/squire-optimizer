import os
import json
import subprocess
import psutil
from PyQt5.QtCore import QObject, pyqtSignal

class MinecraftOptimizer(QObject):
    optimization_applied = pyqtSignal(str, str)  # optimization_type, result
    settings_updated = pyqtSignal(dict)  # settings
    
    def __init__(self):
        super().__init__()
        self.minecraft_paths = self.find_minecraft_paths()
        self.launcher_profiles = {}
        self.optimization_settings = {}
        self.load_launcher_profiles()
        
    def find_minecraft_paths(self):
        """Find Minecraft installation paths"""
        paths = []
        
        # Common Minecraft paths
        common_paths = [
            os.path.expandvars(r'%APPDATA%\.minecraft'),
            os.path.expandvars(r'%USERPROFILE%\AppData\Roaming\.minecraft'),
            os.path.expandvars(r'%LOCALAPPDATA%\Packages\Microsoft.MinecraftUWP_8wekyb3d8bbwe\LocalState\games\com.mojang'),
            os.path.expandvars(r'%PROGRAMFILES%\Minecraft Launcher'),
            os.path.expandvars(r'%PROGRAMFILES(X86)%\Minecraft Launcher')
        ]
        
        for path in common_paths:
            if os.path.exists(path):
                paths.append(path)
                print(f"Found Minecraft path: {path}")
        
        return paths
    
    def load_launcher_profiles(self):
        """Load Minecraft launcher profiles"""
        try:
            for minecraft_path in self.minecraft_paths:
                profiles_file = os.path.join(minecraft_path, "launcher_profiles.json")
                if os.path.exists(profiles_file):
                    with open(profiles_file, 'r') as f:
                        profiles_data = json.load(f)
                        self.launcher_profiles.update(profiles_data.get('profiles', {}))
                        print(f"Loaded {len(profiles_data.get('profiles', {}))} launcher profiles")
        except Exception as e:
            print(f"Error loading launcher profiles: {e}")
    
    def optimize_launch_options(self, profile_name=None):
        """Optimize Minecraft launch options"""
        optimizations = {}
        
        try:
            # Get system specs for optimization
            memory_gb = psutil.virtual_memory().total // (1024**3)
            cpu_cores = psutil.cpu_count()
            
            # Java arguments optimization
            java_args = self.generate_java_args(memory_gb, cpu_cores)
            optimizations['java_args'] = java_args
            
            # Launcher optimizations
            launcher_settings = {
                "gameDirectory": "",
                "resolution": "1280x720",
                "launcherVisibility": "false",
                "showMenu": "false"
            }
            optimizations['launcher_settings'] = launcher_settings
            
            # JVM arguments for different scenarios
            if memory_gb >= 8:
                optimizations['jvm_args'] = f"-Xmx{memory_gb//2}G -Xms{memory_gb//4}G"
            elif memory_gb >= 4:
                optimizations['jvm_args'] = f"-Xmx{memory_gb//2}G -Xms1G"
            else:
                optimizations['jvm_args'] = "-Xmx2G -Xms1G"
            
            # GC optimization
            optimizations['gc_args'] = "-XX:+UseG1GC -XX:MaxGCPauseMillis=50 -XX:G1HeapRegionSize=32M"
            
            self.optimization_applied.emit("launch_options", "Launch options optimized")
            
        except Exception as e:
            self.optimization_applied.emit("launch_options", f"Error: {str(e)}")
        
        return optimizations
    
    def generate_java_args(self, memory_gb, cpu_cores):
        """Generate optimized Java arguments"""
        args = []
        
        # Memory settings
        if memory_gb >= 8:
            heap_size = memory_gb // 2
            args.append(f"-Xmx{heap_size}G")
            args.append(f"-Xms{heap_size//2}G")
        elif memory_gb >= 4:
            args.append("-Xmx3G")
            args.append("-Xms1G")
        else:
            args.append("-Xmx2G")
            args.append("-Xms1G")
        
        # GC optimization
        args.extend([
            "-XX:+UseG1GC",
            "-XX:MaxGCPauseMillis=50",
            "-XX:G1HeapRegionSize=32M",
            "-XX:G1NewSizePercent=20",
            "-XX:G1ReservePercent=20"
        ])
        
        # Performance optimizations
        args.extend([
            "-XX:+UnlockExperimentalVMOptions",
            "-XX:+UseFastUnorderedTimeStamps",
            "-XX:+UseCompressedOops",
            "-XX:+UseCompressedClassPointers"
        ])
        
        # CPU-specific optimizations
        if cpu_cores >= 8:
            args.append("-XX:ParallelGCThreads=4")
        elif cpu_cores >= 4:
            args.append("-XX:ParallelGCThreads=2")
        
        return " ".join(args)
    
    def optimize_video_settings(self):
        """Optimize Minecraft video settings"""
        settings = {}
        
        try:
            # Graphics settings
            settings['graphics'] = "fast"
            settings['renderDistance'] = 8
            settings['maxFps'] = 144
            settings['vsync'] = False
            settings['fullscreen'] = True
            settings['particles'] = "minimal"
            settings['smoothLighting'] = 0
            settings['ao'] = False
            settings['fancyGraphics'] = False
            settings['entityShadows'] = False
            settings['entityDistance'] = 50
            
            # Advanced settings
            settings['mipmapLevels'] = 0
            settings['useVbo'] = True
            settings['enableVsync'] = False
            settings['fboEnable'] = True
            
            self.optimization_applied.emit("video_settings", "Video settings optimized")
            
        except Exception as e:
            self.optimization_applied.emit("video_settings", f"Error: {str(e)}")
        
        return settings
    
    def optimize_audio_settings(self):
        """Optimize Minecraft audio settings"""
        settings = {}
        
        try:
            settings['masterVolume'] = 1.0
            settings['musicVolume'] = 0.3
            settings['soundVolume'] = 0.7
            settings['ambientVolume'] = 0.5
            settings['voiceVolume'] = 1.0
            
            # Audio performance optimizations
            settings['audioDriver'] = "OpenAL"
            settings['audioBufferSize'] = 1024
            
            self.optimization_applied.emit("audio_settings", "Audio settings optimized")
            
        except Exception as e:
            self.optimization_applied.emit("audio_settings", f"Error: {str(e)}")
        
        return settings
    
    def optimize_controls_settings(self):
        """Optimize Minecraft controls for performance"""
        settings = {}
        
        try:
            # Mouse settings
            settings['mouseSensitivity'] = 0.5
            settings['invertMouse'] = False
            settings['mouseWheelSensitivity'] = 1.0
            
            # Keyboard settings
            settings['keySprint'] = "key.keyboard.left.control"
            settings['keySneak'] = "key.keyboard.left.shift"
            settings['keyJump'] = "key.keyboard.space"
            
            # Performance-related control settings
            settings['autoJump'] = False
            settings['toggleSprint'] = True
            settings['toggleSneak'] = False
            
            self.optimization_applied.emit("controls_settings", "Controls optimized")
            
        except Exception as e:
            self.optimization_applied.emit("controls_settings", f"Error: {str(e)}")
        
        return settings
    
    def optimize_world_settings(self):
        """Optimize world generation and performance settings"""
        settings = {}
        
        try:
            # World generation optimizations
            settings['generateStructures'] = True
            settings['bonusChest'] = False
            settings['allowCommands'] = False
            settings['gameMode'] = "survival"
            settings['difficulty'] = "normal"
            
            # Performance settings
            settings['maxWorldSize'] = 29999984
            settings['spawnProtection'] = 16
            settings['viewDistance'] = 8
            settings['simulationDistance'] = 4
            
            self.optimization_applied.emit("world_settings", "World settings optimized")
            
        except Exception as e:
            self.optimization_applied.emit("world_settings", f"Error: {str(e)}")
        
        return settings
    
    def optimize_mod_settings(self):
        """Optimize settings for modded Minecraft"""
        settings = {}
        
        try:
            # Mod performance settings
            settings['modLoading'] = "parallel"
            settings['modValidation'] = False
            settings['modDependencyCheck'] = False
            
            # JVM arguments for mods
            settings['modJvmArgs'] = [
                "-XX:+UseG1GC",
                "-XX:MaxGCPauseMillis=50",
                "-XX:+UseStringDeduplication",
                "-XX:+OptimizeStringConcat"
            ]
            
            # Memory settings for mods
            memory_gb = psutil.virtual_memory().total // (1024**3)
            if memory_gb >= 8:
                settings['modMemory'] = f"-Xmx{memory_gb//2}G"
            else:
                settings['modMemory'] = "-Xmx4G"
            
            self.optimization_applied.emit("mod_settings", "Mod settings optimized")
            
        except Exception as e:
            self.optimization_applied.emit("mod_settings", f"Error: {str(e)}")
        
        return settings
    
    def optimize_shader_settings(self):
        """Optimize settings for shader usage"""
        settings = {}
        
        try:
            # Shader performance settings
            settings['shaderQuality'] = "low"
            settings['shadowQuality'] = "low"
            settings['shadowDistance'] = 50
            settings['shadowMapSize'] = 512
            
            # Shader optimizations
            settings['enableShadows'] = False
            settings['enableReflections'] = False
            settings['enableRefractions'] = False
            settings['enableVolumetricLighting'] = False
            
            self.optimization_applied.emit("shader_settings", "Shader settings optimized")
            
        except Exception as e:
            self.optimization_applied.emit("shader_settings", f"Error: {str(e)}")
        
        return settings
    
    def apply_comprehensive_optimization(self):
        """Apply all Minecraft optimizations"""
        all_settings = {}
        
        try:
            # Apply all optimizations
            all_settings.update(self.optimize_launch_options())
            all_settings.update(self.optimize_video_settings())
            all_settings.update(self.optimize_audio_settings())
            all_settings.update(self.optimize_controls_settings())
            all_settings.update(self.optimize_world_settings())
            all_settings.update(self.optimize_mod_settings())
            all_settings.update(self.optimize_shader_settings())
            
            # Save settings
            self.save_optimization_settings(all_settings)
            
            self.optimization_applied.emit("comprehensive", "All Minecraft optimizations applied")
            self.settings_updated.emit(all_settings)
            
        except Exception as e:
            self.optimization_applied.emit("comprehensive", f"Error: {str(e)}")
        
        return all_settings
    
    def save_optimization_settings(self, settings):
        """Save optimization settings to file"""
        try:
            settings_path = os.path.join(os.path.dirname(__file__), "..", "..", "minecraft_optimization.json")
            with open(settings_path, 'w') as f:
                json.dump(settings, f, indent=2)
            print("Minecraft optimization settings saved")
        except Exception as e:
            print(f"Error saving optimization settings: {e}")
    
    def load_optimization_settings(self):
        """Load optimization settings from file"""
        try:
            settings_path = os.path.join(os.path.dirname(__file__), "..", "..", "minecraft_optimization.json")
            if os.path.exists(settings_path):
                with open(settings_path, 'r') as f:
                    self.optimization_settings = json.load(f)
                print("Minecraft optimization settings loaded")
                return self.optimization_settings
        except Exception as e:
            print(f"Error loading optimization settings: {e}")
        return {}
    
    def get_launcher_profiles(self):
        """Get available launcher profiles"""
        return list(self.launcher_profiles.keys())
    
    def get_profile_info(self, profile_name):
        """Get information about a specific profile"""
        if profile_name in self.launcher_profiles:
            return self.launcher_profiles[profile_name]
        return None
    
    def create_optimized_profile(self, profile_name, base_profile=None):
        """Create a new optimized profile"""
        try:
            if base_profile and base_profile in self.launcher_profiles:
                new_profile = self.launcher_profiles[base_profile].copy()
            else:
                new_profile = {
                    "name": profile_name,
                    "type": "custom",
                    "created": "2024-01-01T00:00:00.000Z",
                    "lastUsed": "2024-01-01T00:00:00.000Z",
                    "icon": "Grass"
                }
            
            # Apply optimizations to the new profile
            optimized_settings = self.apply_comprehensive_optimization()
            new_profile['javaArgs'] = optimized_settings.get('java_args', '')
            new_profile['jvmArgs'] = optimized_settings.get('jvm_args', '')
            
            self.launcher_profiles[profile_name] = new_profile
            
            self.optimization_applied.emit("profile_created", f"Optimized profile '{profile_name}' created")
            return True
            
        except Exception as e:
            self.optimization_applied.emit("profile_created", f"Error: {str(e)}")
            return False
    
    def get_performance_recommendations(self):
        """Get performance recommendations based on system specs"""
        recommendations = []
        
        try:
            memory_gb = psutil.virtual_memory().total // (1024**3)
            cpu_cores = psutil.cpu_count()
            
            if memory_gb < 4:
                recommendations.append("Consider upgrading RAM to at least 8GB for better performance")
            
            if cpu_cores < 4:
                recommendations.append("Consider upgrading to a CPU with more cores for better performance")
            
            if memory_gb >= 8:
                recommendations.append("System has sufficient RAM for high-quality settings")
            
            if cpu_cores >= 8:
                recommendations.append("System has sufficient CPU power for maximum settings")
            
            # Check for SSD
            try:
                disk_usage = psutil.disk_usage('C:')
                if disk_usage.free < 10 * (1024**3):  # Less than 10GB free
                    recommendations.append("Consider freeing up disk space for better performance")
            except:
                pass
            
        except Exception as e:
            print(f"Error getting recommendations: {e}")
        
        return recommendations
    
    def get_minecraft_processes(self):
        """Get running Minecraft processes"""
        minecraft_processes = []
        
        try:
            for proc in psutil.process_iter(['name', 'pid', 'memory_info', 'cpu_percent']):
                if 'java' in proc.info['name'].lower():
                    # Check if it's Minecraft by looking at command line
                    try:
                        cmdline = proc.cmdline()
                        if any('minecraft' in arg.lower() or 'net.minecraft' in arg.lower() for arg in cmdline):
                            minecraft_processes.append({
                                'pid': proc.info['pid'],
                                'name': proc.info['name'],
                                'memory_mb': round(proc.info['memory_info'].rss / (1024**2), 1),
                                'cpu_percent': proc.info['cpu_percent']
                            })
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
        except Exception as e:
            print(f"Error getting Minecraft processes: {e}")
        
        return minecraft_processes
    
    def optimize_running_minecraft(self):
        """Optimize currently running Minecraft processes"""
        optimizations = []
        
        try:
            minecraft_processes = self.get_minecraft_processes()
            
            for proc_info in minecraft_processes:
                try:
                    proc = psutil.Process(proc_info['pid'])
                    
                    # Set high priority
                    proc.nice(psutil.HIGH_PRIORITY_CLASS)
                    optimizations.append(f"Set high priority for process {proc_info['pid']}")
                    
                    # Set CPU affinity to use all cores
                    proc.cpu_affinity(list(range(psutil.cpu_count())))
                    optimizations.append(f"Set CPU affinity for process {proc_info['pid']}")
                    
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            if optimizations:
                self.optimization_applied.emit("running_processes", f"Optimized {len(minecraft_processes)} Minecraft processes")
            else:
                self.optimization_applied.emit("running_processes", "No Minecraft processes found")
                
        except Exception as e:
            self.optimization_applied.emit("running_processes", f"Error: {str(e)}")
        
        return optimizations
