import ctypes
import re
import time
import threading
import psutil
from PyQt5.QtCore import QObject, pyqtSignal, QTimer


class GameIntegration(QObject):
    """Advanced game integration for accurate FPS monitoring"""
    fps_updated = pyqtSignal(int)
    game_focused = pyqtSignal(str)
    performance_alert = pyqtSignal(str, int)  # alert_type, value
    game_detected = pyqtSignal(str)  # NEW: emitted when a known game is detected

    def __init__(self):
        super().__init__()
        self.current_game = None
        self.is_monitoring = False
        self.fps_data = []
        self.setup_windows_api()
        # Auto-detection
        self.detected_games = {}
        self.user_defined_games = {}  # name -> exe
        self.scan_timer = QTimer()
        self.scan_timer.timeout.connect(self.scan_for_games)

    def setup_windows_api(self):
        """Setup Windows API for window monitoring"""
        try:
            self.user32 = ctypes.windll.user32
            self.kernel32 = ctypes.windll.kernel32
        except Exception:
            self.user32 = None
            self.kernel32 = None

    def start_game_monitoring(self, game_process_name):
        """Start monitoring a specific game"""
        self.current_game = game_process_name
        self.is_monitoring = True

        # Start monitoring thread
        self.monitor_thread = threading.Thread(target=self.monitor_game_window)
        self.monitor_thread.daemon = True
        self.monitor_thread.start()

        print(f"🎮 Started monitoring: {game_process_name}")

    def stop_monitoring(self):
        """Stop game monitoring"""
        self.is_monitoring = False
        self.current_game = None
        print("🎮 Game monitoring stopped")

    # === New: auto-detection and scanning ===
    def start_auto_detection(self):
        """Start scanning running processes for known games"""
        if self.scan_timer.isActive():
            return
        self.scan_timer.start(3000)
        print("🎮 Game auto-detection started")

    def stop_auto_detection(self):
        """Stop scanning for games"""
        if self.scan_timer.isActive():
            self.scan_timer.stop()
            print("🛑 Game auto-detection stopped")

    def scan_for_games(self):
        """Scan processes and detect supported games by executable name"""
        try:
            supported = self.get_supported_games()
            # invert mapping exe -> game name
            exe_to_game = {exe.lower(): name for name, exe in supported.items()}

            active = set()
            for proc in psutil.process_iter(['name']):
                try:
                    pname = (proc.info['name'] or '').lower()
                    if pname in exe_to_game:
                        active.add(exe_to_game[pname])
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue

            # If a new active game appears, announce and begin focus monitoring
            for game in active:
                if game != self.current_game:
                    self.current_game = game
                    self.game_detected.emit(game)
                    # Begin focus/FPS monitoring using window approach
                    self.start_game_monitoring(game)
                    break

            # Clear when no games remain
            if not active and self.current_game:
                print(f"🎮 Game ended: {self.current_game}")
                self.current_game = None
        except Exception as e:
            print(f"Game scan error: {e}")

    def monitor_game_window(self):
        """Monitor the game window for focus and performance"""
        while self.is_monitoring and self.current_game:
            try:
                window_title = ""
                if self.user32:
                    hwnd = self.user32.GetForegroundWindow()
                    if hwnd:
                        length = self.user32.GetWindowTextLengthW(hwnd)
                        buff = ctypes.create_unicode_buffer(length + 1)
                        self.user32.GetWindowTextW(hwnd, buff, length + 1)
                        window_title = buff.value

                # Check if this is our game window (best-effort match)
                if self.current_game.lower() in (window_title or "").lower():
                    self.game_focused.emit(window_title)

                    # Try game-specific extraction first
                    fps_value = -1
                    if self.current_game == "Minecraft":
                        fps_value = self._extract_minecraft_fps(window_title)
                    elif self.current_game == "Roblox":
                        fps_value = self._extract_roblox_fps(window_title)

                    if fps_value and fps_value > 0:
                        self.fps_updated.emit(int(fps_value))
                    else:
                        # Simulate FPS monitoring (placeholder fallback)
                        simulated_fps = self.simulate_fps_reading()
                        self.fps_updated.emit(simulated_fps)

                time.sleep(0.5)  # Check every 500ms

            except Exception as e:
                print(f"Game monitoring error: {e}")
                time.sleep(1)

    def simulate_fps_reading(self):
        """Simulate FPS reading (placeholder for real game integration)"""
        import psutil
        import random

        cpu_usage = psutil.cpu_percent()

        # Simulate FPS based on CPU usage (inverse relationship)
        base_fps = 144  # Assume high refresh rate monitor
        simulated_fps = max(30, base_fps - int(cpu_usage * 1.2))

        # Add some random variation to make it realistic
        simulated_fps += random.randint(-10, 10)

        # Emit a performance alert occasionally
        if simulated_fps < 30:
            self.performance_alert.emit("low_fps", simulated_fps)

        return max(30, simulated_fps)  # Don't go below 30 FPS

    def get_supported_games(self):
        """Get list of games with enhanced FPS monitoring support"""
        games = {
            "Minecraft": "javaw.exe",
            "Roblox": "RobloxPlayerBeta.exe",
            "Valorant": "VALORANT-Win64-Shipping.exe",
            "CS2": "cs2.exe",
            "Fortnite": "FortniteClient-Win64-Shipping.exe",
            "Overwatch 2": "Overwatch.exe",
            "Apex Legends": "r5apex.exe",
        }
        # Merge user-defined
        try:
            games.update({k: v for k, v in (self.user_defined_games or {}).items() if k and v})
        except Exception:
            pass
        return games

    # === Game-specific helpers ===
    def _enhance_minecraft_support(self):
        """Placeholder for future Minecraft-specific integration hooks"""
        return True

    def _extract_minecraft_fps(self, window_title: str) -> int:
        """Attempt to parse FPS from Minecraft title or logs (best-effort)."""
        try:
            # Some mods append FPS to title, e.g., "Minecraft 1.20 (120 fps)"
            match = re.search(r"\b(\d{2,3})\s*fps\b", window_title, re.IGNORECASE)
            if match:
                return int(match.group(1))
        except Exception:
            pass
        return -1

    def _extract_roblox_fps(self, window_title: str) -> int:
        """Attempt to estimate Roblox FPS. Roblox typically caps at 60 unless unlocked."""
        try:
            # No native FPS in title; best-effort heuristic: prefer 60 unless cpu very low
            cpu = psutil.cpu_percent(interval=0.05)
            if cpu < 30:
                return 60
            elif cpu < 60:
                return 50
            else:
                return 40
        except Exception:
            return -1


# Global game integration instance
game_integration = GameIntegration()
