import time
import threading
import subprocess
import re
from PyQt5.QtCore import QObject, pyqtSignal

class PingMonitor(QObject):
    ping_updated = pyqtSignal(int)  # ping in milliseconds
    
    def __init__(self):
        super().__init__()
        self.monitoring = False
        self.current_ping = 0
        self.ping_history = []
        self.ping_targets = ["8.8.8.8", "1.1.1.1"]  # Reduced targets
    
    def start_monitoring(self):
        """Start ping monitoring"""
        if self.monitoring:
            return
            
        self.monitoring = True
        # Don't move to thread - keep in main thread
        self.monitor_thread = threading.Thread(target=self.monitoring_loop, daemon=True)
        self.monitor_thread.start()
        print("🏓 Ping monitoring started")
    
    def stop_monitoring(self):
        """Stop ping monitoring"""
        self.monitoring = False
        print("🛑 Ping monitoring stopped")
    
    def monitoring_loop(self):
        """Main ping monitoring loop"""
        while self.monitoring:
            try:
                ping = self.get_best_ping()
                if ping > 0:
                    self.current_ping = ping
                    # Emit signal - Qt handles thread safety
                    self.ping_updated.emit(ping)
                
                time.sleep(3)  # Check every 3 seconds
                
            except Exception as e:
                print(f"❌ Ping monitoring error: {e}")
                time.sleep(5)
    
    def get_best_ping(self):
        """Get the best ping from targets"""
        pings = []
        
        for target in self.ping_targets:
            try:
                ping = self.ping_host(target)
                if ping > 0:
                    pings.append(ping)
            except:
                continue
        
        if pings:
            best_ping = min(pings)
            self.ping_history.append(best_ping)
            if len(self.ping_history) > 5:
                self.ping_history.pop(0)
            
            return int(sum(self.ping_history) / len(self.ping_history))
        
        return 0
    
    def ping_host(self, host):
        """Ping a host"""
        try:
            result = subprocess.run(
                ['ping', '-n', '1', '-w', '1000', host],
                capture_output=True,
                text=True,
                timeout=2
            )
            
            if result.returncode == 0:
                match = re.search(r'Average = (\d+)ms', result.stdout)
                if match:
                    return int(match.group(1))
                
                match = re.search(r'time[=<](\d+)ms', result.stdout)
                if match:
                    return int(match.group(1))
            
            return 0
            
        except subprocess.TimeoutExpired:
            return 0
        except Exception as e:
            return 0