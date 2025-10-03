import psutil
import statistics
from datetime import datetime
from collections import deque, defaultdict
from PyQt5.QtCore import QObject, pyqtSignal, QTimer


class PerformanceAnalyzer(QObject):
    analysis_ready = pyqtSignal(dict)
    bottleneck_detected = pyqtSignal(str, dict)
    optimization_suggested = pyqtSignal(list)

    def __init__(self):
        super().__init__()
        self.performance_history = defaultdict(lambda: deque(maxlen=100))
        self.analysis_timer = QTimer()
        self.analysis_timer.timeout.connect(self.analyze_performance)
        self.thresholds = {
            'cpu_usage_high': 85,
            'memory_usage_high': 80,
        }

    def start_monitoring(self):
        self.analysis_timer.start(2000)
        print("🤖 AI performance monitoring started")

    def stop_monitoring(self):
        self.analysis_timer.stop()
        print("🛑 AI performance monitoring stopped")

    def set_analysis_interval(self, seconds: float):
        """Adjust analysis interval in seconds at runtime"""
        try:
            ms = max(250, int(seconds * 1000))
            self.analysis_timer.setInterval(ms)
            print(f"⏱️ AI analysis interval set to {ms} ms")
        except Exception as e:
            print(f"❌ Failed to set analysis interval: {e}")

    def analyze_performance(self):
        try:
            metrics = self._collect_metrics()
            analysis = self._analyze_metrics(metrics)
            self.analysis_ready.emit(analysis)

            bottlenecks = []
            if analysis['cpu']['bottleneck']:
                bottlenecks.append('cpu')
            if analysis['memory']['bottleneck']:
                bottlenecks.append('memory')
            for b in bottlenecks:
                self.bottleneck_detected.emit(b, analysis)

            suggestions = self._suggest(analysis, bottlenecks)
            if suggestions:
                self.optimization_suggested.emit(suggestions)
        except Exception as e:
            print(f"❌ Performance analysis failed: {e}")

    def _collect_metrics(self):
        cpu = psutil.cpu_percent(interval=0.05)
        mem = psutil.virtual_memory()
        metrics = {
            'timestamp': datetime.now().isoformat(),
            'cpu': {'usage_percent': cpu},
            'memory': {'usage_percent': mem.percent},
        }
        self.performance_history['cpu_usage'].append(cpu)
        self.performance_history['memory_usage'].append(mem.percent)
        return metrics

    def _analyze_metrics(self, metrics):
        cpu_hist = list(self.performance_history['cpu_usage'])
        mem_hist = list(self.performance_history['memory_usage'])
        cpu_avg = statistics.mean(cpu_hist) if cpu_hist else metrics['cpu']['usage_percent']
        mem_avg = statistics.mean(mem_hist) if mem_hist else metrics['memory']['usage_percent']
        cpu_var = statistics.pvariance(cpu_hist) if len(cpu_hist) > 1 else 0
        mem_var = statistics.pvariance(mem_hist) if len(mem_hist) > 1 else 0
        stability_score = max(0, 100 - (cpu_var * 0.5 + mem_var * 0.3))
        return {
            'summary': 'OK',
            'cpu': {
                'usage_current': metrics['cpu']['usage_percent'],
                'usage_avg': round(cpu_avg, 1),
                'bottleneck': metrics['cpu']['usage_percent'] > self.thresholds['cpu_usage_high'],
            },
            'memory': {
                'usage_current': metrics['memory']['usage_percent'],
                'usage_avg': round(mem_avg, 1),
                'bottleneck': metrics['memory']['usage_percent'] > self.thresholds['memory_usage_high'],
            },
            'stability': {
                'score': round(stability_score, 1),
            },
        }

    def _suggest(self, analysis, bottlenecks):
        suggestions = []
        if 'cpu' in bottlenecks:
            suggestions.append({
                'type': 'cpu_optimization',
                'title': 'CPU Bottleneck Detected',
                'estimated_impact': '15-30% performance improvement',
                'actions': [
                    'Reduce CPU-intensive game settings',
                    'Close background applications',
                    'Enable high-performance power plan',
                ],
            })
        if 'memory' in bottlenecks:
            suggestions.append({
                'type': 'memory_optimization',
                'title': 'Memory Pressure Detected',
                'estimated_impact': '10-20% performance improvement',
                'actions': [
                    'Reduce texture quality',
                    'Close unused tabs/apps',
                    'Disable memory-heavy startup programs',
                ],
            })
        return suggestions
