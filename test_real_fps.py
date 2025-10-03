#!/usr/bin/env python3
"""
Test script for Real FPS Monitoring System
"""

import sys
import os
import time

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_real_fps_system():
    """Test the real FPS monitoring system"""
    print("🧪 Testing Real FPS Monitoring System")
    print("=" * 50)
    
    try:
        # Test individual components
        print("\n1. Testing NVIDIA GPU Monitor...")
        try:
            from core.nvidia_fps import NVIDIAFPSMonitor
            nvidia_monitor = NVIDIAFPSMonitor()
            if nvidia_monitor.nvml_lib:
                print("✅ NVIDIA GPU detected")
                fps = nvidia_monitor.get_fps()
                print(f"   Estimated FPS: {fps}")
                nvidia_monitor.cleanup()
            else:
                print("❌ No NVIDIA GPU found")
        except Exception as e:
            print(f"❌ NVIDIA test failed: {e}")
            
        print("\n2. Testing AMD GPU Monitor...")
        try:
            from core.amd_fps import AMDFPSMonitor
            amd_monitor = AMDFPSMonitor()
            if amd_monitor.adl_initialized:
                print("✅ AMD GPU detected")
                fps = amd_monitor.get_fps()
                print(f"   Estimated FPS: {fps}")
                amd_monitor.cleanup()
            else:
                print("❌ No AMD GPU found")
        except Exception as e:
            print(f"❌ AMD test failed: {e}")
            
        print("\n3. Testing Intel GPU Monitor...")
        try:
            from core.intel_fps import IntelFPSMonitor
            intel_monitor = IntelFPSMonitor()
            if intel_monitor.intel_gpu_detected:
                print("✅ Intel GPU detected")
                fps = intel_monitor.get_fps()
                print(f"   Estimated FPS: {fps}")
                intel_monitor.cleanup()
            else:
                print("❌ No Intel GPU found")
        except Exception as e:
            print(f"❌ Intel test failed: {e}")
            
        print("\n4. Testing DirectX Hook...")
        try:
            from core.directx_hook import DirectXHook
            directx_hook = DirectXHook()
            processes = directx_hook.find_game_processes()
            print(f"   Found {len(processes)} potential game processes")
            if processes:
                print(f"   First process: {processes[0]['name']}")
            directx_hook.cleanup()
        except Exception as e:
            print(f"❌ DirectX hook test failed: {e}")
            
        print("\n5. Testing OpenGL Hook...")
        try:
            from core.opengl_hook import OpenGLHook
            opengl_hook = OpenGLHook()
            processes = opengl_hook.find_opengl_processes()
            print(f"   Found {len(processes)} potential OpenGL processes")
            if processes:
                print(f"   First process: {processes[0]['name']}")
            opengl_hook.cleanup()
        except Exception as e:
            print(f"❌ OpenGL hook test failed: {e}")
            
        print("\n6. Testing MSI Afterburner Integration...")
        try:
            from core.msi_afterburner import MSIAfterburnerIntegration
            msi_integration = MSIAfterburnerIntegration()
            if msi_integration.shared_memory:
                print("✅ MSI Afterburner detected")
                fps = msi_integration.get_fps_from_afterburner()
                print(f"   Estimated FPS: {fps}")
                msi_integration.cleanup()
            else:
                print("❌ MSI Afterburner not detected")
        except Exception as e:
            print(f"❌ MSI Afterburner test failed: {e}")
            
        print("\n7. Testing RTSS Integration...")
        try:
            from core.rtss_integration import RTSSIntegration
            rtss_integration = RTSSIntegration()
            if rtss_integration.rtss_available:
                print("✅ RTSS detected")
                fps = rtss_integration.get_fps_from_rtss()
                print(f"   Estimated FPS: {fps}")
                rtss_integration.cleanup()
            else:
                print("❌ RTSS not detected")
        except Exception as e:
            print(f"❌ RTSS test failed: {e}")
            
        print("\n8. Testing Real FPS Master...")
        try:
            from core.real_fps_master import RealFPSMaster
            fps_master = RealFPSMaster()
            
            available_methods = fps_master.get_available_methods()
            print(f"   Available methods: {available_methods}")
            
            if available_methods:
                print("   Starting monitoring for 5 seconds...")
                fps_master.start_real_monitoring()
                
                # Monitor for 5 seconds
                for i in range(5):
                    time.sleep(1)
                    status = fps_master.get_monitoring_status()
                    print(f"   Second {i+1}: FPS={status['current_fps']}, Source={status['fps_source']}")
                    
                fps_master.stop_monitoring()
                print("   Monitoring stopped")
            else:
                print("   No monitoring methods available")
                
            fps_master.cleanup()
            
        except Exception as e:
            print(f"❌ Real FPS Master test failed: {e}")
            
        print("\n9. Testing Enhanced FPS Overlay...")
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
            
            overlay.close()
            app.quit()
            
        except Exception as e:
            print(f"❌ Enhanced FPS Overlay test failed: {e}")
            
    except Exception as e:
        print(f"❌ Overall test failed: {e}")
        
    print("\n" + "=" * 50)
    print("🎯 Real FPS Monitoring System Test Complete!")

if __name__ == "__main__":
    test_real_fps_system()
