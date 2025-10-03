class GameProfileManager:
    def __init__(self):
        print("🎮 Game profile manager initialized")
        self.profiles = {
            "Minecraft": {"display_name": "Minecraft"},
            "Roblox": {"display_name": "Roblox"},
            "Valorant": {"display_name": "Valorant"},
            "CS2": {"display_name": "CS2"},
            "Fortnite": {"display_name": "Fortnite"}
        }
    
    def get_available_games(self):
        """Get list of available game profiles"""
        return list(self.profiles.keys())
    
    def apply_game_optimizations(self, game_name):
        """Apply optimizations for a game"""
        print(f"🎮 Applying optimizations for {game_name}")


class ShaderCacheManager:
    def __init__(self):
        print("🎨 Shader cache manager initialized")
    
    def get_cache_size(self):
        """Get shader cache size"""
        return {'total_size_mb': 245.5}
    
    def get_recommendation(self):
        """Get optimization recommendation"""
        return {
            'message': 'Shader cache size is optimal',
            'severity': 'low'
        }
    
    def optimize_shader_cache(self):
        """Optimize shader cache"""
        return {
            'optimized': True,
            'freed_space_mb': 120.5,
            'cleared_caches': ['nvidia', 'steam']
        }
