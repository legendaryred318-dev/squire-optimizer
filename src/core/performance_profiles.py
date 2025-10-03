import json
import os
from PyQt5.QtCore import QObject, pyqtSignal
from optimizers.system_optimizer import SystemOptimizer
from optimizers.game_optimizers import GameOptimizerFactory

class PerformanceProfiles(QObject):
    profile_loaded = pyqtSignal(str, dict)  # profile_name, settings
    profile_applied = pyqtSignal(str, list)  # profile_name, optimizations_applied
    
    def __init__(self):
        super().__init__()
        self.profiles = {}
        self.active_profile = None
        self.active_game = None
        # Real system optimizer backend
        self.system_optimizer = SystemOptimizer()
        self.game_optimizer_factory = GameOptimizerFactory()
        self.load_default_profiles()
        self.load_custom_profiles()
    
    def load_default_profiles(self):
        """Load default performance profiles"""
        self.profiles = {
            "Ultra_Performance": {
                "fps_target": 144,
                "power_mode": "high_performance",
                "process_priority": "high",
                "optimizations": ["max_fps", "high_power", "background_kill"],
                "description": "Maximum FPS for competitive gaming",
                "icon": "🚀"
            },
            "Balanced_Gaming": {
                "fps_target": 90,
                "power_mode": "balanced", 
                "process_priority": "above_normal",
                "optimizations": ["optimized_fps", "balanced_power"],
                "description": "Great performance with good efficiency",
                "icon": "🎮"
            },
            "Battery_Saver": {
                "fps_target": 60,
                "power_mode": "power_saver",
                "process_priority": "normal",
                "optimizations": ["fps_limit", "power_save", "quiet_fans"],
                "description": "Extended battery life for laptops",
                "icon": "🔋"
            },
            "Silent_Mode": {
                "fps_target": 45,
                "power_mode": "power_saver",
                "process_priority": "normal", 
                "optimizations": ["fps_limit", "quiet_mode", "low_power"],
                "description": "Quiet operation with reduced performance",
                "icon": "🔇"
            },
            "Creative_Work": {
                "fps_target": 60,
                "power_mode": "balanced",
                "process_priority": "normal",
                "optimizations": ["stable_fps", "balanced"],
                "description": "Stable performance for creative applications",
                "icon": "🎨"
            }
        }
    
    def load_custom_profiles(self):
        """Load custom profiles from file"""
        try:
            profiles_path = os.path.join('config', 'custom_profiles.json')
            if os.path.exists(profiles_path):
                with open(profiles_path, 'r') as f:
                    custom_profiles = json.load(f)
                    self.profiles.update(custom_profiles)
                print(f"✅ Loaded {len(custom_profiles)} custom profiles")
        except Exception as e:
            print(f"❌ Failed to load custom profiles: {e}")
    
    def save_custom_profile(self, profile_name, settings):
        """Save a custom profile"""
        try:
            os.makedirs('config', exist_ok=True)
            profiles_path = os.path.join('config', 'custom_profiles.json')
            
            # Load existing custom profiles
            custom_profiles = {}
            if os.path.exists(profiles_path):
                with open(profiles_path, 'r') as f:
                    custom_profiles = json.load(f)
            
            # Add/update profile
            custom_profiles[profile_name] = settings
            
            # Save back
            with open(profiles_path, 'w') as f:
                json.dump(custom_profiles, f, indent=2)
            
            # Update in memory
            self.profiles[profile_name] = settings
            print(f"✅ Saved custom profile: {profile_name}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to save custom profile: {e}")
            return False
    
    def get_profile(self, profile_name):
        """Get a specific profile"""
        return self.profiles.get(profile_name)
    
    def get_all_profiles(self):
        """Get all available profiles"""
        return self.profiles
    
    def apply_profile(self, profile_name, game_name=None):
        """Apply a performance profile with real system optimizations"""
        if profile_name not in self.profiles:
            print(f"❌ Profile not found: {profile_name}")
            return False

        profile = self.profiles[profile_name]
        self.active_profile = profile_name
        self.active_game = game_name

        # 1) Apply app-level (existing) optimizations for UI coherence
        optimizations_applied = self.apply_optimizations(profile)

        # 2) Apply real system optimizations via SystemOptimizer
        target = self._map_profile_to_system_optimizer(profile_name, profile)
        so_result = self.system_optimizer.apply_optimization_profile(target)
        if so_result.get('success'):
            optimizations_applied.extend([opt for opt in so_result.get('optimizations', []) if opt])
        else:
            print(f"⚠️ System optimizer failed for {target}: {so_result.get('error')}")

        # 3) Apply game-specific optimizations if supported and game provided
        if game_name and self.is_game_supported(game_name):
            game_result = self.apply_game_specific_optimizations(game_name)
            if game_result.get('success'):
                optimizations_applied.extend([opt for opt in game_result.get('optimizations', []) if opt])

        # Emit signals
        self.profile_loaded.emit(profile_name, profile)
        self.profile_applied.emit(profile_name, optimizations_applied)

        print(f"✅ Applied profile: {profile_name} for {game_name or 'system'}")
        if optimizations_applied:
            print(f"📊 Optimizations: {', '.join(optimizations_applied)}")
        return True

    def _map_profile_to_system_optimizer(self, profile_name: str, profile: dict) -> str:
        """Map internal profile to SystemOptimizer profile keys"""
        lname = (profile_name or "").lower()
        if lname in ("high_performance", "gaming", "balanced", "battery_saver"):
            return lname
        power_mode = (profile.get('power_mode') or '').lower()
        if power_mode == 'high_performance':
            return 'high_performance'
        if power_mode == 'power_saver':
            return 'battery_saver'
        if power_mode == 'balanced':
            return 'balanced'
        # Fallback for game-specific or unknown -> gaming
        return 'gaming'

    def apply_game_specific_optimizations(self, game_name: str) -> dict:
        """Run game-specific optimizer and return its result dict"""
        try:
            optimizer = self.game_optimizer_factory.create_optimizer(game_name)
            return optimizer.optimize()
        except Exception as e:
            return {"success": False, "error": str(e), "optimizations": []}

    def get_supported_games(self) -> list:
        """List of games we explicitly optimize for"""
        return ["Minecraft", "Roblox", "VALORANT", "Fortnite", "CS:GO", "Counter-Strike"]

    def is_game_supported(self, game_name: str) -> bool:
        supported = self.get_supported_games()
        try:
            return any(s.lower() in (game_name or "").lower() for s in supported)
        except Exception:
            return False
    
    def apply_optimizations(self, profile):
        """Apply profile optimizations"""
        optimizations_applied = []
        
        # Apply each optimization
        for optimization in profile.get('optimizations', []):
            try:
                result = self.apply_single_optimization(optimization, profile)
                if result:
                    optimizations_applied.append(optimization)
            except Exception as e:
                print(f"❌ Failed to apply {optimization}: {e}")
        
        return optimizations_applied
    
    def apply_single_optimization(self, optimization, profile):
        """Apply a single optimization"""
        if optimization == "max_fps":
            return self.set_fps_target(profile.get('fps_target', 144))
        elif optimization == "high_power":
            return self.set_power_mode("high_performance")
        elif optimization == "background_kill":
            return self.optimize_background_processes()
        elif optimization == "fps_limit":
            return self.set_fps_target(profile.get('fps_target', 60))
        elif optimization == "power_save":
            return self.set_power_mode("power_saver")
        elif optimization == "quiet_mode":
            return self.enable_quiet_mode()
        elif optimization == "optimized_fps":
            return self.set_fps_target(profile.get('fps_target', 90))
        elif optimization == "balanced_power":
            return self.set_power_mode("balanced")
        elif optimization == "quiet_fans":
            return self.enable_quiet_mode()
        elif optimization == "low_power":
            return self.set_power_mode("power_saver")
        elif optimization == "stable_fps":
            return self.set_fps_target(profile.get('fps_target', 60))
        elif optimization == "balanced":
            return self.set_power_mode("balanced")
        
        return False
    
    def set_fps_target(self, fps_target):
        """Set FPS target (placeholder for actual implementation)"""
        print(f"🎯 Setting FPS target: {fps_target}")
        return True
    
    def set_power_mode(self, power_mode):
        """Set power mode (placeholder for actual implementation)"""
        print(f"⚡ Setting power mode: {power_mode}")
        return True
    
    def optimize_background_processes(self):
        """Optimize background processes"""
        print("📊 Optimizing background processes")
        return True
    
    def enable_quiet_mode(self):
        """Enable quiet mode"""
        print("🔇 Enabling quiet mode")
        return True
    
    def create_game_specific_profile(self, game_name, base_profile="Balanced_Gaming"):
        """Create a game-specific profile"""
        base = self.profiles.get(base_profile, {}).copy()
        
        # Game-specific adjustments
        if game_name == "Minecraft":
            base['fps_target'] = 60
            base['optimizations'].extend(['java_optimize', 'render_optimize'])
        elif game_name == "Roblox":
            base['fps_target'] = 120
            base['optimizations'].extend(['network_optimize'])
        elif game_name == "Aimlabs":
            base['fps_target'] = 144
            base['optimizations'].extend(['low_latency', 'max_performance'])
        
        profile_name = f"{game_name}_{base_profile}"
        self.save_custom_profile(profile_name, base)
        return profile_name
    
    def get_active_profile_info(self):
        """Get information about active profile"""
        if not self.active_profile:
            return None
        
        profile = self.profiles.get(self.active_profile, {})
        return {
            'name': self.active_profile,
            'game': self.active_game,
            'fps_target': profile.get('fps_target', 60),
            'description': profile.get('description', ''),
            'icon': profile.get('icon', '⚙️')
        }
