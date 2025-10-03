import time
import psutil
from datetime import datetime
from typing import Dict, List, Optional


class PerformanceBenchmark:
    def __init__(self):
        self.benchmark_history: List[Dict] = []

    def start_benchmark(self, benchmark_name: str) -> Dict:
        """Start a new performance benchmark"""
        benchmark_id = f"{benchmark_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        initial_stats = {
            'id': benchmark_id,
            'name': benchmark_name,
            'start_time': datetime.now().isoformat(),
            'initial_cpu': psutil.cpu_percent(interval=1),
            'initial_memory': psutil.virtual_memory().percent,
            'initial_disk': psutil.disk_usage('/').percent if hasattr(psutil, 'disk_usage') else 0,
        }

        self.benchmark_history.append(initial_stats)
        return initial_stats

    def end_benchmark(self, benchmark_id: str) -> Optional[Dict]:
        """End a benchmark and calculate results"""
        for benchmark in self.benchmark_history:
            if benchmark['id'] == benchmark_id:
                final_stats = {
                    'end_time': datetime.now().isoformat(),
                    'final_cpu': psutil.cpu_percent(interval=1),
                    'final_memory': psutil.virtual_memory().percent,
                    'final_disk': psutil.disk_usage('/').percent if hasattr(psutil, 'disk_usage') else 0,
                }

                benchmark.update(final_stats)
                benchmark['improvements'] = self._calculate_improvements(benchmark)
                return benchmark

        return None

    def _calculate_improvements(self, benchmark: Dict) -> Dict:
        """Calculate performance improvements"""
        cpu_improvement = benchmark['initial_cpu'] - benchmark['final_cpu']
        memory_improvement = benchmark['initial_memory'] - benchmark['final_memory']

        return {
            'cpu_improvement': cpu_improvement,
            'memory_improvement': memory_improvement,
            'overall_score': max(0, min(100, (cpu_improvement * 2 + memory_improvement) * 10)),
        }

    def get_benchmark_history(self) -> List[Dict]:
        """Get benchmark history"""
        return self.benchmark_history

    def quick_system_scan(self) -> Dict:
        """Perform a quick system performance scan"""
        return {
            'timestamp': datetime.now().isoformat(),
            'cpu_usage': psutil.cpu_percent(interval=1),
            'memory_usage': psutil.virtual_memory().percent,
            'disk_usage': psutil.disk_usage('/').percent if hasattr(psutil, 'disk_usage') else 0,
            'running_processes': len(psutil.pids()),
            'system_health': self._calculate_system_health(),
        }

    def _calculate_system_health(self) -> str:
        """Calculate system health status"""
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory().percent

        score = 100 - (cpu * 0.5 + memory * 0.5)

        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Fair"
        else:
            return "Poor"


