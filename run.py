#!/usr/bin/env python3
"""
Squire Optimizer - Main Entry Point
"""
import sys
import os
import ctypes

def is_admin():
    """Check if running as administrator"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def main():
    """Main application entry point"""
    try:
        # Check if running as admin
        if not is_admin():
            print("⚠️  Please run as Administrator for full functionality!")
            print("   Right-click and select 'Run as administrator'")
            response = input("Continue with limited functionality? (y/N): ")
            if response.lower() != 'y':
                return
        
        # Add src to Python path and import
        src_path = os.path.join(os.path.dirname(__file__), 'src')
        sys.path.insert(0, src_path)
        
        from main import SquireOptimizerApp
        app = SquireOptimizerApp()
        sys.exit(app.run())
        
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()