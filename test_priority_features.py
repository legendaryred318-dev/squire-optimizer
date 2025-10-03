#!/usr/bin/env python3
"""
Integration test for Squire's new priority features.
Tests all components and their integration.
"""

import sys
import os
import time
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_performance_profiles():
    """Test PerformanceProfiles class"""
    print("🧪 Testing PerformanceProfiles...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        
        profiles = PerformanceProfiles()
        
        # Test loading profiles
        all_profiles = profiles.get_all_profiles()
        print(f"✅ Loaded {len(all_profiles)} profiles")
        
        # Test getting specific profile
        minecraft_profile = profiles.get_profile("Minecraft")
        if minecraft_profile:
            print(f"✅ Minecraft profile: {minecraft_profile['description']}")
        
        # Test profile recommendation
        recommendation = profiles.get_profile_recommendation("minecraft")
        print(f"✅ Profile recommendation for Minecraft: {recommendation}")
        
        # Test profile stats
        stats = profiles.get_profile_stats("Competitive")
        if stats:
            print(f"✅ Competitive profile stats: {stats['target_fps']} FPS target")
        
        return True
        
    except Exception as e:
        print(f"❌ PerformanceProfiles test failed: {e}")
        return False

def test_auto_optimizer():
    """Test AutoOptimizer class"""
    print("🧪 Testing AutoOptimizer...")
    
    try:
        from core.auto_optimizer import AutoOptimizer
        
        optimizer = AutoOptimizer()
        
        # Test system baseline
        baseline = optimizer.get_system_baseline()
        print(f"✅ System baseline: {baseline.get('cpu_count', 0)} CPU cores, {baseline.get('memory_total', 0) // (1024**3)}GB RAM")
        
        # Test metrics collection
        metrics = optimizer.get_current_metrics()
        print(f"✅ Current metrics: CPU {metrics.get('cpu_percent', 0):.1f}%, RAM {metrics.get('memory_percent', 0):.1f}%")
        
        # Test game optimization
        optimizations = optimizer.optimize_for_game("Minecraft", metrics)
        print(f"✅ Minecraft optimizations: {len(optimizations)} applied")
        
        # Test performance score
        score = optimizer.get_performance_score(metrics)
        print(f"✅ Performance score: {score}")
        
        return True
        
    except Exception as e:
        print(f"❌ AutoOptimizer test failed: {e}")
        return False

def test_advanced_metrics():
    """Test AdvancedMetrics class"""
    print("🧪 Testing AdvancedMetrics...")
    
    try:
        from core.advanced_metrics import AdvancedMetrics
        
        metrics = AdvancedMetrics()
        
        # Test metrics collection
        metrics.collect_metrics()
        summary = metrics.get_metrics_summary()
        print(f"✅ Metrics summary: CPU {summary.get('cpu_percent', 0):.1f}%, Score {summary.get('performance_score', 0)}")
        
        # Test performance score calculation
        score = metrics.calculate_performance_score()
        print(f"✅ Performance score: {score}")
        
        # Test alert thresholds
        thresholds = metrics.get_alert_thresholds()
        print(f"✅ Alert thresholds: CPU high {thresholds['cpu_high']}%, RAM high {thresholds['ram_high']}%")
        
        return True
        
    except Exception as e:
        print(f"❌ AdvancedMetrics test failed: {e}")
        return False

def test_minecraft_optimizer():
    """Test MinecraftOptimizer class"""
    print("🧪 Testing MinecraftOptimizer...")
    
    try:
        from optimizers.minecraft_optimizer import MinecraftOptimizer
        
        minecraft_opt = MinecraftOptimizer()
        
        # Test finding Minecraft paths
        paths = minecraft_opt.find_minecraft_paths()
        print(f"✅ Found {len(paths)} Minecraft paths")
        
        # Test launch options optimization
        launch_opts = minecraft_opt.optimize_launch_options()
        print(f"✅ Launch options optimized: {len(launch_opts)} settings")
        
        # Test video settings optimization
        video_opts = minecraft_opt.optimize_video_settings()
        print(f"✅ Video settings optimized: {len(video_opts)} settings")
        
        # Test performance recommendations
        recommendations = minecraft_opt.get_performance_recommendations()
        print(f"✅ Performance recommendations: {len(recommendations)} suggestions")
        
        return True
        
    except Exception as e:
        print(f"❌ MinecraftOptimizer test failed: {e}")
        return False

def test_windows_power():
    """Test WindowsPowerManager class"""
    print("🧪 Testing WindowsPowerManager...")
    
    try:
        from integrations.windows_power import WindowsPowerManager
        
        power_mgr = WindowsPowerManager()
        
        # Test getting current plan
        current_plan = power_mgr.get_current_plan()
        print(f"✅ Current power plan: {current_plan}")
        
        # Test getting available plans
        available_plans = power_mgr.get_available_plans()
        print(f"✅ Available power plans: {len(available_plans)}")
        
        # Test getting power settings
        settings = power_mgr.get_power_settings()
        print(f"✅ Power settings: {len(settings)} configured")
        
        # Test recommendation
        recommendation = power_mgr.get_power_plan_recommendation("gaming")
        print(f"✅ Gaming power plan recommendation: {recommendation}")
        
        return True
        
    except Exception as e:
        print(f"❌ WindowsPowerManager test failed: {e}")
        return False

def test_interactive_overlay():
    """Test InteractiveOverlay class"""
    print("🧪 Testing InteractiveOverlay...")
    
    try:
        from core.interactive_overlay import InteractiveOverlay
        
        # Create QApplication if it doesn't exist
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)
        
        overlay = InteractiveOverlay()
        
        # Test getting current settings
        settings = overlay.get_current_settings()
        print(f"✅ Overlay settings: {len(settings)} configured")
        
        # Test setting profile options
        overlay.set_profile_options(["Minecraft", "Roblox", "Competitive"])
        print("✅ Profile options set")
        
        # Test updating metrics display
        test_metrics = {
            'cpu_percent': 45.2,
            'ram_percent': 67.8,
            'fps': 120,
            'temperature': {'cpu': 65.5},
            'performance_score': 78.5
        }
        overlay.update_metrics_display(test_metrics)
        print("✅ Metrics display updated")
        
        return True
        
    except Exception as e:
        print(f"❌ InteractiveOverlay test failed: {e}")
        return False

