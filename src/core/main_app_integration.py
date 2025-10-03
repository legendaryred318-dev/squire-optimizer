"""
Integration code for main Squire application
Add these methods to your main application class
"""

def setup_advanced_features(self):
    """Setup performance profiles and interactive overlay"""
    try:
        # Setup performance profiles
        from core.performance_profiles import PerformanceProfiles
        self.performance_profiles = PerformanceProfiles()
        
        # Setup interactive overlay
        from core.enhanced_interactive_overlay import InteractiveOverlay
        self.interactive_overlay = InteractiveOverlay()
        self.interactive_overlay.set_performance_profiles(self.performance_profiles)
        
        # Connect signals
        self.interactive_overlay.profile_selected.connect(self.on_profile_selected)
        self.interactive_overlay.fps_limit_changed.connect(self.on_fps_limit_changed)
        
        # Connect game detection to auto-profiles
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.game_detected.connect(self.on_game_detected_for_profile)
        
        print("✅ Advanced features initialized")
        
    except Exception as e:
        print(f"❌ Advanced features setup failed: {e}")

def on_profile_selected(self, profile_name):
    """Handle profile selection"""
    try:
        success = self.performance_profiles.apply_profile(profile_name)
        if success:
            print(f"✅ Profile applied: {profile_name}")
        else:
            print(f"❌ Failed to apply profile: {profile_name}")
    except Exception as e:
        print(f"❌ Profile application error: {e}")

def on_fps_limit_changed(self, fps_limit):
    """Handle FPS limit change"""
    print(f"🎯 FPS limit changed to: {fps_limit}")
    # Integrate with your FPS monitoring system
    if hasattr(self, 'real_fps_master'):
        # Set FPS limit in your FPS monitoring system
        pass

def on_game_detected_for_profile(self, game_name):
    """Auto-apply game-specific profile"""
    try:
        profile_name = self.performance_profiles.create_game_specific_profile(game_name)
        self.performance_profiles.apply_profile(profile_name, game_name)
        print(f"🎮 Auto-applied profile for {game_name}: {profile_name}")
    except Exception as e:
        print(f"❌ Auto-profile failed for {game_name}: {e}")

def toggle_interactive_overlay(self):
    """Toggle interactive overlay visibility"""
    if hasattr(self, 'interactive_overlay'):
        if self.interactive_overlay.isVisible():
            self.interactive_overlay.hide()
        else:
            self.interactive_overlay.show()

def show_interactive_overlay(self):
    """Show the interactive overlay"""
    if hasattr(self, 'interactive_overlay'):
        self.interactive_overlay.show()
        self.interactive_overlay.raise_()
        self.interactive_overlay.activateWindow()

def hide_interactive_overlay(self):
    """Hide the interactive overlay"""
    if hasattr(self, 'interactive_overlay'):
        self.interactive_overlay.hide()

def get_active_profile_info(self):
    """Get information about the currently active profile"""
    if hasattr(self, 'performance_profiles'):
        return self.performance_profiles.get_active_profile_info()
    return None

def create_custom_profile(self, profile_name, settings):
    """Create a custom performance profile"""
    if hasattr(self, 'performance_profiles'):
        return self.performance_profiles.save_custom_profile(profile_name, settings)
    return False

def get_all_profiles(self):
    """Get all available performance profiles"""
    if hasattr(self, 'performance_profiles'):
        return self.performance_profiles.get_all_profiles()
    return {}

def apply_profile_by_name(self, profile_name, game_name=None):
    """Apply a profile by name"""
    if hasattr(self, 'performance_profiles'):
        return self.performance_profiles.apply_profile(profile_name, game_name)
    return False

def setup_hotkeys_for_overlay(self):
    """Setup hotkeys for overlay control"""
    try:
        # Example hotkey setup (adjust based on your hotkey system)
        if hasattr(self, 'hotkey_manager'):
            # Toggle overlay visibility
            self.hotkey_manager.register_hotkey(
                'Ctrl+Shift+O', 
                self.toggle_interactive_overlay,
                "Toggle Squire Control Panel"
            )
            
            # Quick profile switches
            self.hotkey_manager.register_hotkey(
                'Ctrl+Shift+1', 
                lambda: self.apply_profile_by_name("Ultra_Performance"),
                "Ultra Performance Profile"
            )
            
            self.hotkey_manager.register_hotkey(
                'Ctrl+Shift+2', 
                lambda: self.apply_profile_by_name("Balanced_Gaming"),
                "Balanced Gaming Profile"
            )
            
            self.hotkey_manager.register_hotkey(
                'Ctrl+Shift+3', 
                lambda: self.apply_profile_by_name("Silent_Mode"),
                "Silent Mode Profile"
            )
            
            print("✅ Overlay hotkeys registered")
            
    except Exception as e:
        print(f"❌ Hotkey setup failed: {e}")

