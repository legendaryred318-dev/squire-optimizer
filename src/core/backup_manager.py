import json
import shutil
import os
from datetime import datetime
from pathlib import Path
from PyQt5.QtCore import QObject, pyqtSignal


class BackupManager(QObject):
    backup_created = pyqtSignal(str)  # backup_id
    backup_restored = pyqtSignal(str)  # backup_id
    backup_deleted = pyqtSignal(str)  # backup_id

    def __init__(self):
        super().__init__()
        self.backups_dir = Path("backups")
        self.backups_dir.mkdir(exist_ok=True)
        self.backups_metadata = {}
        # Metadata file path for persistence
        self.metadata_file = self.backups_dir / "metadata.json"
        self.load_metadata()

    def create_backup(self, backup_name="manual_backup"):
        """Create a comprehensive system backup"""
        try:
            backup_id = f"{backup_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            backup_path = self.backups_dir / backup_id
            # Create backup directory
            backup_path.mkdir(exist_ok=True)

            components_backed_up = []

            if self._backup_game_configs(backup_path):
                components_backed_up.append("Game Configs")
            if self._backup_optimizer_settings(backup_path):
                components_backed_up.append("Optimizer Settings")
            if self._backup_system_settings(backup_path):
                components_backed_up.append("System Settings")

            self.backups_metadata[backup_id] = {
                'id': backup_id,
                'name': backup_name,
                'created_at': datetime.now().isoformat(),
                'size': self._get_folder_size(backup_path),
                'components': components_backed_up,
                'component_count': len(components_backed_up)
            }

            self.save_metadata()
            self.backup_created.emit(backup_id)

            print(f"✅ Backup created: {backup_id} ({len(components_backed_up)} components)")
            return backup_id
        except Exception as e:
            print(f"❌ Backup creation failed: {e}")
            return None

    def _backup_game_configs(self, backup_path: Path):
        try:
            games_config_paths = {
                'minecraft': Path(os.getenv('APPDATA') or '') / '.minecraft',
                'valorant': Path(os.getenv('LOCALAPPDATA') or '') / 'VALORANT',
                'fortnite': Path(os.getenv('LOCALAPPDATA') or '') / 'FortniteGame',
                'roblox': Path(os.getenv('LOCALAPPDATA') or '') / 'Roblox'
            }
            games_dir = backup_path / "games"
            games_dir.mkdir(exist_ok=True)
            backed_up = False
            for game_name, config_path in games_config_paths.items():
                try:
                    if config_path and config_path.exists():
                        dest_path = games_dir / game_name
                        if dest_path.exists():
                            shutil.rmtree(dest_path)
                        shutil.copytree(
                            config_path,
                            dest_path,
                            ignore=shutil.ignore_patterns('*.log', 'cache', 'Cache', 'Logs', '*.tmp')
                        )
                        backed_up = True
                except Exception as e:
                    print(f"  ⚠️ Could not backup {game_name}: {e}")
            return backed_up
        except Exception as e:
            print(f"❌ Game config backup failed: {e}")
            return False

    def _backup_optimizer_settings(self, backup_path: Path):
        try:
            settings_files = ['schedules.json', 'achievements.json', 'game_profiles.json']
            settings_dir = backup_path / "optimizer"
            settings_dir.mkdir(exist_ok=True)
            any_copied = False
            for file_name in settings_files:
                file_path = Path(file_name)
                if file_path.exists():
                    try:
                        shutil.copy2(file_path, settings_dir / file_name)
                        any_copied = True
                    except Exception as e:
                        print(f"  ⚠️ Could not backup {file_name}: {e}")
            settings_summary = {
                'backup_time': datetime.now().isoformat(),
                'backed_up_files': [p.name for p in settings_dir.iterdir() if p.is_file()]
            }
            with open(settings_dir / 'backup_info.json', 'w', encoding='utf-8') as f:
                json.dump(settings_summary, f, indent=2)
            return any_copied
        except Exception as e:
            print(f"❌ Optimizer settings backup failed: {e}")
            return False

    def _backup_system_settings(self, backup_path: Path):
        try:
            system_dir = backup_path / "system"
            system_dir.mkdir(exist_ok=True)
            try:
                result = subprocess.run(
                    ['powercfg', '/export', str(system_dir / 'high_performance.pow'), '8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c'],
                    capture_output=True, text=True, timeout=30
                )
                if result.returncode == 0:
                    return True
            except Exception:
                pass
            return False
        except Exception as e:
            print(f"❌ System settings backup failed: {e}")
            return False

    def restore_backup(self, backup_id: str):
        try:
            if backup_id not in self.backups_metadata:
                print(f"❌ Backup not found: {backup_id}")
                return False
            backup_path = self.backups_dir / backup_id
            if not backup_path.exists():
                print(f"❌ Backup directory not found: {backup_path}")
                return False
            print(f"🔄 Restoring backup: {backup_id}")
            restored = False
            if self._restore_game_configs(backup_path):
                restored = True
            if self._restore_optimizer_settings(backup_path):
                restored = True
            if self._restore_system_settings(backup_path):
                restored = True
            if restored:
                self.backup_restored.emit(backup_id)
                print(f"✅ Backup restored: {backup_id}")
            return restored
        except Exception as e:
            print(f"❌ Backup restoration failed: {e}")
            return False

    def _restore_game_configs(self, backup_path: Path):
        try:
            games_dir = backup_path / "games"
            if not games_dir.exists():
                return False
            restored_any = False
            for game_dir in games_dir.iterdir():
                if not game_dir.is_dir():
                    continue
                game_name = game_dir.name
                orig = self._get_game_original_path(game_name)
                if not orig:
                    continue
                try:
                    if orig.exists():
                        temp_backup = orig.parent / f"{orig.name}_temp_backup"
                        if temp_backup.exists():
                            shutil.rmtree(temp_backup)
                        shutil.copytree(orig, temp_backup)
                        shutil.rmtree(orig)
                    shutil.copytree(game_dir, orig)
                    print(f"  ✅ Restored {game_name} configs")
                    restored_any = True
                except Exception as e:
                    print(f"  ❌ Failed to restore {game_name}: {e}")
            return restored_any
        except Exception as e:
            print(f"❌ Game config restoration failed: {e}")
            return False

    def _restore_optimizer_settings(self, backup_path: Path):
        try:
            settings_dir = backup_path / "optimizer"
            if not settings_dir.exists():
                return False
            restored = False
            for settings_file in settings_dir.iterdir():
                if settings_file.is_file() and settings_file.name != 'backup_info.json':
                    try:
                        shutil.copy2(settings_file, settings_file.name)
                        print(f"  ✅ Restored {settings_file.name}")
                        restored = True
                    except Exception as e:
                        print(f"  ❌ Failed to restore {settings_file.name}: {e}")
            return restored
        except Exception as e:
            print(f"❌ Optimizer settings restoration failed: {e}")
            return False

    def _restore_system_settings(self, backup_path: Path):
        try:
            system_dir = backup_path / "system"
            pow_file = system_dir / "high_performance.pow"
            if pow_file.exists():
                try:
                    result = subprocess.run(
                        ['powercfg', '/import', str(pow_file)],
                        capture_output=True, text=True, timeout=30
                    )
                    if result.returncode == 0:
                        print("  ✅ Restored power plan")
                        return True
                except Exception as e:
                    print(f"  ❌ Failed to restore power plan: {e}")
            return False
        except Exception as e:
            print(f"❌ System settings restoration failed: {e}")
            return False

    def _get_game_original_path(self, game_name: str):
        paths = {
            'minecraft': Path(os.getenv('APPDATA') or '') / '.minecraft',
            'valorant': Path(os.getenv('LOCALAPPDATA') or '') / 'VALORANT',
            'fortnite': Path(os.getenv('LOCALAPPDATA') or '') / 'FortniteGame',
            'roblox': Path(os.getenv('LOCALAPPDATA') or '') / 'Roblox'
        }
        return paths.get(game_name)

    def get_available_backups(self):
        return self.backups_metadata

    def delete_backup(self, backup_id: str):
        try:
            backup_path = self.backups_dir / backup_id
            if backup_path.exists():
                shutil.rmtree(backup_path)
            if backup_id in self.backups_metadata:
                del self.backups_metadata[backup_id]
                self.save_metadata()
            self.backup_deleted.emit(backup_id)
            print(f"✅ Backup deleted: {backup_id}")
            return True
        except Exception as e:
            print(f"❌ Backup deletion failed: {e}")
            return False

    # === Metadata persistence ===
    def load_metadata(self):
        """Load backup metadata from file into self.backups_metadata"""
        try:
            if self.metadata_file.exists():
                with open(self.metadata_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # ensure dict structure
                    if isinstance(data, dict):
                        self.backups_metadata = data
                    else:
                        self.backups_metadata = {}
            else:
                self.backups_metadata = {}
                self.save_metadata()
        except Exception as e:
            print(f"❌ Failed to load backup metadata: {str(e)}")
            self.backups_metadata = {}

    def save_metadata(self):
        """Save backup metadata dictionary to file"""
        try:
            os.makedirs(str(self.backups_dir), exist_ok=True)
            with open(self.metadata_file, 'w', encoding='utf-8') as f:
                json.dump(self.backups_metadata, f, indent=2)
        except Exception as e:
            print(f"❌ Failed to save backup metadata: {str(e)}")
