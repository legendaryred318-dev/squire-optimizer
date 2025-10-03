import json
import os
from typing import Dict, Any

class Config:
    def __init__(self):
        self.config_file = os.path.join(os.path.expanduser("~"), ".squire_config.json")
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    return json.load(f)
        except Exception:
            pass
        
        # Return default configuration
        return {
            "theme": "medieval",
            "language": "en",
            "auto_update": True,
            "minimize_to_tray": False,
            "start_with_windows": False,
            "gaming_mode": {
                "auto_activate": False,
                "games": []
            },
            "optimizations": {
                "clean_temp_files": True,
                "optimize_network": True,
                "set_high_performance": True
            }
        }
    
    def save_config(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get(self, key: str, default=None):
        """Get configuration value"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """Set configuration value"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        self.save_config()