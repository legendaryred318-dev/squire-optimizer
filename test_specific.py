#!/usr/bin/env python3
# test_specific.py
import sys
import os


def test_specific_component(component_name):
    """Test a specific component"""
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    sys.path.insert(0, src_path)

    test_cases = {
        'hotkeys': "from core.hotkeys import hotkey_manager; print('✅ Hotkeys work')",
        'gpu': "from core.gpu_monitor import GPUMonitor; m = GPUMonitor(); print('✅ GPU monitor works')",
        'fps': "from core.fps_overlay import fps_overlay_manager; print('✅ FPS overlay works')",
        'sounds': "from core.sound_manager import sound_manager; print('✅ Sound manager works')",
    }

    if component_name in test_cases:
        try:
            exec(test_cases[component_name])
            return True
        except Exception as e:
            print(f"❌ {component_name} error: {e}")
            import traceback
            traceback.print_exc()
            return False
    else:
        print(f"Unknown component: {component_name}")
        return False


if __name__ == "__main__":
    if len(sys.argv) > 1:
        component = sys.argv[1]
        ok = test_specific_component(component)
        sys.exit(0 if ok else 1)
    else:
        print("Usage: python test_specific.py [hotkeys|gpu|fps|sounds]")
        sys.exit(2)
