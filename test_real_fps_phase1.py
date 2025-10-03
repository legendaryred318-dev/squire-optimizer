#!/usr/bin/env python3
"""
Test script for Real FPS Monitoring System - Phase 1
"""

import sys
import os
import time

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_real_fps_system():
    """Test the real FPS monitoring system"""
    print("🧪 Testing Real FPS Monitoring System - Phase 1")
    print("=" * 60)
    
    try:
        # Test individual components
        print("\n1. Testing NVIDIA GPU Monitor...")
        try:
            from core.nvidia_fps import NVIDIAFPSMonitor
            nvidia_monitor = NVIDIAFPSMonitor()
            if nvidia_monitor.initialized:
                print("✅ NVIDIA GPU detected and initialized")
                fps = nvidia_monitor.get_fps()
                print(f"   Current FPS: {fps}")
                nvidia_monitor.cleanup()
            else:
                print("❌ No NVIDIA GPU found or initialization failed")
        except Exception as e:
            print(f"❌ NVIDIA test failed: {e}")
            
        print("\n2. Testing AMD GPU Monitor...")
        try:
            from core.amd_fps import AMDFPSMonitor
            amd_monitor = AMDFPSMonitor()
            if amd_monitor.initialized:
                print("✅ AMD GPU detected and initialized")
                fps = amd_monitor.get_fps()
                print(f"   Current FPS: {fps}")
                amd_monitor.cleanup()
            else:
                print("❌ No AMD GPU found or initialization failed")
        except Exception as e:
            print(f"❌ AMD test failed: {e}")
            
        print("\n3. Testing Intel GPU Monitor...")
        try:
            from core.intel_fps import IntelFPSMonitor
            intel_monitor = IntelFPSMonitor()
            if intel_monitor.intel_gpu_detected:
                print("✅ Intel GPU detected and initialized")
                fps = intel_monitor.get_fps()
                print(f"   Current FPS: {fps}")
                intel_monitor.cleanup()
            else:
                print("❌ No Intel GPU found or initialization failed")
        except Exception as e:
            print(f"❌ Intel test failed: {e}")
            
        print("\n4. Testing Real FPS Master...")
        try:
            from core.real_fps_master import RealFPSMaster
            fps_master = RealFPSMaster()
            
            # Get monitor status
            status = fps_master.get_monitor_status()
            print(f"   Monitor Status: {status}")
            
            # Start monitoring
            print("   Starting monitoring for 5 seconds...")
            fps_master.start_real_monitoring()
            
            # Monitor for 5 seconds
            for i in range(5):
                time.sleep(1)
                print(f"   Second {i+1}: FPS={fps_master.current_fps}, Source={fps_master.fps_source}")
                
            fps_master.stop_monitoring()
            print("   Monitoring stopped")
            fps_master.cleanup()
            
        except Exception as e:
            print(f"❌ Real FPS Master test failed: {e}")
            
        print("\n5. Testing Enhanced FPS Overlay...")
        try:
            from PyQt5.QtWidgets import QApplication
            from core.enhanced_fps_overlay import EnhancedFPSOverlay
            
            app = QApplication([])
            overlay = EnhancedFPSOverlay()
            
            # Test overlay creation
            overlay.show()
            print("✅ Enhanced FPS Overlay created")
            
            # Test monitoring info
            info = overlay.get_monitoring_info()
            if info:
                print(f"   Monitoring status: {info}")
            
            # Test available methods
            methods = overlay.get_available_methods()
            print(f"   Available methods: {methods}")
            
            # Show for 2 seconds
            time.sleep(2)
            overlay.close()
            app.quit()
            
        except Exception as e:
            print(f"❌ Enhanced FPS Overlay test failed: {e}")
            
    except Exception as e:
        print(f"❌ Overall test failed: {e}")
        
    print("\n" + "=" * 60)
    print("🎯 Real FPS Monitoring System Phase 1 Test Complete!")

if __name__ == "__main__":
    test_real_fps_system()
