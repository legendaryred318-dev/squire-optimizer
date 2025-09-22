import ctypes
import sys
import os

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
    
    script = os.path.abspath(sys.argv[0])
    params = ' '.join([f'"{x}"' for x in sys.argv[1:]])
    
    # Request UAC elevation
    result = ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, f'"{script}" {params}', None, 1
    )
    
    return result > 32