import json
import os
from pathlib import Path

class Config:
    """Configuration management for the IDE"""
    
    DEFAULT_CONFIG = {
        "theme": "dark",
        "font_family": "Consolas",
        "font_size": 12,
        "tab_size": 4,
        "use_spaces": True,
        "auto_save_interval": 300,
        "ml_model": "none",
        "syntax_highlighting": True,
        "line_numbers": True,
        "auto_indent": True,
        "bracket_matching": True,
        "recent_files": [],
        "window_geometry": "1200x800"
    }
    
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from file or create default"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    loaded = json.load(f)
                    return {**self.DEFAULT_CONFIG, **loaded}
            except Exception as e:
                print(f"Error loading config: {e}")
                return self.DEFAULT_CONFIG.copy()
        return self.DEFAULT_CONFIG.copy()
    
    def save_config(self):
        """Save current configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get(self, key, default=None):
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """Set configuration value and save"""
        self.config[key] = value
        self.save_config()
    
    def add_recent_file(self, filepath):
        """Add file to recent files list"""
        recent = self.config.get("recent_files", [])
        if filepath in recent:
            recent.remove(filepath)
        recent.insert(0, filepath)
        recent = recent[:10]  # Keep only last 10
        self.set("recent_files", recent)
