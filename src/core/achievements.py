import json
import os
from datetime import datetime
from typing import Dict, Callable


class AchievementSystem:
    def __init__(self, overlay_callback: Callable | None = None):
        self.achievements = self.load_achievement_definitions()
        self.unlocked_achievements = self.load_unlocked_achievements()
        self.overlay_callback = overlay_callback  # Callback to show notifications in overlay

        # Tracking counters
        self.optimization_count = 0
        self.games_optimized = set()
        self.profiles_used = set()
        self.fps_boosts: Dict[str, int] = {}

    def set_overlay_callback(self, callback: Callable | None):
        self.overlay_callback = callback

    def load_achievement_definitions(self) -> Dict:
        """Load all achievement definitions"""
        return {
            "first_blood": {
                "name": "🔧 First Blood",
                "description": "Apply your first optimization",
                "icon": "🔧",
                "points": 10,
                "hidden": False,
                "condition": lambda stats: stats.get('optimization_count', 0) >= 1
            },
            "power_user": {
                "name": "💪 Power User",
                "description": "Apply 10 optimizations total",
                "icon": "💪",
                "points": 25,
                "hidden": False,
                "condition": lambda stats: stats.get('optimization_count', 0) >= 10
            },
            "master_optimizer": {
                "name": "⚡ Master Optimizer",
                "description": "Apply 50 optimizations total",
                "icon": "⚡",
                "points": 50,
                "hidden": False,
                "condition": lambda stats: stats.get('optimization_count', 0) >= 50
            },
            "game_collector": {
                "name": "🎮 Game Collector",
                "description": "Optimize 5 different games",
                "icon": "🎮",
                "points": 30,
                "hidden": False,
                "condition": lambda stats: len(stats.get('games_optimized', set())) >= 5
            },
            "profile_explorer": {
                "name": "🔍 Profile Explorer",
                "description": "Use all performance profiles",
                "icon": "🔍",
                "points": 20,
                "hidden": False,
                "condition": lambda stats: len(stats.get('profiles_used', set())) >= 4
            },
            "minecraft_specialist": {
                "name": "⛏️ Minecraft Specialist",
                "description": "Optimize Minecraft 3 times",
                "icon": "⛏️",
                "points": 15,
                "hidden": False,
                "condition": lambda stats: stats.get('minecraft_optimizations', 0) >= 3
            },
            "valorant_pro": {
                "name": "🎯 VALORANT Pro",
                "description": "Optimize VALORANT with all tweaks",
                "icon": "🎯",
                "points": 25,
                "hidden": False,
                "condition": lambda stats: stats.get('valorant_optimized', False)
            },
            "fps_booster": {
                "name": "🚀 FPS Booster",
                "description": "Achieve 50%+ FPS boost in any game",
                "icon": "🚀",
                "points": 40,
                "hidden": False,
                "condition": lambda stats: any(boost >= 50 for boost in stats.get('fps_boosts', {}).values())
            },
            "daily_optimizer": {
                "name": "📅 Daily Optimizer",
                "description": "Use the optimizer for 7 consecutive days",
                "icon": "📅",
                "points": 35,
                "hidden": True,
                "condition": lambda stats: stats.get('consecutive_days', 0) >= 7
            },
            "completionist": {
                "name": "🏆 Completionist",
                "description": "Unlock all other achievements",
                "icon": "🏆",
                "points": 100,
                "hidden": True,
                "condition": lambda stats: len(stats.get('unlocked_achievements', set())) >= len(self.achievements) - 1
            }
        }

    def check_optimization_achievements(self, profile_name: str, result: Dict):
        """Check achievements after optimization"""
        # Update counters
        self.optimization_count += 1
        self.profiles_used.add(profile_name)

        # Track game optimizations
        game_name = result.get("game")
        if game_name:
            self.games_optimized.add(game_name)

            # Game-specific tracking
            if "minecraft" in game_name.lower():
                current = getattr(self, 'minecraft_optimizations', 0)
                setattr(self, 'minecraft_optimizations', current + 1)
            elif "valorant" in game_name.lower():
                # Mark VALORANT as fully optimized if all tweaks applied
                optimizations = result.get("all_optimizations", [])
                if len(optimizations) >= 4:  # If most tweaks applied
                    setattr(self, 'valorant_optimized', True)

        # Check FPS boosts
        estimated_boost = result.get("estimated_fps_boost", "0%")
        if isinstance(estimated_boost, str) and "%" in estimated_boost:
            try:
                boost_value = int(estimated_boost.split("%")[0].split("-")[-1])
                self.fps_boosts[game_name or "system"] = boost_value
            except Exception:
                pass

        # Check all achievements
        self.check_all_achievements()

        # Save progress
        self.save_unlocked_achievements()

    def check_all_achievements(self):
        """Check all achievements against current stats"""
        current_stats = self.get_current_stats()

        for achievement_id, achievement in self.achievements.items():
            if achievement_id not in self.unlocked_achievements:
                try:
                    if achievement["condition"](current_stats):
                        self.unlock_achievement(achievement_id)
                except Exception:
                    # Ignore bad conditions
                    pass

    def unlock_achievement(self, achievement_id: str):
        """Unlock an achievement with notification"""
        achievement = self.achievements[achievement_id]

        self.unlocked_achievements[achievement_id] = {
            "unlocked_at": datetime.now().isoformat(),
            "points": achievement["points"],
            "name": achievement["name"],
        }

        # Show notification
        self.show_achievement_notification(achievement)

        print(f"🏆 Achievement unlocked: {achievement['name']} (+{achievement['points']} points)")

    def show_achievement_notification(self, achievement: Dict):
        """Show achievement notification in overlay"""
        try:
            message = f"🏆 {achievement['name']}\n{achievement['description']}\n+{achievement['points']} points"
            if self.overlay_callback:
                # Pass a simple interface: (type, message)
                self.overlay_callback("achievement", message)
            else:
                print(f"🎉 ACHIEVEMENT: {achievement['name']} - {achievement['description']}")
        except Exception:
            pass

    def get_current_stats(self) -> Dict:
        """Get current statistics for achievement conditions"""
        return {
            'optimization_count': self.optimization_count,
            'games_optimized': self.games_optimized,
            'profiles_used': self.profiles_used,
            'minecraft_optimizations': getattr(self, 'minecraft_optimizations', 0),
            'valorant_optimized': getattr(self, 'valorant_optimized', False),
            'fps_boosts': self.fps_boosts,
            'unlocked_achievements': set(self.unlocked_achievements.keys()),
            'consecutive_days': self.calculate_consecutive_days(),
        }

    def calculate_consecutive_days(self) -> int:
        """Calculate consecutive days of optimizer usage (placeholder)"""
        return min(7, self.optimization_count // 2)

    def load_unlocked_achievements(self) -> Dict:
        """Load unlocked achievements from file"""
        try:
            if os.path.exists('achievements.json'):
                with open('achievements.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading achievements: {e}")
        return {}

    def save_unlocked_achievements(self):
        """Save unlocked achievements to file"""
        try:
            with open('achievements.json', 'w', encoding='utf-8') as f:
                json.dump(self.unlocked_achievements, f, indent=2)
        except Exception as e:
            print(f"Error saving achievements: {e}")

    def get_progress(self) -> Dict:
        """Get achievement progress summary"""
        total_points = sum(ach["points"] for ach in self.unlocked_achievements.values()) if self.unlocked_achievements else 0
        unlocked_count = len(self.unlocked_achievements)
        total_count = len(self.achievements)

        return {
            "unlocked": unlocked_count,
            "total": total_count,
            "points": total_points,
            "progress_percentage": (unlocked_count / total_count) * 100 if total_count > 0 else 0,
            "next_achievement": self.get_next_achievement(),
        }

    def get_next_achievement(self) -> str:
        """Get the next closest achievement to unlock"""
        for achievement_id, achievement in self.achievements.items():
            if achievement_id not in self.unlocked_achievements:
                return achievement["name"]
        return "All achievements unlocked! 🏆"


# Global instance for backward compatibility
achievements = AchievementSystem()

