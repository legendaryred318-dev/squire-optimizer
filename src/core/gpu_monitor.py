import threading
import time
from PyQt5.QtCore import QObject, pyqtSignal


class GPUMonitor(QObject):
    gpu_updated = pyqtSignal(int, int, int)  # usage%, temp C, vram%

    def __init__(self):
        super().__init__()
        self.monitoring = False
        self.thread = None
        self.gpu_type = self.detect_gpu_type()
        print(f"🎮 Detected GPU type: {self.gpu_type}")

    def detect_gpu_type(self):
        """Detect available GPU type using simple heuristics."""
        try:
            import subprocess
            result = subprocess.run(['nvidia-smi'], capture_output=True, text=True)
            if result.returncode == 0:
                return 'nvidia'
        except Exception:
            pass
        # TODO: Extend for AMD/Intel specific tooling
        return 'generic'

    def start_monitoring(self):
        if self.monitoring:
            return
        self.monitoring = True
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()

    def stop_monitoring(self):
        self.monitoring = False
        if self.thread:
            try:
                self.thread.join(timeout=2)
            except Exception:
                pass

    def _loop(self):
        while self.monitoring:
            try:
                usage, temp, vram = self._get_metrics()
                self.gpu_updated.emit(usage, temp, vram)
                time.sleep(1)
            except Exception as e:
                print(f"GPU monitoring error: {e}")
                time.sleep(5)

    def _get_metrics(self):
        if self.gpu_type == 'nvidia':
            return self._get_nvidia_metrics()
        return self._get_generic_metrics()

    def _get_nvidia_metrics(self):
        try:
            import subprocess
            result = subprocess.run([
                'nvidia-smi',
                '--query-gpu=utilization.gpu,temperature.gpu,memory.used,memory.total',
                '--format=csv,noheader,nounits'
            ], capture_output=True, text=True)
            if result.returncode == 0:
                line = result.stdout.strip()
                parts = [p.strip() for p in line.split(',')]
                if len(parts) >= 4:
                    usage = int(parts[0])
                    temp = int(parts[1])
                    mem_used = int(parts[2])
                    mem_total = int(parts[3])
                    vram_pct = int((mem_used / mem_total) * 100) if mem_total else 0
                    return usage, temp, vram_pct
        except Exception as e:
            print(f"NVIDIA metrics error: {e}")
        return 0, 0, 0

    def _get_generic_metrics(self):
        # Fallback: approximate based on CPU usage
        try:
            import psutil
            cpu = psutil.cpu_percent()
        except Exception:
            cpu = 0
        usage = min(100, int(cpu * 1.2))
        temp = 40 + usage // 3
        vram_pct = min(100, int(cpu * 0.8))
        return usage, temp, vram_pct
