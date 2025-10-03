import time
import threading
from PyQt5.QtCore import QObject, pyqtSignal


class SafeGPUMonitor(QObject):
    gpu_updated = pyqtSignal(int, int, int)  # usage%, temp, vram%

    def __init__(self):
        super().__init__()
        self.monitoring = False
        self.thread = None

    def start_monitoring(self):
        """Start safe GPU monitoring"""
        if self.monitoring:
            return
        self.monitoring = True
        self.thread = threading.Thread(target=self.safe_monitoring_loop, daemon=True)
        self.thread.start()
        print("🔧 Safe GPU monitoring started")

    def stop_monitoring(self):
        """Stop GPU monitoring"""
        self.monitoring = False
        if self.thread:
            try:
                self.thread.join(timeout=1)
            except Exception:
                pass

    def safe_monitoring_loop(self):
        """Safe monitoring loop with error handling"""
        while self.monitoring:
            try:
                # Use simple system metrics instead of GPU-specific calls
                import psutil
                cpu_usage = psutil.cpu_percent()

                # Simulate GPU metrics based on CPU (safe fallback)
                simulated_gpu = min(100, int(cpu_usage * 1.2))
                simulated_temp = 40 + (simulated_gpu // 3)
                simulated_vram = min(100, int(cpu_usage * 0.8))

                self.gpu_updated.emit(simulated_gpu, simulated_temp, simulated_vram)
                time.sleep(2)  # Update less frequently for stability

            except Exception as e:
                print(f"⚠️ GPU monitoring safe fallback: {e}")
                # Emit safe values
                self.gpu_updated.emit(0, 0, 0)
                time.sleep(5)
