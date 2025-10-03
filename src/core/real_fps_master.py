import time
import threading
from PyQt5.QtCore import QObject, pyqtSignal

class RealFPSMaster(QObject):
    """
    DEFINITIVE Real FPS Master - Fixed GPU detection and threading
    """
    
    real_fps_updated = pyqtSignal(int, str)  # fps, source
    monitoring_status_changed = pyqtSignal(bool)
    game_detected = pyqtSignal(str)  # game_name
    
    def __init__(self):
        super().__init__()
        self.monitoring = False
        self.current_fps = 60
        self.fps_source = "Simulated"
        self.active_game = None
        self.monitors = {}
        self.consecutive_failures = 0
        self.max_failures = 3
        
        # Initialize all monitoring systems
        self.initialize_all_monitors()
        print(f"🎯 Real FPS Master initialized with {len(self.monitors)} monitoring systems")
        
    def initialize_all_monitors(self):
        """Initialize all available FPS monitoring methods"""
        # Vendor GPU monitors
        self._initialize_vendor_monitors()
        
        # Third-party software monitors  
        self._initialize_third_party_monitors()
        
        # Game-specific integration
        self._initialize_game_integration()
        
        # Ping monitoring
        self._initialize_ping_monitor()
    
    def _initialize_vendor_monitors(self):
        """Initialize hardware vendor monitors with proper detection"""
        vendor_monitors = [
            ('nvidia', 'NVIDIAFPSMonitor'),
            ('amd', 'AMDFPSMonitor'),
            ('intel', 'IntelFPSMonitor')
        ]
        
        for monitor_name, class_name in vendor_monitors:
            try:
                if monitor_name == 'nvidia':
                    from .nvidia_fps import NVIDIAFPSMonitor as monitor_class
                elif monitor_name == 'amd':
                    from .amd_fps import AMDFPSMonitor as monitor_class
                elif monitor_name == 'intel':
                    from .intel_fps import IntelFPSMonitor as monitor_class
                else:
                    continue
                    
                monitor_instance = monitor_class()
                
                # Only connect if monitor is actually available
                if self._is_monitor_available(monitor_instance, monitor_name):
                    monitor_instance.fps_updated.connect(
                        lambda fps, name=monitor_name.upper(): self._on_fps_update(fps, f"GPU: {name}")
                    )
                    self.monitors[monitor_name] = monitor_instance
                    print(f"✅ {monitor_name.upper()} monitor initialized and connected")
                else:
                    print(f"🟡 {monitor_name.upper()} monitor not available")
                
            except Exception as e:
                print(f"❌ {monitor_name.upper()} monitor failed: {e}")
    
    def _is_monitor_available(self, monitor, monitor_name):
        """Check if a monitor is actually available and has the right hardware"""
        if monitor_name == 'nvidia':
            return hasattr(monitor, 'initialized') and monitor.initialized
        elif monitor_name == 'amd':
            return hasattr(monitor, 'has_amd_gpu') and monitor.has_amd_gpu
        elif monitor_name == 'intel':
            return hasattr(monitor, 'intel_gpu_detected') and monitor.intel_gpu_detected
        return False
    
    def _initialize_third_party_monitors(self):
        """Initialize third-party software monitors with better detection"""
        # MSI Afterburner
        try:
            from .msi_afterburner import MSIAfterburnerIntegration
            msi_monitor = MSIAfterburnerIntegration()
            if hasattr(msi_monitor, 'initialized') and msi_monitor.initialized:
                msi_monitor.fps_updated.connect(
                    lambda fps: self._on_fps_update(fps, "MSI Afterburner")
                )
                self.monitors['msi_afterburner'] = msi_monitor
                print("✅ MSI Afterburner integration initialized")
            else:
                print("🟡 MSI Afterburner not available")
        except Exception as e:
            print(f"❌ MSI Afterburner integration failed: {e}")
        
        # RivaTuner Statistics Server
        try:
            from .rtss_integration import RTSSIntegration
            rtss_monitor = RTSSIntegration()
            if hasattr(rtss_monitor, 'initialized') and rtss_monitor.initialized:
                rtss_monitor.fps_updated.connect(
                    lambda fps: self._on_fps_update(fps, "RTSS")
                )
                self.monitors['rtss'] = rtss_monitor
                print("✅ RTSS integration initialized")
            else:
                print("🟡 RTSS not available")
        except Exception as e:
            print(f"❌ RTSS integration failed: {e}")
    
    def _initialize_game_integration(self):
        """Initialize game-specific integration"""
        try:
            from .game_integration import GameIntegration
            
            self.game_integration = GameIntegration()
            
            # Connect game signals
            if hasattr(self.game_integration, 'fps_updated'):
                self.game_integration.fps_updated.connect(self._on_game_fps_updated)
            if hasattr(self.game_integration, 'game_detected'):
                self.game_integration.game_detected.connect(self._on_game_detected)
            
            print("✅ Game integration initialized")
            
        except Exception as e:
            print(f"❌ Game integration failed: {e}")
            self.game_integration = None
    
    def _initialize_ping_monitor(self):
        """Initialize ping monitoring"""
        try:
            from .ping_monitor import PingMonitor
            self.ping_monitor = PingMonitor()
            print("✅ Ping monitor initialized")
        except Exception as e:
            print(f"❌ Ping monitor failed: {e}")
            self.ping_monitor = None
    
    def _on_fps_update(self, fps, source):
        """Handle FPS updates from any monitor - THREAD SAFE"""
        if self.monitoring and fps > 0:
            self.current_fps = fps
            self.fps_source = source
            self.consecutive_failures = 0
            # This signal is thread-safe by default in PyQt
            self.real_fps_updated.emit(fps, source)
    
    def _on_game_detected(self, game_name):
        """Handle game detection - THREAD SAFE"""
        self.active_game = game_name
        # This signal is thread-safe by default in PyQt
        self.game_detected.emit(game_name)
        print(f"🎮 Game detected: {game_name}")
    
    def _on_game_fps_updated(self, fps):
        """Handle FPS updates from GameIntegration (int only)"""
        if self.monitoring and fps > 0:
            source = f"Game: {self.active_game}" if self.active_game else "Game"
            self._on_fps_update(fps, source)
    
    def start_real_monitoring(self):
        """Start all FPS monitoring systems"""
        if self.monitoring:
            return
            
        self.monitoring = True
        self.consecutive_failures = 0
        self.monitoring_status_changed.emit(True)
        
        # Start game monitoring (auto-detection if available)
        try:
            if getattr(self, 'game_integration', None) and hasattr(self.game_integration, 'start_auto_detection'):
                self.game_integration.start_auto_detection()
        except Exception:
            pass
        
        # Start ping monitoring
        if self.ping_monitor:
            self.ping_monitor.start_monitoring()
        
        # Start monitoring thread for fallback
        self.monitor_thread = threading.Thread(target=self._monitoring_loop)
        self.monitor_thread.daemon = True
        self.monitor_thread.start()
        
        print("🚀 Real FPS + Ping monitoring started")
    
    def _monitoring_loop(self):
        """Main monitoring loop with proper error handling"""
        while self.monitoring:
            try:
                # Only use polling if no signal-based monitors are active
                active_monitors = sum(1 for monitor in self.monitors.values() 
                                    if self._is_monitor_active(monitor))
                
                if active_monitors == 0:
                    # No active monitors, use fallback
                    fps, source = self._get_best_available_fps()
                    if fps > 0:
                        self._on_fps_update(fps, source)
                    else:
                        simulated_fps = self._get_simulated_fps()
                        self._on_fps_update(simulated_fps, "Simulated")
                
                time.sleep(2)  # Longer interval for polling
                
            except Exception as e:
                print(f"❌ Monitoring loop error: {e}")
                time.sleep(5)
    
    def _is_monitor_active(self, monitor):
        """Check if monitor is active and providing data"""
        try:
            if hasattr(monitor, 'get_fps'):
                fps = monitor.get_fps()
                return fps > 0
        except:
            pass
        return False
    
    def _get_best_available_fps(self):
        """Get FPS from best available source"""
        # Priority order based on what we know works
        sources_priority = [
            ('intel', lambda: self._get_monitor_fps('intel')),
            ('nvidia', lambda: self._get_monitor_fps('nvidia')),
            ('amd', lambda: self._get_monitor_fps('amd')),
            ('msi_afterburner', lambda: self._get_monitor_fps('msi_afterburner')),
            ('rtss', lambda: self._get_monitor_fps('rtss')),
        ]
        
        for source_name, fps_getter in sources_priority:
            try:
                fps = fps_getter()
                if fps > 0:
                    return fps, source_name.replace('_', ' ').title()
            except Exception as e:
                print(f"❌ {source_name} FPS check failed: {e}")
                continue
        
        return -1, "None"
    
    def _get_monitor_fps(self, monitor_name):
        """Get FPS from a specific monitor"""
        if monitor_name not in self.monitors:
            return -1
        
        try:
            monitor = self.monitors[monitor_name]
            if hasattr(monitor, 'get_fps'):
                return monitor.get_fps()
        except Exception as e:
            print(f"❌ {monitor_name} FPS read failed: {e}")
        
        return -1
    
    def _get_simulated_fps(self):
        """Fallback to simulated FPS"""
        try:
            import psutil
            import random
            
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory_percent = psutil.virtual_memory().percent
            
            system_load = (cpu_percent + memory_percent) / 2
            
            if system_load < 20:
                base_fps = 60
            elif system_load < 50:
                base_fps = 45
            elif system_load < 80:
                base_fps = 30
            else:
                base_fps = 20
            
            # Add realistic variation
            variation = random.randint(-5, 5)
            simulated_fps = max(15, min(60, base_fps + variation))
            
            return int(simulated_fps)
            
        except Exception as e:
            print(f"❌ FPS simulation failed: {e}")
            return 30
    
    def stop_monitoring(self):
        """Stop all monitoring systems"""
        self.monitoring = False
        self.monitoring_status_changed.emit(False)
        
        # Stop game monitoring
        try:
            if getattr(self, 'game_integration', None):
                if hasattr(self.game_integration, 'stop_auto_detection'):
                    self.game_integration.stop_auto_detection()
                if hasattr(self.game_integration, 'stop_monitoring'):
                    self.game_integration.stop_monitoring()
        except Exception:
            pass
        
        # Stop ping monitoring
        if self.ping_monitor:
            self.ping_monitor.stop_monitoring()
        
        # Cleanup all monitors
        for monitor_name, monitor in self.monitors.items():
            try:
                if hasattr(monitor, 'cleanup'):
                    monitor.cleanup()
            except Exception as e:
                print(f"❌ Error cleaning up {monitor_name}: {e}")
        
        # Wait for thread
        if hasattr(self, 'monitor_thread'):
            self.monitor_thread.join(timeout=2)
        
        self.active_game = None
        print("🛑 All FPS monitoring systems stopped")
    
    def get_monitoring_status(self):
        """Get comprehensive monitoring status"""
        status = {
            'monitoring': self.monitoring,
            'active_game': self.active_game,
            'current_fps': self.current_fps,
            'fps_source': self.fps_source,
            'monitors': {}
        }
        
        for monitor_name, monitor in self.monitors.items():
            try:
                active = self._is_monitor_active(monitor)
                fps = monitor.get_fps() if hasattr(monitor, 'get_fps') else -1
                status['monitors'][monitor_name] = {
                    'active': active,
                    'fps': fps
                }
            except Exception as e:
                status['monitors'][monitor_name] = {
                    'active': False,
                    'fps': -1,
                    'error': str(e)
                }
        
        return status
    
    def get_active_game(self):
        """Get currently active game"""
        return self.active_game