def test_integration():
    """Test integration between components"""
    print("🧪 Testing component integration...")
    
    try:
        from core.performance_profiles import PerformanceProfiles
        from core.auto_optimizer import AutoOptimizer
        from core.advanced_metrics import AdvancedMetrics
        from integrations.windows_power import WindowsPowerManager
        
        # Initialize components
        profiles = PerformanceProfiles()
        optimizer = AutoOptimizer()
        metrics = AdvancedMetrics()
        power_mgr = WindowsPowerManager()
        
        # Test workflow: Get profile -> Apply optimizations -> Monitor metrics
        profile_name = profiles.get_profile_recommendation("minecraft")
        print(f"✅ Profile recommendation: {profile_name}")
        
        profile_settings = profiles.get_profile(profile_name)
        if profile_settings:
            print(f"✅ Profile settings loaded: {profile_settings['optimal_fps']} FPS target")
        
        # Test optimization workflow
        current_metrics = optimizer.get_current_metrics()
        optimizations = optimizer.optimize_for_game("Minecraft", current_metrics)
        print(f"✅ Applied {len(optimizations)} optimizations")
        
        # Test power plan optimization
        power_result = power_mgr.optimize_for_gaming()
        print(f"✅ Power optimization: {power_result}")
        
        # Test metrics monitoring
        metrics.collect_metrics()
        performance_score = metrics.calculate_performance_score()
        print(f"✅ Performance monitoring: Score {performance_score}")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def main():
    """Run all integration tests"""
    print("🚀 Starting Squire Priority Features Integration Tests")
    print("=" * 60)
    
    tests = [
        ("PerformanceProfiles", test_performance_profiles),
        ("AutoOptimizer", test_auto_optimizer),
        ("AdvancedMetrics", test_advanced_metrics),
        ("MinecraftOptimizer", test_minecraft_optimizer),
        ("WindowsPowerManager", test_windows_power),
        ("InteractiveOverlay", test_interactive_overlay),
        ("Integration", test_integration)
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
        print("🎉 All tests passed! Priority features are ready for integration.")
        return True
    else:
        print("⚠️ Some tests failed. Please review the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
