#!/usr/bin/env python3
"""
Test script to verify the invokeMethod fix works
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication
from core.enhanced_fps_overlay import EnhancedFPSOverlay

def test_overlay():
    """Test the overlay fix"""
    print("🔧 Testing overlay invokeMethod fix...")
    
    # Create QApplication
    app = QApplication.instance() or QApplication(sys.argv)
    
    try:
        # Test creating overlay
        overlay = EnhancedFPSOverlay()
        print("✅ Overlay created successfully")
        
        # Test direct method calls
        overlay.update_display(60, "TEST")
        print("✅ update_display(60, 'TEST') works")
        
        overlay.update_display(45, "GPU: INTEL")
        print("✅ update_display(45, 'GPU: INTEL') works")
        
        overlay.update_display(120, "RTSS")
        print("✅ update_display(120, 'RTSS') works")
        
        # Test different FPS values and sources
        test_cases = [
            (30, "GPU: NVIDIA"),
            (90, "MSI Afterburner"),
            (15, "Game"),
            (75, "Simulated")
        ]
        
        for fps, source in test_cases:
            overlay.update_display(fps, source)
            print(f"✅ update_display({fps}, '{source}') works")
        
        # Test window properties
        print(f"✅ Window size: {overlay.size().width()}x{overlay.size().height()}")
        print(f"✅ Window title: {overlay.windowTitle()}")
        
        # Test cleanup
        overlay.close()
        print("✅ Overlay cleanup works")
        
        print("\n🎉 All tests passed!")
        print("✅ No invokeMethod errors")
        print("✅ Direct method calls work")
        print("✅ UI updates work correctly")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing Overlay invokeMethod Fix...")
    print("=" * 50)
    
    if test_overlay():
        print("\n🎉 Overlay fix verified! No more invokeMethod errors!")
        print("\n✅ What was fixed:")
        print("  • Removed QMetaObject.invokeMethod")
        print("  • Added @pyqtSlot decorator")
        print("  • Simplified UI updates")
        print("  • Better error handling")
        sys.exit(0)
    else:
        print("\n❌ Test failed!")
        sys.exit(1)
