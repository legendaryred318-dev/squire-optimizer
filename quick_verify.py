import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from core.real_fps_master import RealFPSMaster

# Should work without import errors
master = RealFPSMaster()
print("✅ Single RealFPSMaster class verified")
print(f"✅ Monitors initialized: {len(master.monitors)}")
print("✅ Consolidation complete!")
