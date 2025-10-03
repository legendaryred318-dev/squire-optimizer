import statistics
from datetime import datetime
from collections import defaultdict


class OptimizationAI:
    def __init__(self):
        self.performance_data = defaultdict(list)
        self.optimization_history = []
        self.user_preferences = {}

    def analyze_performance_patterns(self, game_name, fps_data, system_metrics):
        try:
            fps_stability = self._calculate_fps_stability(fps_data)
            bottlenecks = self._detect_performance_bottlenecks(system_metrics)
            suggestions = self._generate_ai_suggestions(game_name, fps_stability, bottlenecks)
            return {
                'fps_stability': fps_stability,
                'bottlenecks': bottlenecks,
                'suggestions': suggestions,
                'confidence': self._calculate_confidence(suggestions),
            }
        except Exception as e:
            print(f"❌ AI analysis failed: {e}")
            return {}

    def learn_from_optimization(self, game_name, optimizations_applied, performance_impact):
        try:
            learning_entry = {
                'game': game_name,
                'optimizations': optimizations_applied,
                'performance_impact': performance_impact,
                'timestamp': datetime.now().isoformat(),
            }
            self.optimization_history.append(learning_entry)
            self._update_ai_model()
            print("🤖 AI learned from optimization results")
        except Exception as e:
            print(f"❌ AI learning failed: {e}")

    def predict_optimal_settings(self, game_name, user_preferences):
        try:
            similar_profiles = self._find_similar_profiles(game_name, user_preferences)
            recommendations = self._generate_personalized_recommendations(
                game_name, user_preferences, similar_profiles
            )
            return {
                'personalized': True,
                'recommendations': recommendations,
                'similar_users_count': len(similar_profiles),
                'confidence_score': 0.85,
            }
        except Exception as e:
            print(f"❌ AI prediction failed: {e}")
            return {}

    def _calculate_fps_stability(self, fps_data):
        if len(fps_data) < 2:
            return {'stable': True, 'variance': 0, 'average_fps': fps_data[0] if fps_data else 0, 'min_fps': 0, 'max_fps': 0}
        avg_fps = statistics.mean(fps_data)
        fps_variance = statistics.variance(fps_data)
        fps_stability = fps_variance / avg_fps if avg_fps > 0 else 0
        return {
            'stable': fps_stability < 0.1,
            'variance': fps_stability,
            'average_fps': avg_fps,
            'min_fps': min(fps_data),
            'max_fps': max(fps_data),
        }

    def _detect_performance_bottlenecks(self, system_metrics):
        bottlenecks = []
        if system_metrics.get('cpu_usage', 0) > 90 and system_metrics.get('gpu_usage', 0) < 70:
            bottlenecks.append('cpu_bottleneck')
        if system_metrics.get('gpu_usage', 0) > 90 and system_metrics.get('cpu_usage', 0) < 70:
            bottlenecks.append('gpu_bottleneck')
        if system_metrics.get('memory_usage', 0) > 85:
            bottlenecks.append('memory_bottleneck')
        if system_metrics.get('disk_usage', 0) > 90:
            bottlenecks.append('storage_bottleneck')
        return bottlenecks

    def _generate_ai_suggestions(self, game_name, fps_stability, bottlenecks):
        suggestions = []
        if not fps_stability['stable']:
            suggestions.append({
                'type': 'fps_stability',
                'priority': 'high',
                'message': 'High FPS variance detected',
                'action': 'Enable frame rate smoothing and reduce background processes',
            })
        for bottleneck in bottlenecks:
            if bottleneck == 'cpu_bottleneck':
                suggestions.append({
                    'type': 'cpu_optimization',
                    'priority': 'high',
                    'message': 'CPU bottleneck detected',
                    'action': 'Reduce CPU-intensive settings (physics, NPC count, draw distance)',
                })
            elif bottleneck == 'gpu_bottleneck':
                suggestions.append({
                    'type': 'gpu_optimization',
                    'priority': 'high',
                    'message': 'GPU bottleneck detected',
                    'action': 'Lower graphics quality/resolution; disable intensive effects',
                })
        return suggestions

    def _calculate_confidence(self, suggestions):
        if not suggestions:
            return 0.5
        return min(0.95, 0.6 + 0.05 * len(suggestions))

    def _find_similar_profiles(self, game_name, user_preferences):
        return []

    def _generate_personalized_recommendations(self, game_name, user_preferences, similar_profiles):
        return [
            {'setting': 'graphics_quality', 'value': 'medium'},
            {'setting': 'fps_cap', 'value': 144},
        ]
