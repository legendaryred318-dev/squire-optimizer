import subprocess
import os
import psutil
from PyQt5.QtCore import QObject, pyqtSignal

class WindowsPowerManager(QObject):
    power_plan_changed = pyqtSignal(str)  # plan_name
    power_settings_changed = pyqtSignal(dict)  # settings
    
    def __init__(self):
        super().__init__()
        self.power_plans = {
            "ultimate": "e9a42b02-d5df-448d-aa00-03f14749eb61",
            "high": "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c", 
            "balanced": "381b4222-f694-41f0-9685-ff5bb260df2e",
            "power_saver": "a1841308-3541-4fab-bc81-f71556f20b4a"
        }
        self.current_plan = None
        self.original_plan = None
        self.load_current_plan()
    
    def load_current_plan(self):
        """Load the currently active power plan"""
        try:
            result = subprocess.run([
                'powercfg', '/getactivescheme'
            ], capture_output=True, text=True, check=True)
            
            # Parse the output to get the current plan
            output = result.stdout
            for plan_name, guid in self.power_plans.items():
                if guid in output:
                    self.current_plan = plan_name
                    if not self.original_plan:
                        self.original_plan = plan_name
                    break
            
            print(f"Current power plan: {self.current_plan}")
            
        except subprocess.CalledProcessError as e:
            print(f"Error getting current power plan: {e}")
        except Exception as e:
            print(f"Unexpected error loading power plan: {e}")
    
    def set_power_plan(self, plan_name):
        """Set Windows power plan"""
        if plan_name not in self.power_plans:
            return f"Unknown power plan: {plan_name}"
        
        guid = self.power_plans[plan_name]
        
        try:
            result = subprocess.run([
                'powercfg', '/setactive', guid
            ], capture_output=True, text=True, check=True)
            
            self.current_plan = plan_name
            self.power_plan_changed.emit(plan_name)
            
            return f"Power plan set to: {plan_name}"
            
        except subprocess.CalledProcessError as e:
            error_msg = f"Failed to set power plan: {plan_name} - {e.stderr}"
            print(error_msg)
            return error_msg
        except Exception as e:
            error_msg = f"Unexpected error setting power plan: {e}"
            print(error_msg)
            return error_msg
    
    def get_available_plans(self):
        """Get list of available power plans"""
        try:
            result = subprocess.run([
                'powercfg', '/list'
            ], capture_output=True, text=True, check=True)
            
            plans = []
            lines = result.stdout.split('\n')
            
            for line in lines:
                if 'GUID:' in line:
                    # Extract GUID and plan name
                    parts = line.split()
                    if len(parts) >= 2:
                        guid = parts[1]
                        plan_name = ' '.join(parts[2:]) if len(parts) > 2 else 'Unknown'
                        plans.append({
                            'guid': guid,
                            'name': plan_name,
                            'type': self.get_plan_type(guid)
                        })
            
            return plans
            
        except subprocess.CalledProcessError as e:
            print(f"Error getting available power plans: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error getting power plans: {e}")
            return []
    
    def get_plan_type(self, guid):
        """Get the type of power plan from GUID"""
        for plan_type, plan_guid in self.power_plans.items():
            if plan_guid == guid:
                return plan_type
        return 'custom'
    
    def get_current_plan(self):
        """Get the currently active power plan"""
        return self.current_plan
    
    def restore_original_plan(self):
        """Restore the original power plan"""
        if self.original_plan:
            return self.set_power_plan(self.original_plan)
        return "No original plan to restore"
    
    def optimize_for_gaming(self):
        """Optimize power settings for gaming"""
        try:
            # Set to high performance plan
            result = self.set_power_plan("high")
            
            # Additional gaming optimizations
            gaming_settings = {
                'cpu_min_state': 100,  # Keep CPU at 100%
                'usb_selective_suspend': False,
                'pci_express_link_state': 'off',
                'processor_idle_disable': True
            }
            
            self.apply_power_settings(gaming_settings)
            
            return f"Gaming optimization applied: {result}"
            
        except Exception as e:
            return f"Error optimizing for gaming: {e}"
    
    def optimize_for_battery(self):
        """Optimize power settings for battery life"""
        try:
            # Set to power saver plan
            result = self.set_power_plan("power_saver")
            
            # Additional battery optimizations
            battery_settings = {
                'cpu_max_state': 50,  # Limit CPU to 50%
                'usb_selective_suspend': True,
                'pci_express_link_state': 'moderate',
                'processor_idle_disable': False
            }
            
            self.apply_power_settings(battery_settings)
            
            return f"Battery optimization applied: {result}"
            
        except Exception as e:
            return f"Error optimizing for battery: {e}"
    
    def optimize_for_streaming(self):
        """Optimize power settings for streaming"""
        try:
            # Set to balanced plan for stability
            result = self.set_power_plan("balanced")
            
            # Streaming-specific optimizations
            streaming_settings = {
                'cpu_min_state': 50,  # Keep CPU responsive
                'usb_selective_suspend': False,
                'pci_express_link_state': 'moderate',
                'processor_idle_disable': False
            }
            
            self.apply_power_settings(streaming_settings)
            
            return f"Streaming optimization applied: {result}"
            
        except Exception as e:
            return f"Error optimizing for streaming: {e}"
    
    def apply_power_settings(self, settings):
        """Apply specific power settings"""
        try:
            for setting_name, value in settings.items():
                if setting_name == 'cpu_min_state':
                    self.set_cpu_minimum_state(value)
                elif setting_name == 'cpu_max_state':
                    self.set_cpu_maximum_state(value)
                elif setting_name == 'usb_selective_suspend':
                    self.set_usb_selective_suspend(value)
                elif setting_name == 'pci_express_link_state':
                    self.set_pci_express_link_state(value)
                elif setting_name == 'processor_idle_disable':
                    self.set_processor_idle_disable(value)
            
            self.power_settings_changed.emit(settings)
            
        except Exception as e:
            print(f"Error applying power settings: {e}")
    
    def set_cpu_minimum_state(self, percentage):
        """Set CPU minimum state percentage"""
        try:
            subprocess.run([
                'powercfg', '/setacvalueindex', 'SCHEME_CURRENT', 
                'SUB_PROCESSOR', 'PROCTHROTTLEMIN', str(percentage)
            ], check=True)
            
            subprocess.run([
                'powercfg', '/setdcvalueindex', 'SCHEME_CURRENT',
                'SUB_PROCESSOR', 'PROCTHROTTLEMIN', str(percentage)
            ], check=True)
            
        except subprocess.CalledProcessError as e:
            print(f"Error setting CPU minimum state: {e}")
    
    def set_cpu_maximum_state(self, percentage):
        """Set CPU maximum state percentage"""
        try:
            subprocess.run([
                'powercfg', '/setacvalueindex', 'SCHEME_CURRENT',
                'SUB_PROCESSOR', 'PROCTHROTTLEMAX', str(percentage)
            ], check=True)
            
            subprocess.run([
                'powercfg', '/setdcvalueindex', 'SCHEME_CURRENT',
                'SUB_PROCESSOR', 'PROCTHROTTLEMAX', str(percentage)
            ], check=True)
            
        except subprocess.CalledProcessError as e:
            print(f"Error setting CPU maximum state: {e}")
    
    def set_usb_selective_suspend(self, enabled):
        """Enable or disable USB selective suspend"""
        try:
            value = 1 if enabled else 0
            subprocess.run([
                'powercfg', '/setacvalueindex', 'SCHEME_CURRENT',
                'SUB_USB', 'USBSELECTIVESUSPEND', str(value)
            ], check=True)
            
            subprocess.run([
                'powercfg', '/setdcvalueindex', 'SCHEME_CURRENT',
                'SUB_USB', 'USBSELECTIVESUSPEND', str(value)
            ], check=True)
            
        except subprocess.CalledProcessError as e:
            print(f"Error setting USB selective suspend: {e}")
    
    def set_pci_express_link_state(self, state):
        """Set PCI Express link state power management"""
        try:
            state_map = {
                'off': 0,
                'moderate': 1,
                'maximum': 2
            }
            
            value = state_map.get(state, 0)
            
            subprocess.run([
                'powercfg', '/setacvalueindex', 'SCHEME_CURRENT',
                'SUB_PCIEXPRESS', 'ASPM', str(value)
            ], check=True)
            
            subprocess.run([
                'powercfg', '/setdcvalueindex', 'SCHEME_CURRENT',
                'SUB_PCIEXPRESS', 'ASPM', str(value)
            ], check=True)
            
        except subprocess.CalledProcessError as e:
            print(f"Error setting PCI Express link state: {e}")
    
    def set_processor_idle_disable(self, disabled):
        """Enable or disable processor idle states"""
        try:
            value = 1 if disabled else 0
            subprocess.run([
                'powercfg', '/setacvalueindex', 'SCHEME_CURRENT',
                'SUB_PROCESSOR', 'IDLEDISABLE', str(value)
            ], check=True)
            
            subprocess.run([
                'powercfg', '/setdcvalueindex', 'SCHEME_CURRENT',
                'SUB_PROCESSOR', 'IDLEDISABLE', str(value)
            ], check=True)
            
        except subprocess.CalledProcessError as e:
            print(f"Error setting processor idle disable: {e}")
    
    def get_power_settings(self):
        """Get current power settings"""
        try:
            result = subprocess.run([
                'powercfg', '/query', 'SCHEME_CURRENT'
            ], capture_output=True, text=True, check=True)
            
            settings = {}
            lines = result.stdout.split('\n')
            
            for line in lines:
                if 'PROCTHROTTLEMIN' in line:
                    settings['cpu_min_state'] = self.extract_setting_value(line)
                elif 'PROCTHROTTLEMAX' in line:
                    settings['cpu_max_state'] = self.extract_setting_value(line)
                elif 'USBSELECTIVESUSPEND' in line:
                    settings['usb_selective_suspend'] = self.extract_setting_value(line) == 1
                elif 'ASPM' in line:
                    settings['pci_express_link_state'] = self.extract_setting_value(line)
                elif 'IDLEDISABLE' in line:
                    settings['processor_idle_disable'] = self.extract_setting_value(line) == 1
            
            return settings
            
        except subprocess.CalledProcessError as e:
            print(f"Error getting power settings: {e}")
            return {}
        except Exception as e:
            print(f"Unexpected error getting power settings: {e}")
            return {}
    
    def extract_setting_value(self, line):
        """Extract setting value from powercfg output line"""
        try:
            # Look for the value in the line
            parts = line.split()
            for part in parts:
                if part.isdigit():
                    return int(part)
        except Exception as e:
            print(f"Error extracting setting value: {e}")
        return 0
    
    def create_custom_plan(self, plan_name, base_plan="balanced"):
        """Create a custom power plan"""
        try:
            if base_plan not in self.power_plans:
                return f"Unknown base plan: {base_plan}"
            
            base_guid = self.power_plans[base_plan]
            
            # Create a new power plan
            result = subprocess.run([
                'powercfg', '/duplicatescheme', base_guid, plan_name
            ], capture_output=True, text=True, check=True)
            
            # Extract the new GUID from the output
            output = result.stdout
            new_guid = None
            for line in output.split('\n'):
                if 'GUID:' in line:
                    new_guid = line.split('GUID:')[1].strip()
                    break
            
            if new_guid:
                # Store the custom plan
                self.power_plans[plan_name.lower().replace(' ', '_')] = new_guid
                return f"Custom plan '{plan_name}' created with GUID: {new_guid}"
            else:
                return f"Failed to create custom plan '{plan_name}'"
                
        except subprocess.CalledProcessError as e:
            return f"Error creating custom plan: {e}"
        except Exception as e:
            return f"Unexpected error creating custom plan: {e}"
    
    def delete_custom_plan(self, plan_name):
        """Delete a custom power plan"""
        try:
            if plan_name not in self.power_plans:
                return f"Plan '{plan_name}' not found"
            
            guid = self.power_plans[plan_name]
            
            subprocess.run([
                'powercfg', '/delete', guid
            ], capture_output=True, text=True, check=True)
            
            # Remove from our list
            del self.power_plans[plan_name]
            
            return f"Custom plan '{plan_name}' deleted"
            
        except subprocess.CalledProcessError as e:
            return f"Error deleting custom plan: {e}"
        except Exception as e:
            return f"Unexpected error deleting custom plan: {e}"
    
    def get_power_plan_info(self, plan_name):
        """Get detailed information about a power plan"""
        try:
            if plan_name not in self.power_plans:
                return None
            
            guid = self.power_plans[plan_name]
            
            result = subprocess.run([
                'powercfg', '/query', guid
            ], capture_output=True, text=True, check=True)
            
            info = {
                'name': plan_name,
                'guid': guid,
                'settings': self.parse_power_settings(result.stdout)
            }
            
            return info
            
        except subprocess.CalledProcessError as e:
            print(f"Error getting power plan info: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error getting power plan info: {e}")
            return None
    
    def parse_power_settings(self, output):
        """Parse power settings from powercfg output"""
        settings = {}
        lines = output.split('\n')
        
        for line in lines:
            if 'PROCTHROTTLEMIN' in line:
                settings['cpu_min_state'] = self.extract_setting_value(line)
            elif 'PROCTHROTTLEMAX' in line:
                settings['cpu_max_state'] = self.extract_setting_value(line)
            elif 'USBSELECTIVESUSPEND' in line:
                settings['usb_selective_suspend'] = self.extract_setting_value(line) == 1
            elif 'ASPM' in line:
                settings['pci_express_link_state'] = self.extract_setting_value(line)
            elif 'IDLEDISABLE' in line:
                settings['processor_idle_disable'] = self.extract_setting_value(line) == 1
        
        return settings
    
    def is_admin_required(self):
        """Check if admin privileges are required for power management"""
        try:
            # Try to run a simple powercfg command
            result = subprocess.run([
                'powercfg', '/list'
            ], capture_output=True, text=True)
            
            return result.returncode != 0
            
        except Exception as e:
            print(f"Error checking admin requirements: {e}")
            return True
    
    def get_power_plan_recommendation(self, usage_type="gaming"):
        """Get power plan recommendation based on usage type"""
        recommendations = {
            "gaming": "high",
            "competitive": "high", 
            "streaming": "balanced",
            "battery": "power_saver",
            "performance": "high",
            "balanced": "balanced"
        }
        
        return recommendations.get(usage_type, "balanced")
