#!/usr/bin/env python3
"""
Simple test script for Squire Priority Features Integration
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_integration():
    """Test the priority features integration"""
    try:
        from core.priority_features_integration import SquirePriorityFeatures
        from PyQt5.QtWidgets import QApplication
        
        print("🚀 Testing Squire Priority Features Integration")
        
        # Create QApplication
        app = QApplication(sys.argv)
        
        # Initialize the system
        squire_features = SquirePriorityFeatures()
        
        # Test basic functionality
        print("📋 Testing basic functionality...")
        
        # Test game setting
        squire_features.set_game("Minecraft")
        
        # Test quick optimization
        squire_features.apply_quick_optimization("gaming")
        
        # Test system status
        status = squire_features.get_system_status()
        print(f"✅ System status: Game={status.get('current_game')}, Profile={status.get('active_profile')}")
        
        # Test recommendations
        recommendations = squire_features.get_performance_recommendations()
        print(f"✅ Recommendations: {len(recommendations)} suggestions")
        
        # Cleanup
        squire_features.cleanup()
        
        print("🎉 Integration test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_integration()
    sys.exit(0 if success else 1)
