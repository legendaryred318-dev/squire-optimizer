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

def check_dependencies():
    """Check and install required dependencies"""
    required_packages = ['psutil', 'PyQt5']
    
    print("🔍 Checking dependencies...")
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is missing")
            response = input(f"Install {package} now? (y/N): ")
            if response.lower() == 'y':
                try:
                    import subprocess
                    subprocess.check_call([sys.executable, "-m", "pip", "install", package])
                    print(f"✅ {package} installed successfully")
                except Exception as e:
                    print(f"❌ Failed to install {package}: {e}")
                    return False
            else:
                print(f"⚠️  {package} is required. Please install it manually:")
                print(f"   pip install {package}")
                return False
    return True

def main():
    """Main application entry point"""
    try:
        # Check dependencies first
        if not check_dependencies():
            print("❌ Missing required dependencies. Please install them and try again.")
            input("Press Enter to exit...")
            return
        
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
        app.run()
        
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        traceback.print_exc()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()