import psutil
import time
import threading
from PyQt5.QtCore import QObject, pyqtSignal


class GameDetector(QObject):
    game_detected = pyqtSignal(str)
    game_ended = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.running_games = set()
        self.is_monitoring = False
        self.monitor_thread = None

        # Expanded game process patterns
        self.game_patterns = {
            'minecraft': ['javaw.exe', 'minecraft', 'minecraftlauncher'],
            'valorant': ['valorant.exe', 'riot client', 'riotclientservices'],
            'fortnite': ['fortniteclient-win64-shipping.exe', 'fortnite'],
            'roblox': ['robloxplayerbeta.exe', 'roblox'],
            'csgo': ['cs2.exe', 'csgo.exe', 'counter-strike'],
            'overwatch': ['overwatch.exe', 'overwatch'],
            'wow': ['wow.exe', 'world of warcraft'],
            'diablo': ['diablo iv.exe', 'diablo'],
            'apex': ['r5apex.exe', 'apex legends'],
            'warzone': ['modernwarfare.exe', 'cod.exe', 'call of duty'],
            'genshin impact': ['genshinimpact.exe', 'yuan'],
            'league of legends': ['league of legends.exe', 'league'],
            'dota2': ['dota2.exe', 'dota'],
            'elden ring': ['eldenring.exe'],
            'cyberpunk': ['cyberpunk2077.exe'],
            'starfield': ['starfield.exe'],
            'bg3': ['bg3.exe', 'baldursgate3'],
            'warthunder': ['aces.exe'],
            'rainbow six': ['rainbowsix'],
            'destiny2': ['destiny2.exe'],
        }

    def start_monitoring(self):
        """Start monitoring for games"""
        if self.is_monitoring:
            return
        self.is_monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
        print("🎮 Game detector started - monitoring for games...")

    def stop_monitoring(self):
        """Stop game monitoring"""
        self.is_monitoring = False
        if self.monitor_thread:
            try:
                self.monitor_thread.join(timeout=2.0)
            except Exception:
                pass
        print("🛑 Game detector stopped")

    def _monitor_loop(self):
        """Main monitoring loop"""
        while self.is_monitoring:
            try:
                current_games = self._detect_running_games()

                # New games started
                for game in current_games - self.running_games:
                    try:
                        print(f"🎯 Game detected: {game}")
                        self.game_detected.emit(game)
                    except Exception:
                        pass

                # Games ended
                for game in self.running_games - current_games:
                    try:
                        print(f"🔚 Game ended: {game}")
                        self.game_ended.emit(game)
                    except Exception:
                        pass

                self.running_games = current_games
                time.sleep(5)
            except Exception as e:
                print(f"❌ Game detection error: {e}")
                time.sleep(10)

    def _detect_running_games(self):
        """Detect currently running games"""
        running_games = set()
        for proc in psutil.process_iter(['name', 'exe']):
            try:
                proc_name = (proc.info.get('name') or '').lower()
                proc_exe = (proc.info.get('exe') or '').lower()
                for game_name, patterns in self.game_patterns.items():
                    for pattern in patterns:
                        if pattern in proc_name or pattern in proc_exe:
                            running_games.add(game_name)
                            break
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return running_games

    def add_custom_game(self, game_name, process_patterns):
        self.game_patterns[game_name.lower()] = [p.lower() for p in process_patterns]
        print(f"✅ Added custom game: {game_name}")

    def get_detected_games(self):
        return list(self.running_games)

    def is_game_running(self, game_name):
        return game_name.lower() in self.running_games
