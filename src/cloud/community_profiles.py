import json
from datetime import datetime
from pathlib import Path


class CommunityProfileManager:
    def __init__(self):
        self.community_profiles = {}
        self.downloaded_profiles = {}
        self.load_local_cache()

    def get_community_profiles(self, game_name):
        """Get community profiles for a game (with local cache)."""
        if game_name in self.community_profiles:
            return self.community_profiles[game_name]
        profiles = self._generate_mock_profiles(game_name)
        self.community_profiles[game_name] = profiles
        self.save_local_cache()
        return profiles

    def download_profile(self, profile_id, game_name):
        """Download and apply a community profile."""
        try:
            profiles = self.get_community_profiles(game_name)
            if profile_id in profiles:
                profile = profiles[profile_id]
                self.downloaded_profiles[profile_id] = {
                    **profile,
                    'downloaded_at': datetime.now().isoformat(),
                    'applied_count': 0,
                }
                self._apply_community_profile(profile)
                print(f"✅ Downloaded and applied community profile: {profile['name']}")
                return True
        except Exception as e:
            print(f"❌ Profile download failed: {e}")
        return False

    def upload_profile(self, profile_data):
        """Upload a user profile to community (mock)."""
        try:
            profile_id = f"user_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            community_profile = {
                'id': profile_id,
                'name': profile_data.get('name', 'Custom Profile'),
                'description': profile_data.get('description', 'User-created optimization profile'),
                'author': 'Anonymous User',
                'game': profile_data.get('game', 'unknown'),
                'optimizations': profile_data.get('optimizations', []),
                'system_requirements': profile_data.get('system_requirements', {}),
                'performance_impact': profile_data.get('performance_impact', 'Unknown'),
                'upload_date': datetime.now().isoformat(),
                'downloads': 0,
                'rating': 0,
                'rating_count': 0,
            }
            print(f"📤 Uploaded profile to community: {community_profile['name']}")
            return True
        except Exception as e:
            print(f"❌ Profile upload failed: {e}")
            return False

    def _generate_mock_profiles(self, game_name):
        base_profiles = {
            'competitive': {
                'name': 'Competitive Esports',
                'description': 'Maximum FPS for competitive gaming',
                'author': 'ProPlayer123',
                'downloads': 1542,
                'rating': 4.8,
                'rating_count': 289,
                'system_requirements': {'min_ram': 8, 'min_vram': 4},
                'performance_impact': 'High (+40-60% FPS)',
                'optimizations': [
                    'Lowest graphics settings',
                    'Maximum FPS cap removal',
                    'Network latency optimization',
                    'Background process minimization',
                    'Mouse input optimization',
                ],
                'tags': ['competitive', 'esports', 'high-fps'],
            },
            'balanced': {
                'name': 'Quality Balanced',
                'description': 'Great visuals with excellent performance',
                'author': 'GraphicsEnthusiast',
                'downloads': 892,
                'rating': 4.5,
                'rating_count': 156,
                'system_requirements': {'min_ram': 16, 'min_vram': 6},
                'performance_impact': 'Medium (+20-35% FPS)',
                'optimizations': [
                    'Optimized texture quality',
                    'Smart shadow rendering',
                    'Stable FPS targeting',
                    'Visual quality preservation',
                    'Anti-aliasing optimization',
                ],
                'tags': ['balanced', 'quality', 'stable'],
            },
            'streaming': {
                'name': 'Streaming Optimized',
                'description': 'Perfect for streaming and recording',
                'author': 'StreamMaster',
                'downloads': 623,
                'rating': 4.6,
                'rating_count': 98,
                'system_requirements': {'min_ram': 16, 'min_vram': 8},
                'performance_impact': 'Medium (+15-25% FPS)',
                'optimizations': [
                    'Encoder-friendly settings',
                    'Stable frame pacing',
                    'Background encoding optimization',
                    'Network bandwidth management',
                    'Overlay performance tuning',
                ],
                'tags': ['streaming', 'recording', 'stable'],
            },
        }
        return base_profiles

    def _apply_community_profile(self, profile):
        try:
            print(f"🎮 Applying community profile: {profile['name']}")
            for optimization in profile.get('optimizations', []):
                print(f"  ✅ Applying: {optimization}")
            profile_id = profile.get('id')
            if profile_id in self.downloaded_profiles:
                self.downloaded_profiles[profile_id]['applied_count'] += 1
            return True
        except Exception as e:
            print(f"❌ Profile application failed: {e}")
            return False

    def load_local_cache(self):
        try:
            cache_file = Path('community_cache.json')
            if cache_file.exists():
                with open(cache_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.community_profiles = data.get('profiles', {})
                    self.downloaded_profiles = data.get('downloaded', {})
        except Exception as e:
            print(f"❌ Load community cache failed: {e}")

    def save_local_cache(self):
        try:
            cache_data = {
                'profiles': self.community_profiles,
                'downloaded': self.downloaded_profiles,
                'last_updated': datetime.now().isoformat(),
            }
            with open('community_cache.json', 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, indent=2)
        except Exception as e:
            print(f"❌ Save community cache failed: {e}")

    def update_profiles_cache(self, profiles_list):
        """Replace shared profiles cache with a provided list from cloud and persist."""
        try:
            # Store under a special key; UI will read and filter as needed
            self.community_profiles['shared'] = {}
            for item in (profiles_list or []):
                pid = str(item.get('id') or item.get('name') or f"p_{len(self.community_profiles['shared'])}")
                self.community_profiles['shared'][pid] = item
            self.save_local_cache()
        except Exception as e:
            print(f"❌ Update profiles cache failed: {e}")

    def clear_temp_cache(self):
        """Clear temporary/in-memory caches to reduce memory usage."""
        try:
            # Keep downloaded_profiles but clear transient community cache
            self.community_profiles = {}
            self.save_local_cache()
            print("🧹 Community cache cleared")
        except Exception as e:
            print(f"❌ Clear cache failed: {e}")
