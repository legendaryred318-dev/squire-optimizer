import os
import subprocess
import psutil

def run_command(command, admin=False):
    """Run a system command with graceful error handling"""
    try:
        if admin:
            # Try to run as administrator
            try:
                result = subprocess.run(
                    ['powershell', '-Command', f'Start-Process cmd -ArgumentList "/c {command}" -Verb RunAs -Wait'],
                    capture_output=True, text=True, check=True, timeout=30
                )
                return result.stdout
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
                return f"Admin command failed: {str(e)}"
        else:
            # Regular command execution
            result = subprocess.run(command, shell=True, capture_output=True, text=True, check=True, timeout=30)
            return result.stdout
    except Exception as e:
        return f"Command error: {str(e)}"

def safe_import(module_name, class_name=None):
    """Safely import a module with graceful fallback"""
    try:
        if class_name:
            module = __import__(module_name, fromlist=[class_name])
            return getattr(module, class_name)
        else:
            return __import__(module_name)
    except ImportError:
        return None

# Check for optional dependencies
WIN32_AVAILABLE = safe_import('win32api') is not None
GPU_AVAILABLE = safe_import('GPUtil') is not None

if not WIN32_AVAILABLE:
    print("⚠️  pywin32 not available. Some advanced features will be limited.")
if not GPU_AVAILABLE:
    print("⚠️  GPUtil not available. GPU monitoring will be limited.")