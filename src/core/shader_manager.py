import shutil
from pathlib import Path
import os


class ShaderCacheManager:
    def __init__(self):
        self.shader_locations = {
            'nvidia': Path(os.environ.get('LOCALAPPDATA', '')) / 'NVIDIA' / 'GLCache',
            'amd': Path(os.environ.get('LOCALAPPDATA', '')) / 'AMD' / 'DxCache',
            'intel': Path(os.environ.get('LOCALAPPDATA', '')) / 'Intel' / 'ShaderCache',
            'steam': Path(os.environ.get('PROGRAMFILES', '')) / 'Steam' / 'shadercache',
            'epic': Path(os.environ.get('LOCALAPPDATA', '')) / 'EpicGamesLauncher' / 'Saved' / 'ShaderCache'
        }

    def get_cache_size(self):
        """Calculate total shader cache size"""
        total_size = 0
        cache_locations = {}
        
        for vendor, path in self.shader_locations.items():
            if path.exists():
                size = sum(f.stat().st_size for f in path.rglob('*') if f.is_file())
                cache_locations[vendor] = {
                    'path': str(path),
                    'size': size,
                    'size_mb': round(size / (1024 * 1024), 2)
                }
                total_size += size
        
        return {
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'caches': cache_locations
        }

    def clear_shader_cache(self, vendor=None):
        """Clear shader caches"""
        cleared = []
        total_freed = 0
        
        targets = [vendor] if vendor else self.shader_locations.keys()
        
        for target in targets:
            if target in self.shader_locations:
                path = self.shader_locations[target]
                if path.exists():
                    try:
                        # Calculate size before deletion
                        size_before = sum(f.stat().st_size for f in path.rglob('*') if f.is_file())
                        
                        # Delete cache
                        shutil.rmtree(path)
                        path.mkdir(exist_ok=True)  # Recreate empty directory
                        
                        cleared.append(target)
                        total_freed += size_before
                        
                    except Exception as e:
                        print(f"Failed to clear {target} cache: {e}")
        
        return {
            'cleared_caches': cleared,
            'freed_space_mb': round(total_freed / (1024 * 1024), 2)
        }

    def optimize_shader_cache(self):
        """Optimize shader cache (placeholder for advanced optimization)"""
        cache_info = self.get_cache_size()
        
        # Simple optimization: clear caches over 1GB
        caches_to_clear = []
        for vendor, info in cache_info['caches'].items():
            if info['size_mb'] > 1024:  # 1GB threshold
                caches_to_clear.append(vendor)
        
        if caches_to_clear:
            # Clear selected caches and return results
            freed_total = 0
            cleared = []
            for vendor in caches_to_clear:
                result = self.clear_shader_cache(vendor)
                freed_total += result['freed_space_mb']
                cleared.extend(result['cleared_caches'])
            return {'optimized': True, 'freed_space_mb': freed_total, 'cleared_caches': cleared}
        else:
            return {'optimized': False, 'message': 'Shader caches are already optimized'}

    def get_recommendation(self):
        """Get shader cache optimization recommendation"""
        cache_info = self.get_cache_size()
        total_size = cache_info['total_size_mb']
        
        if total_size > 2048:  # 2GB
            return {
                'action': 'clear',
                'message': f'Shader cache is large ({total_size} MB). Recommend clearing.',
                'severity': 'high'
            }
        elif total_size > 1024:  # 1GB
            return {
                'action': 'consider',
                'message': f'Shader cache is moderate ({total_size} MB). Consider optimization.',
                'severity': 'medium'
            }
        else:
            return {
                'action': 'ok',
                'message': f'Shader cache size is optimal ({total_size} MB).',
                'severity': 'low'
            }
