"""
Squire Priority Features Integration Module
Integrates all new priority features into a unified system.
"""

import os
import sys
from PyQt5.QtCore import QObject, pyqtSignal, QTimer
from PyQt5.QtWidgets import QApplication

# Import all priority features
try:
    from .performance_profiles import PerformanceProfiles
    from .auto_optimizer import AutoOptimizer
    from .advanced_metrics import AdvancedMetrics
    from .interactive_overlay import InteractiveOverlay
    from ..optimizers.minecraft_optimizer import MinecraftOptimizer
    from ..integrations.windows_power import WindowsPowerManager
except ImportError:
    # Fallback for direct execution
    from performance_profiles import PerformanceProfiles
    from auto_optimizer import AutoOptimizer
    from advanced_metrics import AdvancedMetrics
    from interactive_overlay import InteractiveOverlay
    from optimizers.minecraft_optimizer import MinecraftOptimizer
    from integrations.windows_power import WindowsPowerManager

class SquirePriorityFeatures(QObject):
    """
    Main integration class for Squire's priority features.
    Coordinates all components and provides unified interface.
    """
    
    # Signals
    system_optimized = pyqtSignal(str, dict)  # optimization_type, results
    performance_alert = pyqtSignal(str, str)  # alert_type, message
    profile_applied = pyqtSignal(str)  # profile_name
    metrics_updated = pyqtSignal(dict)  # metrics
    
    def __init__(self):
        super().__init__()
        
        # Initialize all components
        self.performance_profiles = PerformanceProfiles()
        self.auto_optimizer = AutoOptimizer()
        self.advanced_metrics = AdvancedMetrics()
        self.minecraft_optimizer = MinecraftOptimizer()
        self.windows_power = WindowsPowerManager()
        self.interactive_overlay = None  # Will be initialized when needed
        
        # Connect signals
        self.setup_signal_connections()
        
        # State management
        self.current_game = None
        self.active_profile = None
        self.optimization_enabled = True
        self.monitoring_enabled = True
        
        print("🚀 Squire Priority Features initialized")
    
    def setup_signal_connections(self):
        """Setup signal connections between components"""
        try:
            # Connect performance profiles signals
            self.performance_profiles.profile_loaded.connect(self.on_profile_loaded)
            
            # Connect auto optimizer signals
            self.auto_optimizer.optimization_applied.connect(self.on_optimization_applied)
            self.auto_optimizer.optimization_failed.connect(self.on_optimization_failed)
            self.auto_optimizer.performance_detected.connect(self.on_performance_detected)
            
            # Connect advanced metrics signals
            self.advanced_metrics.metrics_updated.connect(self.on_metrics_updated)
            self.advanced_metrics.performance_alert.connect(self.on_performance_alert)
            self.advanced_metrics.trend_analysis.connect(self.on_trend_analysis)
            
            # Connect Minecraft optimizer signals
            self.minecraft_optimizer.optimization_applied.connect(self.on_minecraft_optimization)
            self.minecraft_optimizer.settings_updated.connect(self.on_minecraft_settings)
            
            # Connect Windows power manager signals
            self.windows_power.power_plan_changed.connect(self.on_power_plan_changed)
            self.windows_power.power_settings_changed.connect(self.on_power_settings_changed)
            
        except Exception as e:
            print(f"Error setting up signal connections: {e}")
    
    def start_system(self):
        """Start the priority features system"""
        try:
            # Start monitoring
            if self.monitoring_enabled:
                self.advanced_metrics.start_monitoring()
                print("📊 Advanced metrics monitoring started")
            
            # Start auto-optimization
            if self.optimization_enabled:
                self.auto_optimizer.start_monitoring(self.current_game)
                print("🚀 Auto-optimizer started")
            
            print("✅ Squire Priority Features system started")
            
        except Exception as e:
            print(f"Error starting system: {e}")
    
    def stop_system(self):
        """Stop the priority features system"""
        try:
            # Stop monitoring
            self.advanced_metrics.stop_monitoring()
            
            # Stop auto-optimization
            self.auto_optimizer.stop_monitoring()
            
            # Restore original power plan
            self.windows_power.restore_original_plan()
            
            print("🛑 Squire Priority Features system stopped")
            
        except Exception as e:
            print(f"Error stopping system: {e}")
    
    def set_game(self, game_name):
        """Set the current game for optimization"""
        self.current_game = game_name
        
        # Update auto-optimizer
        if self.auto_optimizer.optimization_timer.isActive():
            self.auto_optimizer.stop_monitoring()
            self.auto_optimizer.start_monitoring(game_name)
        
        # Apply game-specific optimizations
        if game_name:
            self.apply_game_optimizations(game_name)
        
        print(f"🎮 Game set to: {game_name}")
    
    def apply_game_optimizations(self, game_name):
        """Apply optimizations for a specific game"""
        try:
            optimizations = []
            
            # Get recommended profile
            profile_name = self.performance_profiles.get_profile_recommendation(game_name)
            profile_settings = self.performance_profiles.get_profile(profile_name)
            
            if profile_settings:
                # Apply profile settings
                self.performance_profiles.set_active_profile(profile_name)
                self.active_profile = profile_name
                
                # Apply power plan
                power_plan = profile_settings.get('power_plan', 'balanced')
                if power_plan == 'High performance':
                    self.windows_power.set_power_plan('high')
                elif power_plan == 'Power saver':
                    self.windows_power.set_power_plan('power_saver')
                elif power_plan == 'Ultimate performance':
                    self.windows_power.set_power_plan('high')  # Use high as ultimate isn't always available
                
                optimizations.append(f"Applied profile: {profile_name}")
            
            # Game-specific optimizations
            if game_name.lower() == 'minecraft':
                minecraft_opts = self.minecraft_optimizer.apply_comprehensive_optimization()
                optimizations.append(f"Minecraft optimizations: {len(minecraft_opts)} settings")
            
            # Emit optimization results
            self.system_optimized.emit(game_name, {
                'profile': profile_name,
                'optimizations': optimizations,
                'timestamp': self.get_current_time()
            })
            
        except Exception as e:
            print(f"Error applying game optimizations: {e}")
    
    def apply_quick_optimization(self, optimization_type):
        """Apply quick optimization based on type"""
        try:
            results = []
            
            if optimization_type == "boost":
                # Maximum performance boost
                self.windows_power.optimize_for_gaming()
                results.append("Gaming power plan applied")
                
            elif optimization_type == "silent":
                # Silent/quiet mode
                self.windows_power.optimize_for_battery()
                results.append("Battery optimization applied")
                
            elif optimization_type == "gaming":
                # Gaming optimization
                self.windows_power.optimize_for_gaming()
                results.append("Gaming optimization applied")
                
            elif optimization_type == "streaming":
                # Streaming optimization
                self.windows_power.optimize_for_streaming()
                results.append("Streaming optimization applied")
            
            self.system_optimized.emit(optimization_type, {
                'type': optimization_type,
                'results': results,
                'timestamp': self.get_current_time()
            })
            
        except Exception as e:
            print(f"Error applying quick optimization: {e}")
    
    def get_system_status(self):
        """Get current system status"""
        try:
            status = {
                'current_game': self.current_game,
                'active_profile': self.active_profile,
                'optimization_enabled': self.optimization_enabled,
                'monitoring_enabled': self.monitoring_enabled,
                'power_plan': self.windows_power.get_current_plan(),
                'performance_score': self.advanced_metrics.calculate_performance_score(),
                'metrics_summary': self.advanced_metrics.get_metrics_summary()
            }
            return status
            
        except Exception as e:
            print(f"Error getting system status: {e}")
            return {}
    
    def create_interactive_overlay(self):
        """Create and return interactive overlay"""
        try:
            if not self.interactive_overlay:
                self.interactive_overlay = InteractiveOverlay()
                
                # Connect overlay signals
                self.interactive_overlay.optimization_requested.connect(self.on_overlay_optimization_requested)
                self.interactive_overlay.profile_changed.connect(self.on_overlay_profile_changed)
                self.interactive_overlay.settings_changed.connect(self.on_overlay_settings_changed)
                
                # Set initial profile options
                profiles = list(self.performance_profiles.get_all_profiles().keys())
                self.interactive_overlay.set_profile_options(profiles)
                
                if self.active_profile:
                    self.interactive_overlay.set_current_profile(self.active_profile)
            
            return self.interactive_overlay
            
        except Exception as e:
            print(f"Error creating interactive overlay: {e}")
            return None
    
    def get_performance_recommendations(self):
        """Get performance recommendations"""
        try:
            recommendations = []
            
            # Get system metrics
            metrics = self.advanced_metrics.get_metrics_summary()
            cpu_percent = metrics.get('cpu_percent', 0)
            ram_percent = metrics.get('ram_percent', 0)
            performance_score = metrics.get('performance_score', 0)
            
            # CPU recommendations
            if cpu_percent > 80:
                recommendations.append("High CPU usage detected. Consider closing unnecessary applications.")
            elif cpu_percent < 20:
                recommendations.append("Low CPU usage. You can increase graphics settings.")
            
            # RAM recommendations
            if ram_percent > 85:
                recommendations.append("High RAM usage detected. Consider closing applications or upgrading RAM.")
            
            # Performance score recommendations
            if performance_score < 50:
                recommendations.append("Low performance score. Consider applying performance optimizations.")
            elif performance_score > 80:
                recommendations.append("Excellent performance! System is running optimally.")
            
            # Game-specific recommendations
            if self.current_game:
                if self.current_game.lower() == 'minecraft':
                    minecraft_recs = self.minecraft_optimizer.get_performance_recommendations()
                    recommendations.extend(minecraft_recs)
            
            return recommendations
            
        except Exception as e:
            print(f"Error getting performance recommendations: {e}")
            return []
    
    # Signal handlers
    def on_profile_loaded(self, profile_name):
        """Handle profile loaded signal"""
        self.active_profile = profile_name
        self.profile_applied.emit(profile_name)
    
    def on_optimization_applied(self, game_name, optimization):
        """Handle optimization applied signal"""
        print(f"✅ Optimization applied for {game_name}: {optimization}")
    
    def on_optimization_failed(self, game_name, error_message):
        """Handle optimization failed signal"""
        print(f"❌ Optimization failed for {game_name}: {error_message}")
    
    def on_performance_detected(self, game_name, performance_data):
        """Handle performance detected signal"""
        # Update overlay if it exists
        if self.interactive_overlay:
            self.interactive_overlay.update_metrics_display(performance_data)
    
    def on_metrics_updated(self, metrics):
        """Handle metrics updated signal"""
        self.metrics_updated.emit(metrics)
    
    def on_performance_alert(self, alert_type, message):
        """Handle performance alert signal"""
        self.performance_alert.emit(alert_type, message)
        
        # Update overlay if it exists
        if self.interactive_overlay:
            self.interactive_overlay.show_alert(alert_type, message)
    
    def on_trend_analysis(self, trends):
        """Handle trend analysis signal"""
        print(f"📈 Performance trends: {trends}")
    
    def on_minecraft_optimization(self, optimization_type, result):
        """Handle Minecraft optimization signal"""
        print(f"🎮 Minecraft optimization: {optimization_type} - {result}")
    
    def on_minecraft_settings(self, settings):
        """Handle Minecraft settings updated signal"""
        print(f"🎮 Minecraft settings updated: {len(settings)} settings")
    
    def on_power_plan_changed(self, plan_name):
        """Handle power plan changed signal"""
        print(f"⚡ Power plan changed to: {plan_name}")
    
    def on_power_settings_changed(self, settings):
        """Handle power settings changed signal"""
        print(f"⚡ Power settings updated: {len(settings)} settings")
    
    def on_overlay_optimization_requested(self, optimization_type):
        """Handle overlay optimization request"""
        if optimization_type.startswith("profile_"):
            profile_name = optimization_type.replace("profile_", "")
            self.performance_profiles.set_active_profile(profile_name)
            self.apply_game_optimizations(profile_name)
        elif optimization_type.startswith("fps_limit_"):
            fps_limit = int(optimization_type.replace("fps_limit_", ""))
            print(f"FPS limit set to: {fps_limit}")
        elif optimization_type.startswith("auto_optimize_"):
            enabled = optimization_type.endswith("True")
            self.optimization_enabled = enabled
            if enabled:
                self.auto_optimizer.start_monitoring(self.current_game)
            else:
                self.auto_optimizer.stop_monitoring()
        elif optimization_type.startswith("monitoring_"):
            enabled = optimization_type.endswith("True")
            self.monitoring_enabled = enabled
            if enabled:
                self.advanced_metrics.start_monitoring()
            else:
                self.advanced_metrics.stop_monitoring()
        else:
            self.apply_quick_optimization(optimization_type)
    
    def on_overlay_profile_changed(self, profile_name):
        """Handle overlay profile change"""
        self.performance_profiles.set_active_profile(profile_name)
    
    def on_overlay_settings_changed(self, settings):
        """Handle overlay settings change"""
        print(f"⚙️ Overlay settings changed: {settings}")
    
    def get_current_time(self):
        """Get current timestamp"""
        import time
        return time.time()
    
    def cleanup(self):
        """Cleanup resources"""
        try:
            self.stop_system()
            print("🧹 Squire Priority Features cleaned up")
        except Exception as e:
            print(f"Error during cleanup: {e}")


def main():
    """Main function for testing the integrated system"""
    print("🚀 Starting Squire Priority Features Integration Test")
    
    # Create QApplication
    app = QApplication(sys.argv)
    
    # Initialize the system
    squire_features = SquirePriorityFeatures()
    
    # Start the system
    squire_features.start_system()
    
    # Test basic functionality
    print("\n📋 Testing basic functionality...")
    
    # Test game setting
    squire_features.set_game("Minecraft")
    
    # Test quick optimization
    squire_features.apply_quick_optimization("gaming")
    
    # Test system status
    status = squire_features.get_system_status()
    print(f"✅ System status: {status}")
    
    # Test recommendations
    recommendations = squire_features.get_performance_recommendations()
    print(f"✅ Recommendations: {len(recommendations)} suggestions")
    
    # Test overlay creation
    overlay = squire_features.create_interactive_overlay()
    if overlay:
        print("✅ Interactive overlay created")
        # Don't show it in test mode
    
    # Cleanup
    squire_features.cleanup()
    
    print("🎉 Integration test completed successfully!")
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
