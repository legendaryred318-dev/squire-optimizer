import json
import os
from pathlib import Path

class Config:
    def __init__(self):
        self.config_path = Path.home() / ".squire_optimizer" / "config.json"
        self.config_path.parent.mkdir(exist_ok=True)
        self.settings = self.load_config()
        
    def load_config(self):
        """Load configuration from file"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return self.default_config()
        return self.default_config()
    
    def default_config(self):
        """Return default configuration"""
        return {
            'theme': 'light',
            'language': 'en',
            'auto_update': True,
            'backup_before_changes': True,
            'log_level': 'INFO',
            'check_for_updates': True
        }
    
    def save_config(self):
        """Save configuration to file"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False