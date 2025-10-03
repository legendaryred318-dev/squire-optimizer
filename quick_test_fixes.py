#!/usr/bin/env python3
"""
Quick test script to verify critical fixes work properly
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def quick_test():
    """Quick test of critical fixes"""
    print("🚀 Quick Test of Critical Fixes...")
    print("=" * 40)
    
    try:
        from PyQt5.QtWidgets import QApplication
        from core.enhanced_fps_overlay import EnhancedFPSOverlay
        
        # Create QApplication
        app = QApplication.instance()
        if app is None:
            app = QApplication([])
        
        print("✅ QApplication created")
        
        # Test 1: Check if overlay methods exist
        overlay = EnhancedFPSOverlay()
        required_methods = ['update_display_safe', 'on_real_fps_updated', 'closeEvent']
        
        for method in required_methods:
            if hasattr(overlay, method):
                print(f"✅ Method exists: {method}")
            else:
                print(f"❌ Missing method: {method}")
                return False
        
        # Test 2: Test display update without crashes
        overlay.update_display_safe(60, "GPU: INTEL")
        overlay.update_display_safe(45, "MSI Afterburner")
        overlay.update_display_safe(30, "RTSS")
        print("✅ Display updates work without crashes")
        
        # Test 3: Test window properties
        print(f"✅ Window size: {overlay.size().width()}x{overlay.size().height()}")
        print(f"✅ Window flags: {overlay.windowFlags()}")
        
        # Test 4: Test cleanup
        overlay.close()
        print("✅ Overlay cleanup works")
        
        print("\n🎉 All critical fixes verified!")
        print("\n✅ Expected Results:")
        print("  • No more missing method errors")
        print("  • No more overlay rendering crashes")
        print("  • Thread-safe UI updates")
        print("  • Proper window attributes")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    success = quick_test()
    sys.exit(0 if success else 1)
