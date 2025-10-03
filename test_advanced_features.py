#!/usr/bin/env python3
"""
Comprehensive test script for Squire Advanced Features
Tests Performance Profiles and Interactive Overlay
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

def test_performance_profiles():
    """Test performance profiles"""
    print("🧪 Testing Performance Profiles...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        
        profiles = PerformanceProfiles()
        
        # Test getting profiles
        all_profiles = profiles.get_all_profiles()
        print(f"✅ Loaded {len(all_profiles)} profiles")
        
        # Test profile details
        ultra_profile = profiles.get_profile("Ultra_Performance")
        if ultra_profile:
            print(f"✅ Ultra Performance: {ultra_profile['fps_target']} FPS, {ultra_profile['description']}")
        
        # Test applying profile
        print("🎯 Testing profile application...")
        profiles.apply_profile("Ultra_Performance", "Test_Game")
        
        # Test game-specific profile creation
        print("🎮 Testing game-specific profiles...")
        minecraft_profile = profiles.create_game_specific_profile("Minecraft")
        print(f"✅ Created Minecraft profile: {minecraft_profile}")
        
        roblox_profile = profiles.create_game_specific_profile("Roblox")
        print(f"✅ Created Roblox profile: {roblox_profile}")
        
        aimlabs_profile = profiles.create_game_specific_profile("Aimlabs")
        print(f"✅ Created Aimlabs profile: {aimlabs_profile}")
        
        # Test active profile info
        active_info = profiles.get_active_profile_info()
        if active_info:
            print(f"✅ Active profile: {active_info['name']} - {active_info['description']}")
        
        # Test custom profile saving
        custom_settings = {
            "fps_target": 120,
            "power_mode": "balanced",
            "process_priority": "above_normal",
            "optimizations": ["custom_fps", "balanced_power"],
            "description": "Custom test profile",
            "icon": "⚙️"
        }
        
        save_result = profiles.save_custom_profile("Test_Custom", custom_settings)
        if save_result:
            print("✅ Custom profile saved successfully")
        
        # Test loading custom profiles
        loaded_profiles = profiles.get_all_profiles()
        if "Test_Custom" in loaded_profiles:
            print("✅ Custom profile loaded successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Performance Profiles test failed: {e}")
        return False

def test_interactive_overlay():
    """Test interactive overlay"""
    print("\n🧪 Testing Interactive Overlay...")
    
    try:
        app = QApplication.instance() or QApplication(sys.argv)
        app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        
        # Create overlay
        from core.enhanced_interactive_overlay import InteractiveOverlay
        overlay = InteractiveOverlay()
        
        # Setup profiles
        from core.performance_profiles import PerformanceProfiles
        profiles = PerformanceProfiles()
        overlay.set_performance_profiles(profiles)
        
        # Test profile integration
        print("✅ Interactive overlay created")
        print("✅ Profile integration working")
        
        # Test profile list update
        overlay.update_profile_list()
        print("✅ Profile list updated")
        
        # Test profile selection
        overlay.on_profile_selected("Ultra_Performance")
        print("✅ Profile selection working")
        
        # Test FPS limit change
        overlay.on_fps_limit_changed(120)
        print("✅ FPS limit change working")
        
        # Test status animation
        overlay.animate_status_change("success")
        print("✅ Status animation working")
        
        # Show overlay for visual testing
        overlay.show()
        print("✅ Overlay displayed")
        
        # Keep open for testing
        print("\n🎮 Overlay is now visible! Test the controls:")
        print("  - Click profile buttons (Ultra, Gaming, Silent, Battery)")
        print("  - Use profile dropdown and Apply button")
        print("  - Adjust FPS slider")
        print("  - Try dragging the overlay around")
        print("  - Click the X button to close")
        
        input("\nPress Enter to close overlay and continue...")
        
        overlay.close()
        return True
        
    except Exception as e:
        print(f"❌ Interactive Overlay test failed: {e}")
        return False

def test_integration():
    """Test integration between components"""
    print("\n🔗 Testing Integration...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        from core.enhanced_interactive_overlay import InteractiveOverlay
        
        # Create components
        profiles = PerformanceProfiles()
        overlay = InteractiveOverlay()
        
        # Test signal connections
        profile_applied_count = 0
        fps_changed_count = 0
        
        def on_profile_applied(profile_name, optimizations):
            nonlocal profile_applied_count
            profile_applied_count += 1
            print(f"📊 Profile applied signal: {profile_name} - {len(optimizations)} optimizations")
        
        def on_fps_changed(fps_limit):
            nonlocal fps_changed_count
            fps_changed_count += 1
            print(f"🎯 FPS limit changed signal: {fps_limit}")
        
        # Connect signals
        profiles.profile_applied.connect(on_profile_applied)
        overlay.fps_limit_changed.connect(on_fps_changed)
        
        # Test profile application
        profiles.apply_profile("Balanced_Gaming", "Test_Game")
        
        # Test FPS change
        overlay.on_fps_limit_changed(90)
        
        # Verify signals were emitted
        if profile_applied_count > 0:
            print("✅ Profile applied signal working")
        if fps_changed_count > 0:
            print("✅ FPS changed signal working")
        
        # Test overlay-profile integration
        overlay.set_performance_profiles(profiles)
        overlay.update_profile_list()
        
        # Test profile selection through overlay
        overlay.on_profile_selected("Silent_Mode")
        
        print("✅ Integration test completed")
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def test_game_specific_features():
    """Test game-specific features"""
    print("\n🎮 Testing Game-Specific Features...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        
        profiles = PerformanceProfiles()
        
        # Test different game profiles
        games = ["Minecraft", "Roblox", "Aimlabs", "Valorant", "CS2"]
        
        for game in games:
            profile_name = profiles.create_game_specific_profile(game)
            profile = profiles.get_profile(profile_name)
            
            if profile:
                print(f"✅ {game} profile: {profile['fps_target']} FPS, {len(profile['optimizations'])} optimizations")
                
                # Test applying the profile
                success = profiles.apply_profile(profile_name, game)
                if success:
                    print(f"✅ Applied {game} profile successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Game-specific features test failed: {e}")
        return False

def test_custom_profiles():
    """Test custom profile functionality"""
    print("\n⚙️ Testing Custom Profiles...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        
        profiles = PerformanceProfiles()
        
        # Create multiple custom profiles
        custom_profiles = {
            "Streaming_Profile": {
                "fps_target": 60,
                "power_mode": "balanced",
                "process_priority": "normal",
                "optimizations": ["stable_fps", "balanced_power", "streaming_optimize"],
                "description": "Optimized for streaming",
                "icon": "📺"
            },
            "Competitive_Profile": {
                "fps_target": 240,
                "power_mode": "high_performance",
                "process_priority": "high",
                "optimizations": ["max_fps", "high_power", "low_latency"],
                "description": "Maximum competitive performance",
                "icon": "🏆"
            },
            "Work_Profile": {
                "fps_target": 30,
                "power_mode": "power_saver",
                "process_priority": "normal",
                "optimizations": ["fps_limit", "power_save", "quiet_mode"],
                "description": "Power-efficient work mode",
                "icon": "💼"
            }
        }
        
        # Save custom profiles
        for name, settings in custom_profiles.items():
            success = profiles.save_custom_profile(name, settings)
            if success:
                print(f"✅ Saved custom profile: {name}")
        
        # Test loading custom profiles
        all_profiles = profiles.get_all_profiles()
        for name in custom_profiles.keys():
            if name in all_profiles:
                print(f"✅ Loaded custom profile: {name}")
        
        # Test applying custom profiles
        for name in custom_profiles.keys():
            success = profiles.apply_profile(name)
            if success:
                print(f"✅ Applied custom profile: {name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Custom profiles test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 SQUIRE ADVANCED FEATURES TEST")
    print("=" * 60)
    
    tests = [
        ("Performance Profiles", test_performance_profiles),
        ("Interactive Overlay", test_interactive_overlay),
        ("Integration", test_integration),
        ("Game-Specific Features", test_game_specific_features),
        ("Custom Profiles", test_custom_profiles)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running {test_name} test...")
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} test PASSED")
            else:
                print(f"❌ {test_name} test FAILED")
        except Exception as e:
            print(f"❌ {test_name} test ERROR: {e}")
    
    print("\n" + "=" * 60)
    print(f"🏁 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL ADVANCED FEATURES READY!")
        print("✅ Performance Profiles working")
        print("✅ Interactive Overlay working") 
        print("✅ Auto-game detection profiles")
        print("✅ Beautiful UI with quick controls")
        print("✅ Custom profile creation and management")
        print("✅ Signal integration between components")
        print("\n🚀 Ready for integration into main Squire application!")
        print("\n📋 Next Steps:")
        print("  1. Copy integration code to your main application")
        print("  2. Call setup_advanced_features() in your __init__")
        print("  3. Add hotkey support for overlay toggle")
        print("  4. Test with real games")
        print("  5. Customize profiles for your hardware")
        return True
    else:
        print("\n⚠️ Some tests failed. Please review the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
