import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from core.real_fps_master import RealFPSMaster

def test_gpu_detection():
    print("🔍 Testing GPU detection...")
    master = RealFPSMaster()
    status = master.get_monitoring_status()

    print("\n📊 MONITOR STATUS:")
    for monitor_name, monitor_info in status['monitors'].items():
        active_icon = "✅" if monitor_info.get('active') else "❌"
        print(f"  {active_icon} {monitor_name}: {monitor_info.get('fps', -1)} FPS")

    print("\n🎯 Expected: No AMD unless AMD hardware is present; Intel should be preferred on Intel UHD.")

if __name__ == "__main__":
    test_gpu_detection()
