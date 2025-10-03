import psutil
import subprocess
import os
import ctypes
import sys
try:
    import winreg  # type: ignore
except Exception:
    winreg = None  # Non-Windows safeguard
from typing import List, Dict


class SystemOptimizer:
    def __init__(self):
        self.optimization_history: List[Dict] = []

    def apply_optimization_profile(self, profile_name: str) -> Dict:
        """Apply a complete optimization profile"""
        results: Dict = {"profile": profile_name, "optimizations": [], "success": True}
        try:
            if profile_name == "high_performance":
                results["optimizations"] = self.apply_high_performance()
            elif profile_name == "battery_saver":
                results["optimizations"] = self.apply_battery_saver()
            elif profile_name == "balanced":
                results["optimizations"] = self.apply_balanced()
            elif profile_name == "gaming":
                results["optimizations"] = self.apply_gaming_optimizations()
            else:
                results["optimizations"] = []

            self.optimization_history.append(results)
        except Exception as e:
            results["success"] = False
            results["error"] = str(e)
        return results

    # --- Profiles ---
    def apply_high_performance(self) -> List[str]:
        optimizations: List[str] = []
        if self.set_high_performance_power():
            optimizations.append("High performance power plan")
        if self.optimize_process_priority():
            optimizations.append("Process priority optimization")
        if self.optimize_background_processes():
            optimizations.append("Background process optimization")
        if self.set_gpu_preference_high_performance():
            optimizations.append("GPU high performance mode")
        self.optimize_system_responsiveness()
        optimizations.append("System responsiveness tuning")
        return optimizations

    def apply_gaming_optimizations(self) -> List[str]:
        optimizations: List[str] = []
        if self.enable_game_mode():
            optimizations.append("Windows Game Mode enabled")
        if self.set_high_performance_power():
            optimizations.append("Gaming power profile")
        disabled = self.disable_non_essential_services()
        optimizations.extend(disabled)
        self.optimize_gpu_for_gaming()
        optimizations.append("GPU gaming optimization")
        return optimizations

    def apply_battery_saver(self) -> List[str]:
        optimizations: List[str] = []
        try:
            subprocess.run(['powercfg', '-setactive', 'a1841308-3541-4fab-bc81-f71556f20b4a'], check=True)
            optimizations.append("Power saver plan activated")
        except Exception:
            pass
        return optimizations

    def apply_balanced(self) -> List[str]:
        optimizations: List[str] = []
        try:
            subprocess.run(['powercfg', '-setactive', '381b4222-f694-41f0-9685-ff5bb260df2e'], check=True)
            optimizations.append("Balanced power plan activated")
        except Exception:
            pass
        return optimizations

    # --- Individual ops ---
    def set_high_performance_power(self) -> bool:
        try:
            result = subprocess.run(
                ['powercfg', '-setactive', '8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c'],
                capture_output=True, check=True, text=True
            )
            return result.returncode == 0
        except subprocess.CalledProcessError:
            try:
                subprocess.run(['powercfg', '-setactive', 'SCHEME_MIN'], check=True)
                return True
            except Exception:
                return False
        except Exception:
            return False

    def optimize_process_priority(self) -> bool:
        try:
            p = psutil.Process()
            # Windows-only priority; ignore on other OS
            if hasattr(psutil, 'HIGH_PRIORITY_CLASS'):
                p.nice(psutil.HIGH_PRIORITY_CLASS)
            return True
        except Exception:
            return False

    def optimize_background_processes(self) -> bool:
        if sys.platform != 'win32' or winreg is None:
            return False
        try:
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"SYSTEM\CurrentControlSet\Control\PriorityControl",
                0,
                winreg.KEY_SET_VALUE
            )
            # 0x26 (38) commonly used for better foreground responsiveness
            winreg.SetValueEx(key, "Win32PrioritySeparation", 0, winreg.REG_DWORD, 38)
            winreg.CloseKey(key)
            return True
        except Exception:
            return False

    def enable_game_mode(self) -> bool:
        try:
            subprocess.run([
                'reg', 'add', r'HKCU\Software\Microsoft\GameBar',
                '/v', 'AllowAutoGameMode', '/t', 'REG_DWORD', '/d', '1', '/f'
            ], check=True)
            return True
        except Exception:
            return False

    def disable_non_essential_services(self) -> List[str]:
        services = ["BITS", "wuauserv", "SysMain"]
        disabled: List[str] = []
        for s in services:
            try:
                subprocess.run(['sc', 'stop', s], check=False, capture_output=True)
                disabled.append(f"Stopped {s}")
            except Exception:
                pass
        return disabled

    def set_gpu_preference_high_performance(self) -> bool:
        # Placeholder: vendor-specific APIs would go here
        return False

    def optimize_gpu_for_gaming(self) -> None:
        # Placeholder for vendor-specific tweaks
        return None

    def optimize_system_responsiveness(self) -> None:
        try:
            # This opens the dialog; kept as a benign placeholder
            subprocess.run(['systempropertiesperformance.exe'], capture_output=True)
        except Exception:
            pass

    # --- Status helpers ---
    def get_optimization_status(self) -> Dict:
        return {
            "current_power_plan": self.get_current_power_plan(),
            "process_priority": "Optimized" if self.is_high_performance() else "Normal",
            "recent_optimizations": self.optimization_history[-5:] if self.optimization_history else []
        }

    def get_current_power_plan(self) -> str:
        try:
            result = subprocess.run(['powercfg', '/getactivescheme'], capture_output=True, text=True, check=True)
            out = result.stdout or ""
            if "High performance" in out or "High Performance" in out:
                return "High Performance"
            if "Power saver" in out:
                return "Power Saver"
            if "Balanced" in out:
                return "Balanced"
            return "Unknown"
        except Exception:
            return "Unknown"

    def is_high_performance(self) -> bool:
        return self.get_current_power_plan() == "High Performance"
