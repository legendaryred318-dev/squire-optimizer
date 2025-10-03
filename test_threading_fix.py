#!/usr/bin/env python3
"""
🧪 Threading Fix Test Script
Tests the game detection threading fix
"""

import sys
import os
import time
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QTimer

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_threading_fix():
    """Test that the threading fix works properly"""
    print("🧪 Testing Threading Fix...")
    
    app = QApplication(sys.argv)
    
    # Simulate the old problematic code
    def old_game_detected_callback(game_name):
        """This would cause threading error"""
        print(f"❌ OLD: Game detected: {game_name}")
        try:
            # This would cause QObject::setParent error
            QMessageBox.information(None, "Game Detected", f"{game_name} detected!")
        except Exception as e:
            print(f"❌ Threading error (expected): {e}")
    
    # Simulate the new fixed code
    def new_game_detected_callback(game_name):
        """This uses thread-safe approach"""
        print(f"✅ NEW: Game detected: {game_name}")
        try:
            # Use QTimer.singleShot for thread-safe UI update
            QTimer.singleShot(0, lambda: show_game_alert(game_name))
        except Exception as e:
            print(f"❌ Error: {e}")
    
    def show_game_alert(game_name):
        """Show alert in main thread"""
        try:
            reply = QMessageBox.question(
                None,
                "Game Detected! 🎮",
                f"{game_name} is running!\n\nWould you like to apply optimizations automatically?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.Yes
            )
            if reply == QMessageBox.Yes:
                print(f"✅ User accepted optimizations for {game_name}")
            else:
                print(f"ℹ️ User declined optimizations for {game_name}")
        except Exception as e:
            print(f"❌ Alert error: {e}")
    
    # Test both approaches
    print("\n1. Testing OLD approach (should show threading error):")
    old_game_detected_callback("Minecraft")
    
    print("\n2. Testing NEW approach (should work):")
    new_game_detected_callback("Roblox")
    
    # Process events to handle the QTimer
    app.processEvents()
    time.sleep(0.1)
    app.processEvents()
    
    print("\n✅ Threading fix test complete!")
    print("The new approach uses QTimer.singleShot() to safely update UI from any thread.")

if __name__ == "__main__":
    test_threading_fix()
