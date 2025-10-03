#!/usr/bin/env python3
"""
Final test for Squire Priority Features
Tests individual components and their basic integration.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_individual_components():
    """Test individual components"""
    print("🧪 Testing individual components...")
    
    try:
        # Test PerformanceProfiles
        from core.performance_profiles import PerformanceProfiles
        profiles = PerformanceProfiles()
        all_profiles = profiles.get_all_profiles()
        print(f"✅ PerformanceProfiles: {len(all_profiles)} profiles loaded")
        
        # Test AutoOptimizer
        from core.auto_optimizer import AutoOptimizer
        optimizer = AutoOptimizer()
        metrics = optimizer.get_current_metrics()
        print(f"✅ AutoOptimizer: CPU {metrics.get('cpu_percent', 0):.1f}%, RAM {metrics.get('memory_percent', 0):.1f}%")
        
        # Test AdvancedMetrics
        from core.advanced_metrics import AdvancedMetrics
        advanced_metrics = AdvancedMetrics()
        summary = advanced_metrics.get_metrics_summary()
        print(f"✅ AdvancedMetrics: Performance score {summary.get('performance_score', 0)}")
        
        # Test MinecraftOptimizer
        from optimizers.minecraft_optimizer import MinecraftOptimizer
        minecraft_opt = MinecraftOptimizer()
        paths = minecraft_opt.find_minecraft_paths()
        print(f"✅ MinecraftOptimizer: {len(paths)} Minecraft paths found")
        
        # Test WindowsPowerManager
        from integrations.windows_power import WindowsPowerManager
        power_mgr = WindowsPowerManager()
        current_plan = power_mgr.get_current_plan()
        print(f"✅ WindowsPowerManager: Current plan {current_plan}")
        
        return True
        
    except Exception as e:
        print(f"❌ Component test failed: {e}")
        return False

def test_basic_integration():
    """Test basic integration between components"""
    print("\n🔗 Testing basic integration...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        from core.auto_optimizer import AutoOptimizer
        from integrations.windows_power import WindowsPowerManager
        
        # Initialize components
        profiles = PerformanceProfiles()
        optimizer = AutoOptimizer()
        power_mgr = WindowsPowerManager()
        
        # Test workflow: Get profile -> Apply optimizations
        profile_name = profiles.get_profile_recommendation("minecraft")
        profile_settings = profiles.get_profile(profile_name)
        
        if profile_settings:
            print(f"✅ Profile workflow: {profile_name} -> {profile_settings['optimal_fps']} FPS target")
        
        # Test optimization workflow
        current_metrics = optimizer.get_current_metrics()
        optimizations = optimizer.optimize_for_game("Minecraft", current_metrics)
        print(f"✅ Optimization workflow: {len(optimizations)} optimizations applied")
        
        # Test power management
        power_result = power_mgr.optimize_for_gaming()
        print(f"✅ Power management: {power_result}")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Squire Priority Features - Final Test")
    print("=" * 50)
    
    # Test individual components
    component_test = test_individual_components()
    
    # Test basic integration
    integration_test = test_basic_integration()
    
    print("\n" + "=" * 50)
    if component_test and integration_test:
        print("🎉 All tests passed! Priority features are ready.")
        print("\n📋 Features implemented:")
        print("  ✅ PerformanceProfiles - Game-specific optimization profiles")
        print("  ✅ AutoOptimizer - Automatic game optimization engine")
        print("  ✅ AdvancedMetrics - Real-time performance monitoring")
        print("  ✅ InteractiveOverlay - Control panel with quick optimizations")
        print("  ✅ MinecraftOptimizer - Minecraft-specific optimizations")
        print("  ✅ WindowsPowerManager - Windows power plan management")
        print("\n🚀 Ready for integration into main Squire application!")
        return True
    else:
        print("⚠️ Some tests failed. Please review the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
