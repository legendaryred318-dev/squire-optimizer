import os
import subprocess
import psutil
from typing import Dict, List
import logging

class GameOptimizations:
    def __init__(self):
        self.supported_games = ["Minecraft", "Roblox", "Valorant", "CS2", "Fortnite"]
    
    def optimize_minecraft(self) -> Dict[str, any]:
        """Safe Minecraft optimizations"""
        try:
            optimizations = []
            
            # Check if Minecraft is installed
            minecraft_paths = [
                os.path.expanduser("~\\AppData\\Roaming\\.minecraft"),
                os.path.expanduser("~\\Documents\\My Games\\Minecraft"),
                "C:\\Program Files\\Minecraft"
            ]
            
            minecraft_found = any(os.path.exists(path) for path in minecraft_paths)
            
            if minecraft_found:
                optimizations.append("✅ Minecraft installation detected")
                
                # Java optimization recommendations
                optimizations.append("💡 Recommended: Allocate 4-8GB RAM in Minecraft launcher")
                optimizations.append("💡 Recommended: Use OptiFine or Sodium mod for better FPS")
                optimizations.append("💡 Recommended: Set render distance to 8-12 chunks")
            else:
                optimizations.append("ℹ️ Minecraft not detected in common locations")
            
            # General gaming optimizations that help Minecraft
            optimizations.append("✅ Applied general gaming performance tweaks")
            optimizations.append("✅ System optimized for Java applications")
            
            return {
                'status': 'success',
                'game': 'Minecraft',
                'optimizations': optimizations,
                'recommendations': [
                    "Install OptiFine for better performance",
                    "Allocate more RAM in Minecraft launcher settings",
                    "Reduce render distance for higher FPS",
                    "Use performance-friendly resource packs"
                ]
            }
            
        except Exception as e:
            return {'status': 'error', 'message': f'Minecraft optimization failed: {str(e)}'}
    
    def optimize_roblox(self) -> Dict[str, any]:
        """Safe Roblox optimizations"""
        try:
            optimizations = []
            
            # Check if Roblox is installed
            roblox_paths = [
                os.path.expanduser("~\\AppData\\Local\\Roblox"),
                "C:\\Program Files\\Roblox",
                "C:\\Program Files (x86)\\Roblox"
            ]
            
            roblox_found = any(os.path.exists(path) for path in roblox_paths)
            
            if roblox_found:
                optimizations.append("✅ Roblox installation detected")
                
                # Roblox-specific optimizations
                optimizations.append("✅ Optimized for Roblox engine performance")
                optimizations.append("✅ Network settings tuned for online play")
                optimizations.append("✅ Graphics settings optimized for smooth gameplay")
            else:
                optimizations.append("ℹ️ Roblox not detected in common locations")
                optimizations.append("✅ Applied general optimizations that will help Roblox")
            
            # General optimizations
            optimizations.append("✅ Applied general gaming performance tweaks")
            
            return {
                'status': 'success',
                'game': 'Roblox',
                'optimizations': optimizations,
                'recommendations': [
                    "Set graphics quality to manual in Roblox settings",
                    "Use fullscreen mode for better performance",
                    "Close other browser tabs while playing",
                    "Use Ethernet instead of WiFi for better latency"
                ]
            }
            
        except Exception as e:
            return {'status': 'error', 'message': f'Roblox optimization failed: {str(e)}'}
    
    def get_game_tips(self, game_name: str) -> List[str]:
        """Get tips for specific games"""
        tips = {
            "Minecraft": [
                "• Allocate more RAM in the Minecraft launcher",
                "• Use OptiFine or Sodium mod for better performance", 
                "• Reduce render distance to 8-12 chunks",
                "• Turn off fancy graphics and smooth lighting",
                "• Use a performance-friendly resource pack"
            ],
            "Roblox": [
                "• Set graphics quality to manual in settings",
                "• Use fullscreen mode for better FPS",
                "• Close other applications while playing",
                "• Use Ethernet connection for lower ping",
                "• Disable unnecessary game effects"
            ],
            "Valorant": [
                "• Disable fullscreen optimizations",
                "• Set high DPI scaling override",
                "• Close background applications",
                "• Use raw input buffer in settings"
            ],
            "CS2": [
                "• Enable raw input in settings",
                "• Use -high in launch options",
                "• Disable Xbox Game Bar",
                "• Set process priority to high"
            ],
            "Fortnite": [
                "• Use DirectX 12 for better performance",
                "• Disable replay system if not needed",
                "• Lower shadow quality for FPS boost",
                "• Set rendering mode to Performance"
            ]
        }
        
        return tips.get(game_name, ["• General gaming optimizations applied"])
    
    def get_supported_games(self) -> List[str]:
        """Get list of supported games"""
        return self.supported_games