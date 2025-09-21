# src/utils/config.py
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
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return self.default_config()
    
    def default_config(self):
        """Return default configuration"""
        return {
            'theme': 'dark',
            'language': 'en',
            'auto_update': True,
            'backup_before_changes': True,
            'log_level': 'INFO'
        }
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_path, 'w') as f:
            json.dump(self.settings, f, indent=4)