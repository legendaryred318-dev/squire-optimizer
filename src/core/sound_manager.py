import os
import sys
from pathlib import Path
from PyQt5.QtCore import QObject, QUrl, pyqtSignal, QTimer, QSettings
from PyQt5.QtMultimedia import QSoundEffect, QMediaPlayer, QMediaContent


class SoundManager(QObject):
    sound_played = pyqtSignal(str)
    music_changed = pyqtSignal(bool)
    
    def __init__(self):
        super().__init__()
        self.sounds = {}
        self.enabled = True
        self.music_enabled = False
        self.volume = 80
        self.music_player = QMediaPlayer()
        self.settings = QSettings("Squire Technologies", "Squire Optimizer")
        self.load_settings()
        self.setup_sounds()
        print("🔊 Advanced medieval sound manager initialized!")
    
    def load_settings(self):
        """Load sound settings from registry"""
        try:
            self.enabled = self.settings.value("sounds/enabled", True, type=bool)
            self.music_enabled = self.settings.value("sounds/music_enabled", False, type=bool)
            self.volume = self.settings.value("sounds/volume", 80, type=int)
        except Exception:
            # Fallback defaults
            self.enabled = True
            self.music_enabled = False
            self.volume = 80
    
    def save_settings(self):
        """Save sound settings to registry"""
        try:
            self.settings.setValue("sounds/enabled", self.enabled)
            self.settings.setValue("sounds/music_enabled", self.music_enabled)
            self.settings.setValue("sounds/volume", self.volume)
        except Exception:
            pass
    
    def setup_sounds(self):
        """Setup medieval sound effects with real audio files"""
        self.sound_files = {
            # UI Sounds
            'click': 'ui/click.wav',
            'hover': 'ui/hover.wav', 
            'page_turn': 'ui/page_turn.wav',
            'notification': 'ui/notification.wav',
            
            # Effect Sounds
            'sword_clash': 'effects/sword_clash.wav',
            'magic_spell': 'effects/magic_spell.wav',
            'fanfare': 'effects/fanfare.wav',
            'trumpet': 'effects/trumpet.wav',
            'achievement': 'effects/achievement.wav',
            'error': 'effects/error_buzz.wav',
            
            # Game Detection Sounds
            'game_detected': 'effects/trumpet.wav',
            'minecraft': 'games/minecraft_detect.wav',
            'roblox': 'games/roblox_detect.wav',
            'valorant': 'games/valorant_detect.wav'
        }
        
        self.load_sound_files()
        self.setup_music()
    
    def load_sound_files(self):
        """Load actual sound files from assets directory"""
        base_path = Path('assets/sounds')
        
        for sound_name, relative_path in self.sound_files.items():
            effect = QSoundEffect()
            sound_path = base_path / relative_path
            
            if sound_path.exists():
                effect.setSource(QUrl.fromLocalFile(str(sound_path)))
                effect.setVolume(self.volume / 100.0)
                print(f"🔊 Loaded: {relative_path}")
            else:
                # Create placeholder sound file programmatically
                print(f"🔊 Placeholder for: {relative_path}")
                # We'll use fallback for missing files
                
            self.sounds[sound_name] = effect
    
    def setup_music(self):
        """Setup background music"""
        music_path = Path('assets/sounds/background/medieval_theme.mp3')
        if music_path.exists():
            self.music_player.setMedia(QMediaContent(QUrl.fromLocalFile(str(music_path))))
            self.music_player.setVolume(30)  # Lower volume for background music
    
    def play_sound(self, sound_name, volume=100):
        """Play a medieval sound effect"""
        if not self.enabled:
            return
            
        try:
            # Sound descriptions for console feedback
            sound_descriptions = {
                'click': "⚔️ Sword click",
                'hover': "🎯 Arrow hover", 
                'page_turn': "📖 Parchment turn",
                'notification': "🔔 Royal notification",
                'sword_clash': "⚔️ Sword clash",
                'magic_spell': "✨ Magic spell",
                'fanfare': "🎉 Victory fanfare", 
                'trumpet': "🎺 Royal trumpet",
                'achievement': "🏆 Achievement unlocked",
                'game_detected': "🎮 Game detected",
                'minecraft': "⛏️ Minecraft detected",
                'roblox': "🧱 Roblox detected",
                'valorant': "🔫 Valorant detected"
            }
            
            description = sound_descriptions.get(sound_name, f"🔊 {sound_name}")
            print(description)
            
            # Emit signal for UI feedback
            self.sound_played.emit(sound_name)
            
            # Play actual sound if available
            if sound_name in self.sounds:
                effect = self.sounds[sound_name]
                effect.setVolume((volume or self.volume) / 100.0)
                
                if effect.source().isValid():
                    effect.play()
                else:
                    self.play_fallback_sound(sound_name)
            else:
                self.play_fallback_sound(sound_name)
                
        except Exception as e:
            print(f"Sound error: {e}")
            self.play_fallback_sound(sound_name)
    
    def play_fallback_sound(self, sound_name):
        """Play fallback sounds using system beeps"""
        try:
            import winsound
            # Medieval-themed beep frequencies (musical notes)
            beep_params = {
                'click': (659, 100),      # E5
                'hover': (784, 80),       # G5  
                'page_turn': (523, 150),  # C5
                'notification': (1047, 200), # C6
                'sword_clash': (330, 300), # E4
                'magic_spell': (880, 400), # A5
                'fanfare': ((659, 100), (784, 100), (1047, 200)), # Fanfare sequence
                'trumpet': (880, 300),    # A5
                'achievement': (1047, 500), # C6 long
                'game_detected': (659, 250) # E5
            }
            
            params = beep_params.get(sound_name, (440, 200))
            if isinstance(params, tuple) and len(params) == 2 and isinstance(params[0], int):
                winsound.Beep(params[0], params[1])
            else:
                # Handle sequences
                for freq, duration in params:
                    winsound.Beep(freq, duration)
        except Exception as e:
            print(f"Fallback sound error: {e}")
    
    def play_optimization_sequence(self):
        """Play epic optimization sound sequence"""
        if not self.enabled:
            return
            
        print("🎵 Starting optimization sequence...")
        self.play_sound('magic_spell', 90)
        QTimer.singleShot(500, lambda: self.play_sound('sword_clash', 85))
        QTimer.singleShot(1200, lambda: self.play_sound('fanfare', 95))
    
    def play_achievement_sequence(self):
        """Play achievement unlock sequence"""
        if not self.enabled:
            return
            
        self.play_sound('trumpet', 100)
        QTimer.singleShot(300, lambda: self.play_sound('achievement', 110))
        QTimer.singleShot(800, lambda: self.play_sound('fanfare', 105))

    def play_game_detected_sound(self, game_name):
        """Play specific game detection sound"""
        game_sounds = {
            'Minecraft': 'minecraft',
            'Roblox': 'roblox', 
            'Valorant': 'valorant',
            'CS2': 'game_detected',
            'Fortnite': 'game_detected'
        }
        
        sound = game_sounds.get(game_name, 'game_detected')
        self.play_sound(sound, 95)
    
    def set_volume(self, volume):
        """Set master volume (0-100)"""
        self.volume = max(0, min(100, volume))
        
        for effect in self.sounds.values():
            effect.setVolume(self.volume / 100.0)
            
        # Music volume is separate (softer)
        try:
            self.music_player.setVolume(self.volume // 3)
        except Exception:
            pass
        
        print(f"🔊 Volume set to {self.volume}%")
        self.save_settings()
    
    def toggle_sounds(self, enabled):
        """Enable/disable sounds"""
        self.enabled = enabled
        status = "enabled" if enabled else "disabled"
        print(f"🔊 Sounds {status}")
        self.save_settings()

    def toggle_music(self, enabled=None):
        """Toggle background music"""
        if enabled is None:
            enabled = not self.music_enabled
            
        self.music_enabled = enabled
        
        try:
            if enabled and not self.music_player.media().isNull():
                self.music_player.play()
                print("🎼 Medieval background music started")
            else:
                self.music_player.stop()
                print("🎼 Background music stopped")
        except Exception:
            pass
            
        self.music_changed.emit(enabled)
        self.save_settings()


# Global instance
sound_manager = SoundManager()

