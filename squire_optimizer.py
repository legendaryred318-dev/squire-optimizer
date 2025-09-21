import os
import sys
import subprocess
import psutil
import platform
from datetime import datetime

class SquireOptimizer:
    def __init__(self):
        self.version = "1.0.0"
        self.log_file = "squire_optimizer.log"
        self.setup_directories()
        
    def setup_directories(self):
        """Create necessary directories"""
        directories = ["logs", "backups", "profiles"]
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
                
    def log_message(self, message):
        """Log messages to file"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        with open(f"logs/{self.log_file}", "a", encoding="utf-8") as log_file:
            log_file.write(log_entry)
            
        print(log_entry.strip())
        
    def run_as_admin(self):
        """Check if running as administrator"""
        try:
            # Try to create a file in Windows directory (requires admin)
            test_file = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "test.tmp")
            with open(test_file, "w") as f:
                f.write("test")
            os.remove(test_file)
            return True
        except PermissionError:
            return False
            
    def get_system_info(self):
        """Gather basic system information"""
        info = {
            "os": platform.system(),
            "os_version": platform.version(),
            "architecture": platform.architecture()[0],
            "processor": platform.processor(),
            "total_ram": round(psutil.virtual_memory().total / (1024 ** 3), 2),  # GB
            "cpu_cores": psutil.cpu_count(logical=False),
            "cpu_threads": psutil.cpu_count(logical=True)
        }
        return info
        
    def clean_temp_files(self):
        """Clean temporary files"""
        self.log_message("Cleaning temporary files...")
        
        temp_dirs = [
            os.environ.get("TEMP", ""),
            os.environ.get("TMP", ""),
            os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Temp"),
            os.path.expanduser("~\\AppData\\Local\\Temp")
        ]
        
        cleaned_count = 0
        for temp_dir in temp_dirs:
            if os.path.exists(temp_dir):
                try:
                    for item in os.listdir(temp_dir):
                        item_path = os.path.join(temp_dir, item)
                        try:
                            if os.path.isfile(item_path):
                                os.remove(item_path)
                                cleaned_count += 1
                            elif os.path.isdir(item_path):
                                # Be careful with directories - maybe skip or add confirmation
                                pass
                        except Exception as e:
                            continue  # Skip files we can't delete
                except Exception as e:
                    self.log_message(f"Could not access {temp_dir}: {e}")
                    
        self.log_message(f"Cleaned {cleaned_count} temporary files")
        return cleaned_count
        
    def flush_dns(self):
        """Flush DNS cache"""
        self.log_message("Flushing DNS cache...")
        try:
            result = subprocess.run(["ipconfig", "/flushdns"], 
                                  capture_output=True, text=True, check=True)
            self.log_message("DNS cache flushed successfully")
            return True
        except subprocess.CalledProcessError as e:
            self.log_message(f"Failed to flush DNS: {e}")
            return False
            
    def optimize_network(self):
        """Optimize network settings"""
        self.log_message("Optimizing network settings...")
        
        commands = [
            ["netsh", "winsock", "reset"],
            ["netsh", "int", "tcp", "set", "global", "autotuninglevel=normal"],
            ["netsh", "int", "tcp", "set", "global", "congestionprovider=ctcp"]
        ]
        
        success_count = 0
        for cmd in commands:
            try:
                subprocess.run(cmd, capture_output=True, check=True)
                success_count += 1
            except subprocess.CalledProcessError as e:
                self.log_message(f"Failed to run {cmd[0]}: {e}")
                
        self.log_message(f"Network optimization completed ({success_count}/{len(commands)} successful)")
        return success_count

def main():
    """Main function"""
    print("=" * 60)
    print("          SQUIRE OPTIMIZER - PYTHON EDITION")
    print("          Medieval Power. Modern Performance.")
    print("=" * 60)
    print()
    
    # Initialize optimizer
    optimizer = SquireOptimizer()
    
    # Check admin privileges
    if not optimizer.run_as_admin():
        print("⚠️  Please run as Administrator for full functionality!")
        print("   Right-click and select 'Run as administrator'")
        input("Press Enter to continue with limited functionality...")
        print()
    
    # Show system info
    system_info = optimizer.get_system_info()
    print("🔧 System Information:")
    print(f"   OS: {system_info['os']} {system_info['os_version']}")
    print(f"   Architecture: {system_info['architecture']}")
    print(f"   RAM: {system_info['total_ram']} GB")
    print(f"   CPU: {system_info['cpu_cores']} cores, {system_info['cpu_threads']} threads")
    print()
    
    # Main menu
    while True:
        print("Please select an option:")
        print("1. Clean Temporary Files")
        print("2. Flush DNS Cache")
        print("3. Optimize Network Settings")
        print("4. Show System Information")
        print("5. Exit")
        print()
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            optimizer.clean_temp_files()
        elif choice == "2":
            optimizer.flush_dns()
        elif choice == "3":
            optimizer.optimize_network()
        elif choice == "4":
            print()
            for key, value in system_info.items():
                print(f"   {key.replace('_', ' ').title()}: {value}")
            print()
        elif choice == "5":
            print("Thank you for using Squire Optimizer!")
            break
        else:
            print("Invalid choice. Please try again.")
            
        print("-" * 40)
        input("Press Enter to continue...")
        print()

if __name__ == "__main__":
    main()