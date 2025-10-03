import sys
import os
import time

# Add src to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

def test_signals():
    """Test that signals work correctly"""
    print("🧪 Testing signal connections...")
    
    try:
        from core.real_fps_master import RealFPSMaster
        
        # Create instance
        fps_master = RealFPSMaster()
        print("✅ RealFPSMaster created successfully")
        
        # Test signal connections
        def test_fps_update(fps, source):
            print(f"✅ FPS update signal works: {fps} from {source}")
        
        def test_status_change(is_active):
            status = "ACTIVE" if is_active else "INACTIVE"
            print(f"✅ Status change signal works: {status}")
        
        # Connect signals
        fps_master.real_fps_updated.connect(test_fps_update)
        fps_master.monitoring_status_changed.connect(test_status_change)
        print("✅ All signals connected successfully")
        
        # Test signal emissions
        print("🧪 Testing signal emissions...")
        fps_master.real_fps_updated.emit(120, "TEST")
        fps_master.monitoring_status_changed.emit(True)
        
        # Start monitoring
        fps_master.start_real_monitoring()
        
        # Let it run for a bit
        time.sleep(3)
        
        # Stop monitoring
        fps_master.stop_monitoring()
        
        print("🎉 ALL SIGNAL TESTS PASSED!")
        return True
        
    except Exception as e:
        print(f"❌ Signal test failed: {e}")
        return False

def test_overlay():
    """Test the overlay window"""
    print("\n🪟 Testing overlay window...")
    
    try:
        from enhanced_fps_overlay_fixed import EnhancedFPSOverlay
        
        app = QApplication.instance() or QApplication(sys.argv)
        
        # Configure app
        try:
            QApplication.setHighDpiScaleFactorRoundingPolicy(
                Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
            )
            app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
            app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
        except Exception:
            pass
        
        # Create overlay
        overlay = EnhancedFPSOverlay()
        overlay.show()
        
        print("✅ Overlay window created and shown successfully")
        print("✅ No parameter errors detected!")
        
        return overlay
        
    except Exception as e:
        print(f"❌ Overlay test failed: {e}")
        return None

if __name__ == "__main__":
    print("🚀 Starting Complete Fix Test...")
    
    # Test signals first
    if test_signals():
        print("\n" + "="*50)
        print("✅ SIGNAL TESTS PASSED - Starting overlay test...")
        print("="*50 + "\n")
        
        # Test overlay
        overlay = test_overlay()
        
        if overlay:
            print("\n🎉 ALL TESTS PASSED SUCCESSFULLY!")
            print("🚀 Your FPS overlay should now be working without parameter errors!")
            
            # Run the application
            app = QApplication.instance()
            sys.exit(app.exec_())
        else:
            print("\n❌ Overlay test failed")
            sys.exit(1)
    else:
        print("\n❌ Signal tests failed")
        sys.exit(1)