def integrate_with_system_monitor(self):
    """Integrate with existing system monitor"""
    try:
        if hasattr(self, 'system_monitor'):
            # Connect performance profiles to system monitor
            self.performance_profiles.profile_applied.connect(
                self.system_monitor.on_profile_applied
            )
            
            # Connect overlay to system monitor for metrics
            if hasattr(self, 'interactive_overlay'):
                self.system_monitor.metrics_updated.connect(
                    self.interactive_overlay.update_metrics
                )
            
            print("✅ System monitor integration complete")
            
    except Exception as e:
        print(f"❌ System monitor integration failed: {e}")

def integrate_with_fps_monitor(self):
    """Integrate with existing FPS monitor"""
    try:
        if hasattr(self, 'real_fps_master'):
            # Connect FPS changes to overlay
            self.real_fps_master.fps_updated.connect(
                self.on_fps_updated_for_overlay
            )
            
            # Connect overlay FPS limit to FPS monitor
            if hasattr(self, 'interactive_overlay'):
                self.interactive_overlay.fps_limit_changed.connect(
                    self.real_fps_master.set_fps_limit
                )
            
            print("✅ FPS monitor integration complete")
            
    except Exception as e:
        print(f"❌ FPS monitor integration failed: {e}")

def on_fps_updated_for_overlay(self, fps_data):
    """Handle FPS updates for overlay display"""
    if hasattr(self, 'interactive_overlay'):
        # Update overlay with current FPS
        current_fps = fps_data.get('fps', 0)
        ping = fps_data.get('ping', 0)
        
        # Update metrics label
        self.interactive_overlay.metrics_label.setText(
            f"System: Active | FPS: {current_fps} | Ping: {ping} ms"
        )

def setup_profile_auto_detection(self):
    """Setup automatic profile detection based on running applications"""
    try:
        import psutil
        
        def check_running_games():
            """Check for running games and auto-apply profiles"""
            game_processes = {
                'minecraft': ['javaw.exe', 'minecraft.exe'],
                'roblox': ['roblox.exe', 'robloxplayer.exe'],
                'valorant': ['valorant.exe', 'valorant-win64-shipping.exe'],
                'cs2': ['cs2.exe'],
                'fortnite': ['fortnite.exe'],
                'aimlabs': ['aimlabs.exe']
            }
            
            running_games = []
            for proc in psutil.process_iter(['name']):
                try:
                    proc_name = proc.info['name'].lower()
                    for game, processes in game_processes.items():
                        if any(process.lower() in proc_name for process in processes):
                            if game not in running_games:
                                running_games.append(game)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            return running_games
        
        # Set up timer to check for games periodically
        self.game_detection_timer = QTimer()
        self.game_detection_timer.timeout.connect(lambda: self.auto_detect_games())
        self.game_detection_timer.start(5000)  # Check every 5 seconds
        
        print("✅ Profile auto-detection setup complete")
        
    except Exception as e:
        print(f"❌ Profile auto-detection setup failed: {e}")

def auto_detect_games(self):
    """Automatically detect running games and apply profiles"""
    try:
        import psutil
        
        game_processes = {
            'Minecraft': ['javaw.exe', 'minecraft.exe'],
            'Roblox': ['roblox.exe', 'robloxplayer.exe'],
            'Valorant': ['valorant.exe', 'valorant-win64-shipping.exe'],
            'CS2': ['cs2.exe'],
            'Fortnite': ['fortnite.exe'],
            'Aimlabs': ['aimlabs.exe']
        }
        
        current_games = []
        for proc in psutil.process_iter(['name']):
            try:
                proc_name = proc.info['name'].lower()
                for game, processes in game_processes.items():
                    if any(process.lower() in proc_name for process in processes):
                        if game not in current_games:
                            current_games.append(game)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        # Apply profiles for detected games
        for game in current_games:
            if hasattr(self, 'performance_profiles'):
                profile_name = self.performance_profiles.create_game_specific_profile(game)
                self.performance_profiles.apply_profile(profile_name, game)
                
    except Exception as e:
        print(f"❌ Auto-game detection error: {e}")

def cleanup_advanced_features(self):
    """Cleanup advanced features on application exit"""
    try:
        if hasattr(self, 'interactive_overlay'):
            self.interactive_overlay.close()
        
        if hasattr(self, 'game_detection_timer'):
            self.game_detection_timer.stop()
        
        print("✅ Advanced features cleaned up")
        
    except Exception as e:
        print(f"❌ Advanced features cleanup failed: {e}")

# Example usage in your main application:
"""
# In your main application __init__ method:
def __init__(self):
    # ... existing initialization code ...
    
    # Setup advanced features
    self.setup_advanced_features()
    self.setup_hotkeys_for_overlay()
    self.integrate_with_system_monitor()
    self.integrate_with_fps_monitor()
    self.setup_profile_auto_detection()

# In your main application closeEvent method:
def closeEvent(self, event):
    # ... existing cleanup code ...
    
    # Cleanup advanced features
    self.cleanup_advanced_features()
    
    event.accept()
"""
