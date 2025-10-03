import psutil
import time
import threading
from PyQt5.QtCore import QObject, pyqtSignal, QTimer
from collections import deque

class AdvancedMetrics(QObject):
    metrics_updated = pyqtSignal(dict)  # {cpu: %, ram: %, temp: °C, fps: int}
    performance_alert = pyqtSignal(str, str)  # alert_type, message
    trend_analysis = pyqtSignal(dict)  # trend data
    
    def __init__(self):
        super().__init__()
        self.metrics_timer = QTimer()
        self.metrics_timer.timeout.connect(self.collect_metrics)
        self.collection_interval = 1000  # 1 second
        self.metrics_history = {
            'cpu': deque(maxlen=300),  # 5 minutes at 1 second intervals
            'ram': deque(maxlen=300),
            'fps': deque(maxlen=300),
            'temperature': deque(maxlen=300),
            'disk_io': deque(maxlen=300),
            'network_io': deque(maxlen=300)
        }
        self.alert_thresholds = {
            'cpu_high': 90,
            'cpu_critical': 95,
            'ram_high': 85,
            'ram_critical': 95,
            'temp_high': 80,
            'temp_critical': 90,
            'fps_low': 30,
            'fps_critical': 15
        }
        self.last_metrics = {}
        self.trend_analysis_timer = QTimer()
        self.trend_analysis_timer.timeout.connect(self.analyze_trends)
        self.trend_analysis_interval = 30000  # 30 seconds
        
    def start_monitoring(self):
        """Start metrics collection"""
        self.metrics_timer.start(self.collection_interval)
        self.trend_analysis_timer.start(self.trend_analysis_interval)
        print("📊 Advanced metrics monitoring started")
    
    def stop_monitoring(self):
        """Stop metrics collection"""
        self.metrics_timer.stop()
        self.trend_analysis_timer.stop()
        print("📊 Advanced metrics monitoring stopped")
    
    def collect_metrics(self):
        """Collect advanced system metrics"""
        try:
            metrics = {
                'timestamp': time.time(),
                'cpu_percent': psutil.cpu_percent(interval=0.1),
                'cpu_freq': self.get_cpu_frequency(),
                'cpu_cores': psutil.cpu_count(),
                'cpu_load_avg': self.get_cpu_load_average(),
                
                'ram_percent': psutil.virtual_memory().percent,
                'ram_used_gb': round(psutil.virtual_memory().used / (1024**3), 1),
                'ram_available_gb': round(psutil.virtual_memory().available / (1024**3), 1),
                'ram_total_gb': round(psutil.virtual_memory().total / (1024**3), 1),
                'ram_cached_gb': round(getattr(psutil.virtual_memory(), 'cached', 0) / (1024**3), 1),
                
                'swap_percent': psutil.swap_memory().percent,
                'swap_used_gb': round(psutil.swap_memory().used / (1024**3), 1),
                
                'disk_io': self.get_disk_activity(),
                'network_io': self.get_network_activity(),
                'temperature': self.get_temperature(),
                
                'running_processes': len(psutil.pids()),
                'boot_time': psutil.boot_time(),
                'uptime_hours': round((time.time() - psutil.boot_time()) / 3600, 1),
                
                'gpu_info': self.get_gpu_info(),
                'fps': self.get_current_fps()
            }
            
            # Store history for trends
            self.update_history(metrics)
            
            # Check for alerts
            self.check_alerts(metrics)
            
            # Emit metrics
            self.metrics_updated.emit(metrics)
            self.last_metrics = metrics
            
        except Exception as e:
            print(f"Error collecting metrics: {e}")
    
    def get_cpu_frequency(self):
        """Get CPU frequency information"""
        try:
            freq = psutil.cpu_freq()
            if freq:
                return {
                    'current': freq.current,
                    'min': freq.min,
                    'max': freq.max
                }
        except Exception as e:
            print(f"CPU frequency error: {e}")
        return {}
    
    def get_cpu_load_average(self):
        """Get CPU load average"""
        try:
            if hasattr(psutil, 'getloadavg'):
                load_avg = psutil.getloadavg()
                return {
                    '1min': load_avg[0],
                    '5min': load_avg[1],
                    '15min': load_avg[2]
                }
        except Exception as e:
            print(f"Load average error: {e}")
        return {}
    
    def get_disk_activity(self):
        """Get disk I/O activity"""
        try:
            disk_io = psutil.disk_io_counters()
            if disk_io:
                return {
                    'read_bytes': disk_io.read_bytes,
                    'write_bytes': disk_io.write_bytes,
                    'read_count': disk_io.read_count,
                    'write_count': disk_io.write_count,
                    'read_time': disk_io.read_time,
                    'write_time': disk_io.write_time
                }
        except Exception as e:
            print(f"Disk activity error: {e}")
        return {}
    
    def get_network_activity(self):
        """Get network I/O activity"""
        try:
            net_io = psutil.net_io_counters()
            if net_io:
                return {
                    'bytes_sent': net_io.bytes_sent,
                    'bytes_recv': net_io.bytes_recv,
                    'packets_sent': net_io.packets_sent,
                    'packets_recv': net_io.packets_recv,
                    'errin': net_io.errin,
                    'errout': net_io.errout,
                    'dropin': net_io.dropin,
                    'dropout': net_io.dropout
                }
        except Exception as e:
            print(f"Network activity error: {e}")
        return {}
    
    def get_temperature(self):
        """Get system temperature"""
        try:
            if hasattr(psutil, 'sensors_temperatures'):
                temps = psutil.sensors_temperatures()
                if temps:
                    temp_data = {}
                    for name, entries in temps.items():
                        if entries:
                            temp_data[name] = {
                                'current': entries[0].current,
                                'high': entries[0].high,
                                'critical': entries[0].critical
                            }
                    return temp_data
            else:
                # Fallback for systems without temperature sensors
                return {}
        except Exception as e:
            print(f"Temperature error: {e}")
        return {}
    
    def get_gpu_info(self):
        """Get GPU information"""
        try:
            # This would integrate with GPU monitoring libraries
            # For now, return basic info
            return {
                'gpu_count': 1,  # Placeholder
                'gpu_usage': 0,  # Would be populated by GPU monitoring
                'gpu_memory_used': 0,
                'gpu_memory_total': 0
            }
        except Exception as e:
            print(f"GPU info error: {e}")
        return {}
    
    def get_current_fps(self):
        """Get current FPS (would integrate with FPS monitoring)"""
        try:
            # This would integrate with the existing FPS monitoring system
            # For now, return a placeholder
            return 0  # Would be populated by FPS monitoring
        except Exception as e:
            print(f"FPS error: {e}")
        return 0
    
    def update_history(self, metrics):
        """Update metrics history"""
        try:
            self.metrics_history['cpu'].append(metrics.get('cpu_percent', 0))
            self.metrics_history['ram'].append(metrics.get('ram_percent', 0))
            self.metrics_history['fps'].append(metrics.get('fps', 0))
            
            # Temperature (average of all sensors)
            temp_data = metrics.get('temperature', {})
            if temp_data:
                avg_temp = sum(sensor.get('current', 0) for sensor in temp_data.values()) / len(temp_data)
                self.metrics_history['temperature'].append(avg_temp)
            else:
                self.metrics_history['temperature'].append(0)
            
            # Disk I/O (total bytes)
            disk_io = metrics.get('disk_io', {})
            total_disk_io = disk_io.get('read_bytes', 0) + disk_io.get('write_bytes', 0)
            self.metrics_history['disk_io'].append(total_disk_io)
            
            # Network I/O (total bytes)
            net_io = metrics.get('network_io', {})
            total_net_io = net_io.get('bytes_sent', 0) + net_io.get('bytes_recv', 0)
            self.metrics_history['network_io'].append(total_net_io)
            
        except Exception as e:
            print(f"History update error: {e}")
    
    def check_alerts(self, metrics):
        """Check for performance alerts"""
        try:
            cpu_percent = metrics.get('cpu_percent', 0)
            ram_percent = metrics.get('ram_percent', 0)
            fps = metrics.get('fps', 0)
            
            # CPU alerts
            if cpu_percent >= self.alert_thresholds['cpu_critical']:
                self.performance_alert.emit('cpu_critical', f'CPU usage critical: {cpu_percent:.1f}%')
            elif cpu_percent >= self.alert_thresholds['cpu_high']:
                self.performance_alert.emit('cpu_high', f'CPU usage high: {cpu_percent:.1f}%')
            
            # RAM alerts
            if ram_percent >= self.alert_thresholds['ram_critical']:
                self.performance_alert.emit('ram_critical', f'RAM usage critical: {ram_percent:.1f}%')
            elif ram_percent >= self.alert_thresholds['ram_high']:
                self.performance_alert.emit('ram_high', f'RAM usage high: {ram_percent:.1f}%')
            
            # Temperature alerts
            temp_data = metrics.get('temperature', {})
            for sensor_name, sensor_data in temp_data.items():
                current_temp = sensor_data.get('current', 0)
                if current_temp >= self.alert_thresholds['temp_critical']:
                    self.performance_alert.emit('temp_critical', f'{sensor_name} temperature critical: {current_temp:.1f}°C')
                elif current_temp >= self.alert_thresholds['temp_high']:
                    self.performance_alert.emit('temp_high', f'{sensor_name} temperature high: {current_temp:.1f}°C')
            
            # FPS alerts
            if fps > 0:  # Only alert if FPS is being monitored
                if fps <= self.alert_thresholds['fps_critical']:
                    self.performance_alert.emit('fps_critical', f'FPS critically low: {fps}')
                elif fps <= self.alert_thresholds['fps_low']:
                    self.performance_alert.emit('fps_low', f'FPS low: {fps}')
                    
        except Exception as e:
            print(f"Alert check error: {e}")
    
    def analyze_trends(self):
        """Analyze performance trends"""
        try:
            if len(self.metrics_history['cpu']) < 10:
                return  # Need at least 10 data points
            
            trends = {}
            
            # CPU trend
            cpu_data = list(self.metrics_history['cpu'])
            trends['cpu'] = self.calculate_trend(cpu_data)
            
            # RAM trend
            ram_data = list(self.metrics_history['ram'])
            trends['ram'] = self.calculate_trend(ram_data)
            
            # FPS trend
            fps_data = list(self.metrics_history['fps'])
            trends['fps'] = self.calculate_trend(fps_data)
            
            # Temperature trend
            temp_data = list(self.metrics_history['temperature'])
            trends['temperature'] = self.calculate_trend(temp_data)
            
            # Performance score trend
            trends['performance_score'] = self.calculate_performance_score()
            
            self.trend_analysis.emit(trends)
            
        except Exception as e:
            print(f"Trend analysis error: {e}")
    
    def calculate_trend(self, data):
        """Calculate trend for a data series"""
        try:
            if len(data) < 2:
                return {'direction': 'stable', 'rate': 0, 'confidence': 0}
            
            # Simple linear regression
            n = len(data)
            x_sum = sum(range(n))
            y_sum = sum(data)
            xy_sum = sum(i * data[i] for i in range(n))
            x2_sum = sum(i * i for i in range(n))
            
            slope = (n * xy_sum - x_sum * y_sum) / (n * x2_sum - x_sum * x_sum)
            
            # Determine trend direction
            if slope > 0.1:
                direction = 'increasing'
            elif slope < -0.1:
                direction = 'decreasing'
            else:
                direction = 'stable'
            
            # Calculate confidence based on data consistency
            variance = sum((data[i] - sum(data) / n) ** 2 for i in range(n)) / n
            confidence = max(0, min(100, 100 - variance))
            
            return {
                'direction': direction,
                'rate': round(slope, 3),
                'confidence': round(confidence, 1),
                'current_value': data[-1],
                'average_value': round(sum(data) / n, 1)
            }
            
        except Exception as e:
            print(f"Trend calculation error: {e}")
            return {'direction': 'stable', 'rate': 0, 'confidence': 0}
    
    def calculate_performance_score(self):
        """Calculate overall system performance score"""
        try:
            if not self.metrics_history['cpu'] or not self.metrics_history['ram']:
                return 0
            
            # Get recent averages
            cpu_avg = sum(list(self.metrics_history['cpu'])[-10:]) / 10
            ram_avg = sum(list(self.metrics_history['ram'])[-10:]) / 10
            
            # Lower usage = higher score (0-100)
            cpu_score = max(0, 100 - cpu_avg)
            ram_score = max(0, 100 - ram_avg)
            
            # Factor in FPS if available
            fps_score = 50  # Default
            if self.metrics_history['fps'] and any(fps > 0 for fps in self.metrics_history['fps']):
                fps_avg = sum(fps for fps in list(self.metrics_history['fps'])[-10:] if fps > 0)
                fps_count = sum(1 for fps in list(self.metrics_history['fps'])[-10:] if fps > 0)
                if fps_count > 0:
                    fps_avg = fps_avg / fps_count
                    fps_score = min(100, fps_avg * 0.7)  # Scale FPS to 0-100
            
            overall_score = (cpu_score + ram_score + fps_score) / 3
            return round(overall_score, 1)
            
        except Exception as e:
            print(f"Performance score calculation error: {e}")
            return 0
    
    def get_metrics_summary(self):
        """Get a summary of current metrics"""
        try:
            if not self.last_metrics:
                return {}
            
            summary = {
                'cpu_percent': self.last_metrics.get('cpu_percent', 0),
                'ram_percent': self.last_metrics.get('ram_percent', 0),
                'ram_used_gb': self.last_metrics.get('ram_used_gb', 0),
                'ram_total_gb': self.last_metrics.get('ram_total_gb', 0),
                'fps': self.last_metrics.get('fps', 0),
                'running_processes': self.last_metrics.get('running_processes', 0),
                'uptime_hours': self.last_metrics.get('uptime_hours', 0),
                'performance_score': self.calculate_performance_score()
            }
            
            return summary
            
        except Exception as e:
            print(f"Metrics summary error: {e}")
            return {}
    
    def get_historical_data(self, metric_name, minutes=5):
        """Get historical data for a specific metric"""
        try:
            if metric_name not in self.metrics_history:
                return []
            
            data = list(self.metrics_history[metric_name])
            # Return last N minutes of data
            points_per_minute = 60  # Assuming 1-second intervals
            max_points = minutes * points_per_minute
            return data[-max_points:] if len(data) > max_points else data
            
        except Exception as e:
            print(f"Historical data error: {e}")
            return []
    
    def set_alert_threshold(self, alert_type, threshold):
        """Set custom alert threshold"""
        if alert_type in self.alert_thresholds:
            self.alert_thresholds[alert_type] = threshold
            return True
        return False
    
    def get_alert_thresholds(self):
        """Get current alert thresholds"""
        return self.alert_thresholds.copy()
    
    def set_collection_interval(self, interval_ms):
        """Set metrics collection interval"""
        self.collection_interval = interval_ms
        if self.metrics_timer.isActive():
            self.metrics_timer.setInterval(interval_ms)
    
    def clear_history(self):
        """Clear metrics history"""
        for metric in self.metrics_history:
            self.metrics_history[metric].clear()
        print("📊 Metrics history cleared")
