#!/usr/bin/env python3
"""
Squire Optimizer - Main Entry Point
"""
import sys
import os
import ctypes
import traceback

def is_admin():
    """Check if running as administrator"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    """Relaunch the program with admin rights"""
    if is_admin():
        return True
    
    # Re-run the program with admin rights
    script = os.path.abspath(__file__)
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, f'"{script}"', None, 1)
    return False

def main():
    """Main application entry point"""
    try:
        # Check if running as admin, if not, relaunch
        if not is_admin():
            print("🛡️  Squire Optimizer requires administrator privileges")
            print("   to perform system optimizations.")
            response = input("Relaunch as administrator now? (Y/n): ").strip().lower()
            if response in ['', 'y', 'yes']:
                run_as_admin()
                return  # Exit current instance
            else:
                print("⚠️  Running with limited functionality...")
        
        # Add src to Python path and import
        src_path = os.path.join(os.path.dirname(__file__), 'src')
        sys.path.insert(0, src_path)
        
        from main import SquireOptimizerApp
        app = SquireOptimizerApp()
        sys.exit(app.run())
        
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        traceback.print_exc()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()