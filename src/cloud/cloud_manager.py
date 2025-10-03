import json
import hashlib
import base64
import os
from datetime import datetime
from pathlib import Path
from PyQt5.QtCore import QObject, pyqtSignal, QThread

try:
    import requests  # optional in mock mode
except Exception:
    requests = None


class CloudSyncWorker(QThread):
    sync_finished = pyqtSignal(bool, str)
    profiles_loaded = pyqtSignal(dict)

    def __init__(self, operation, data=None):
        super().__init__()
        self.operation = operation
        self.data = data

    def run(self):
        try:
            if self.operation == 'sync_profiles':
                success = self.sync_profiles()
                self.sync_finished.emit(success, "Profiles synced" if success else "Sync failed")
            elif self.operation == 'load_community_profiles':
                profiles = self.load_community_profiles()
                self.profiles_loaded.emit(profiles)
            elif self.operation == 'upload_profile':
                success = self.upload_profile()
                self.sync_finished.emit(success, "Profile shared" if success else "Upload failed")
        except Exception as e:
            print(f"❌ Cloud operation failed: {e}")
            self.sync_finished.emit(False, str(e))

    # Worker operations (mock implementations)
    def sync_profiles(self):
        try:
            payload = self.data or {}
            # If requests available and base_url provided, could POST here
            return True
        except Exception:
            return False

    def load_community_profiles(self):
        try:
            game_name = str(self.data or "")
            # Return mock profiles for the game
            return {
                'competitive': {
                    'name': 'Competitive Esports',
                    'description': 'Maximum FPS for competitive play',
                    'author': 'ProPlayer123',
                    'downloads': 1542,
                    'rating': 4.8,
                    'optimizations': [
                        'Lowest graphics settings',
                        'Maximum FPS cap removal',
                        'Network optimization',
                        'Background process minimization',
                    ],
                },
                'balanced': {
                    'name': 'Quality Balanced',
                    'description': 'Good visuals with high performance',
                    'author': 'GraphicsEnthusiast',
                    'downloads': 892,
                    'rating': 4.5,
                    'optimizations': [
                        'Medium graphics settings',
                        'Smart texture optimization',
                        'Stable FPS targeting',
                        'Visual quality preservation',
                    ],
                },
            }
        except Exception:
            return {}

    def upload_profile(self):
        try:
            payload = self.data or {}
            return True
        except Exception:
            return False


class CloudManager(QObject):
    # Enhanced cloud operation signals
    sync_completed = pyqtSignal(str, int)  # sync_type, items_count
    sync_failed = pyqtSignal(str, str)     # sync_type, error_message
    community_profiles_loaded = pyqtSignal(list)  # list of profiles
    profile_uploaded = pyqtSignal(str, str, bool)  # profile_name, profile_id, success
    profile_downloaded = pyqtSignal(str, bool)     # profile_name, success
    connection_status_changed = pyqtSignal(bool, str)  # connected, info
    # Progress signals
    sync_progress = pyqtSignal(int, str)  # percent, status

    def __init__(self, api_key=None):
        super().__init__()
        self.api_key = api_key
        self.base_url = "https://api.squire-optimizer.com/v1"  # Mock endpoint
        self.user_profiles = {}
        self.community_cache = {}
        self.connected = True  # mock connected by default

    def sync_profiles_to_cloud(self):
        """Sync optimization profiles to cloud (async)"""
        try:
            self.sync_progress.emit(5, "Preparing sync...")
        except Exception:
            pass
        worker = CloudSyncWorker('sync_profiles', self._get_sync_data())
        def on_finished(success: bool, msg: str):
            try:
                if success:
                    count = 0
                    try:
                        data = self._get_local_profiles()
                        count = sum(len(v) if isinstance(v, dict) else 0 for v in data.values())
                    except Exception:
                        count = 0
                    self.sync_completed.emit('profiles', int(count))
                    self.sync_progress.emit(100, "Profiles synced")
                else:
                    self.sync_failed.emit('profiles', msg or 'unknown error')
            except Exception:
                pass
        worker.sync_finished.connect(on_finished)
        worker.start()

    def load_community_profiles(self, game_name):
        """Load community profiles for a game (async)"""
        worker = CloudSyncWorker('load_community_profiles', game_name)
        def on_loaded(profiles_dict: dict):
            try:
                # convert dict->list of richer objects with id
                profiles_list = []
                for pid, p in (profiles_dict or {}).items():
                    p2 = dict(p)
                    p2['id'] = pid
                    profiles_list.append(p2)
                self.community_profiles_loaded.emit(profiles_list)
            except Exception:
                self.community_profiles_loaded.emit([])
        worker.profiles_loaded.connect(on_loaded)
        worker.start()

    def upload_community_profile(self, profile_data):
        """Upload a profile to share with community (async)"""
        worker = CloudSyncWorker('upload_profile', profile_data)
        def on_uploaded(success: bool, msg: str):
            try:
                name = str((profile_data or {}).get('name', 'Profile'))
                pid = str((profile_data or {}).get('id', ''))
                self.profile_uploaded.emit(name, pid, success)
                if not success:
                    self.sync_failed.emit('upload', msg or 'upload failed')
            except Exception:
                pass
        worker.sync_finished.connect(on_uploaded)
        worker.start()

    def connect_to_cloud(self):
        """Mock connect to cloud provider, emitting status and progress"""
        try:
            self.sync_progress.emit(10, "Connecting to cloud...")
            # mock work
            self.connected = True
            self.connection_status_changed.emit(True, "Connected to Squire Cloud")
            self.sync_progress.emit(100, "Connection established")
        except Exception as e:
            self.connected = False
            try:
                self.connection_status_changed.emit(False, str(e))
                self.sync_failed.emit('connection', str(e))
            except Exception:
                pass

    def _get_sync_data(self):
        """Prepare data for cloud sync"""
        return {
            'user_id': self._get_user_id(),
            'profiles': self._get_local_profiles(),
            # Additional system info can be added here if needed
        }
    def _get_local_profiles(self):
        """Get all local optimization profiles"""
        profiles = {
            'game_profiles': {},
            'system_profiles': {},
            'custom_tweaks': {},
        }
        try:
            if os.path.exists('game_profiles.json'):
                with open('game_profiles.json', 'r', encoding='utf-8') as f:
                    profiles['game_profiles'] = json.load(f)
            if os.path.exists('system_profiles.json'):
                with open('system_profiles.json', 'r', encoding='utf-8') as f:
                    profiles['system_profiles'] = json.load(f)
            if os.path.exists('custom_tweaks.json'):
                with open('custom_tweaks.json', 'r', encoding='utf-8') as f:
                    profiles['custom_tweaks'] = json.load(f)
        except Exception as e:
            print(f"❌ Load local profiles failed: {e}")
        return profiles

    def _get_user_id(self):
        try:
            import uuid
            hashed = hashlib.md5(str(uuid.getnode()).encode()).hexdigest()
            return hashed
        except Exception:
            return "anonymous_user"
