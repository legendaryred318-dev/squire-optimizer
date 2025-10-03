# src/core/__init__.py

# Core FPS monitoring module
from .nvidia_fps import NVIDIAFPSMonitor
from .amd_fps import AMDFPSMonitor
from .intel_fps import IntelFPSMonitor
from .real_fps_master import RealFPSMaster

__all__ = [
    'NVIDIAFPSMonitor',
    'AMDFPSMonitor', 
    'IntelFPSMonitor',
    'RealFPSMaster'
]

print("✅ Core FPS monitoring module initialized")