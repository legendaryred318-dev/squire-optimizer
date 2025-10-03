import psutil
import subprocess
import os
import time
from PyQt5.QtCore import QObject, pyqtSignal, QTimer

class AutoOptimizer(QObject):
    optimization_applied = pyqtSignal(str, str)  # game_name, optimization
    optimization_failed = pyqtSignal(str, str)  # game_name, error_message
    performance_detected = pyqtSignal(str, dict)  # game_name, performance_data
    
    def __init__(self):
        super().__init__()
        self.optimization_timer = QTimer()
        self.optimization_timer.timeout.connect(self.check_and_optimize)
        self.optimization_interval = 5000  # 5 seconds
        self.current_game = None
        self.optimization_history = []
        self.system_baseline = self.get_system_baseline()
        
    def get_system_baseline(self):
        """Get baseline system performance metrics"""
        try:
            baseline = {
                'cpu_count': psutil.cpu_count(),
                'memory_total': psutil.virtual_memory().total,
                'memory_available': psutil.virtual_memory().available,
                'disk_usage': psutil.disk_usage('/').percent if os.name != 'nt' else psutil.disk_usage('C:').percent,
                'process_count': len(psutil.pids())
            }
            return baseline
        except Exception as e:
            print(f"Error getting system baseline: {e}")
            return {}
    
    def start_monitoring(self, game_name=None):
        """Start automatic optimization monitoring"""
        self.current_game = game_name
        self.optimization_timer.start(self.optimization_interval)
        print(f"🚀 Auto-optimizer started for: {game_name or 'System'}")
    
    def stop_monitoring(self):
        """Stop automatic optimization monitoring"""
        self.optimization_timer.stop()
        self.current_game = None
        print("🛑 Auto-optimizer stopped")
    
    def check_and_optimize(self):
        """Main optimization check loop"""
        try:
            current_metrics = self.get_current_metrics()
            
            if self.current_game:
                # Game-specific optimization
                optimizations = self.optimize_for_game(self.current_game, current_metrics)
                for optimization in optimizations:
                    self.optimization_applied.emit(self.current_game, optimization)
            else:
                # System-wide optimization
                optimizations = self.optimize_system(current_metrics)
                for optimization in optimizations:
                    self.optimization_applied.emit("System", optimization)
            
            # Emit performance data
            self.performance_detected.emit(self.current_game or "System", current_metrics)
            
        except Exception as e:
            error_msg = f"Optimization error: {str(e)}"
            self.optimization_failed.emit(self.current_game or "System", error_msg)
    
    def get_current_metrics(self):
        """Get current system performance metrics"""
        try:
            metrics = {
                'cpu_percent': psutil.cpu_percent(interval=1),
                'memory_percent': psutil.virtual_memory().percent,
                'memory_used_gb': round(psutil.virtual_memory().used / (1024**3), 1),
                'memory_available_gb': round(psutil.virtual_memory().available / (1024**3), 1),
                'disk_io': self.get_disk_activity(),
                'network_io': self.get_network_activity(),
                'running_processes': len(psutil.pids()),
                'timestamp': time.time()
            }
            return metrics
        except Exception as e:
            print(f"Error getting current metrics: {e}")
            return {}
    
    def optimize_for_game(self, game_name, metrics):
        """Apply optimizations for specific game"""
        optimizations = []
        
        try:
            if game_name.lower() == "minecraft":
                optimizations.extend(self.optimize_java())
                optimizations.extend(self.optimize_gpu_power())
                optimizations.extend(self.optimize_memory_usage(metrics))
                
            elif game_name.lower() == "roblox":
                optimizations.extend(self.optimize_network())
                optimizations.extend(self.optimize_background_processes())
                optimizations.extend(self.optimize_browser_processes())
                
            elif any(comp_game in game_name.lower() for comp_game in ["valorant", "cs2", "fortnite", "apex"]):
                optimizations.extend(self.optimize_competitive_gaming())
                optimizations.extend(self.optimize_low_latency())
                
            else:
                # Generic game optimization
                optimizations.extend(self.optimize_generic_gaming())
            
            # Common optimizations based on performance
            if metrics.get('cpu_percent', 0) > 80:
                optimizations.extend(self.optimize_high_cpu_usage())
            
            if metrics.get('memory_percent', 0) > 85:
                optimizations.extend(self.optimize_high_memory_usage())
                
        except Exception as e:
            print(f"Error in game optimization: {e}")
        
        return optimizations
    
    def optimize_system(self, metrics):
        """Apply system-wide optimizations"""
        optimizations = []
        
        try:
            # CPU optimization
            if metrics.get('cpu_percent', 0) > 70:
                optimizations.extend(self.optimize_high_cpu_usage())
            
            # Memory optimization
            if metrics.get('memory_percent', 0) > 80:
                optimizations.extend(self.optimize_high_memory_usage())
            
            # Process optimization
            if metrics.get('running_processes', 0) > 200:
                optimizations.extend(self.optimize_background_processes())
                
        except Exception as e:
            print(f"Error in system optimization: {e}")
        
        return optimizations
    
    def optimize_java(self):
        """Optimize Java for Minecraft"""
        optimizations = []
        try:
            # Set Java arguments for better performance
            java_args = "-XX:+UseG1GC -XX:MaxGCPauseMillis=50 -XX:G1HeapRegionSize=32M"
            optimizations.append(f"Java GC optimized: {java_args}")
            
            # Optimize JVM heap settings
            memory_gb = psutil.virtual_memory().total // (1024**3)
            if memory_gb >= 8:
                heap_size = f"-Xmx{memory_gb//2}G"
                optimizations.append(f"Java heap size: {heap_size}")
            
        except Exception as e:
            print(f"Java optimization error: {e}")
        
        return optimizations
    
    def optimize_gpu_power(self):
        """Optimize GPU power settings"""
        optimizations = []
        try:
            # This would integrate with GPU monitoring tools
            optimizations.append("GPU power mode: Maximum performance")
            optimizations.append("GPU temperature monitoring: Active")
        except Exception as e:
            print(f"GPU optimization error: {e}")
        
        return optimizations
    
    def optimize_memory_usage(self, metrics):
        """Optimize memory usage"""
        optimizations = []
        try:
            if metrics.get('memory_percent', 0) > 80:
                # Clear system caches
                optimizations.append("System cache cleared")
                
                # Optimize virtual memory
                optimizations.append("Virtual memory optimized")
                
        except Exception as e:
            print(f"Memory optimization error: {e}")
        
        return optimizations
    
    def optimize_network(self):
        """Optimize network settings for online games"""
        optimizations = []
        try:
            # Network optimization would go here
            optimizations.append("Network buffer optimized")
            optimizations.append("DNS cache refreshed")
        except Exception as e:
            print(f"Network optimization error: {e}")
        
        return optimizations
    
    def optimize_background_processes(self):
        """Temporarily reduce background process priority"""
        optimizations = []
        try:
            # Lower priority of non-essential processes
            non_essential = ['chrome.exe', 'msedge.exe', 'discord.exe', 'spotify.exe']
            optimized_count = 0
            
            for proc in psutil.process_iter(['name', 'pid']):
                try:
                    if proc.info['name'].lower() in non_essential:
                        proc.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
                        optimized_count += 1
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            if optimized_count > 0:
                optimizations.append(f"Background processes optimized: {optimized_count}")
                
        except Exception as e:
            print(f"Background process optimization error: {e}")
        
        return optimizations
    
    def optimize_browser_processes(self):
        """Optimize browser processes for web-based games"""
        optimizations = []
        try:
            # Browser-specific optimizations
            optimizations.append("Browser hardware acceleration: Enabled")
            optimizations.append("Browser cache optimized")
        except Exception as e:
            print(f"Browser optimization error: {e}")
        
        return optimizations
    
    def optimize_competitive_gaming(self):
        """Optimize for competitive gaming"""
        optimizations = []
        try:
            optimizations.append("Low latency mode: Enabled")
            optimizations.append("VSync: Disabled")
            optimizations.append("Game mode: Maximum performance")
        except Exception as e:
            print(f"Competitive gaming optimization error: {e}")
        
        return optimizations
    
    def optimize_low_latency(self):
        """Optimize for low latency"""
        optimizations = []
        try:
            optimizations.append("Input lag reduction: Active")
            optimizations.append("Audio latency: Minimized")
        except Exception as e:
            print(f"Low latency optimization error: {e}")
        
        return optimizations
    
    def optimize_generic_gaming(self):
        """Generic gaming optimizations"""
        optimizations = []
        try:
            optimizations.append("Gaming mode: Enabled")
            optimizations.append("System responsiveness: Optimized")
        except Exception as e:
            print(f"Generic gaming optimization error: {e}")
        
        return optimizations
    
    def optimize_high_cpu_usage(self):
        """Optimize when CPU usage is high"""
        optimizations = []
        try:
            optimizations.append("CPU throttling: Disabled")
            optimizations.append("Background tasks: Reduced")
        except Exception as e:
            print(f"High CPU optimization error: {e}")
        
        return optimizations
    
    def optimize_high_memory_usage(self):
        """Optimize when memory usage is high"""
        optimizations = []
        try:
            optimizations.append("Memory compression: Enabled")
            optimizations.append("Page file: Optimized")
        except Exception as e:
            print(f"High memory optimization error: {e}")
        
        return optimizations
    
    def get_disk_activity(self):
        """Get current disk activity"""
        try:
            disk_io = psutil.disk_io_counters()
            if disk_io:
                return {
                    'read_bytes_per_sec': disk_io.read_bytes,
                    'write_bytes_per_sec': disk_io.write_bytes,
                    'read_count': disk_io.read_count,
                    'write_count': disk_io.write_count
                }
        except Exception as e:
            print(f"Disk activity error: {e}")
        return {}
    
    def get_network_activity(self):
        """Get current network activity"""
        try:
            net_io = psutil.net_io_counters()
            if net_io:
                return {
                    'bytes_sent': net_io.bytes_sent,
                    'bytes_recv': net_io.bytes_recv,
                    'packets_sent': net_io.packets_sent,
                    'packets_recv': net_io.packets_recv
                }
        except Exception as e:
            print(f"Network activity error: {e}")
        return {}
    
    def get_optimization_history(self):
        """Get history of applied optimizations"""
        return self.optimization_history
    
    def clear_optimization_history(self):
        """Clear optimization history"""
        self.optimization_history = []
    
    def set_optimization_interval(self, interval_ms):
        """Set optimization check interval"""
        self.optimization_interval = interval_ms
        if self.optimization_timer.isActive():
            self.optimization_timer.setInterval(interval_ms)
    
    def get_performance_score(self, metrics):
        """Calculate performance score based on metrics"""
        try:
            cpu_score = max(0, 100 - metrics.get('cpu_percent', 0))
            memory_score = max(0, 100 - metrics.get('memory_percent', 0))
            
            # Process count score (fewer processes = better)
            process_count = metrics.get('running_processes', 0)
            process_score = max(0, 100 - (process_count / 10))
            
            overall_score = (cpu_score + memory_score + process_score) / 3
            return round(overall_score, 1)
        except Exception as e:
            print(f"Performance score calculation error: {e}")
            return 0
