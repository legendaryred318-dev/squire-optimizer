import psutil
import gc
import threading
from PyQt5.QtCore import QTimer


class PerformanceOptimizer:
    def __init__(self, main_window):
        self.main_window = main_window
        self.optimization_timer = QTimer()
        self.setup_optimizations()
        
    def setup_optimizations(self):
        """Setup performance optimizations"""
        # Enable garbage collection
        gc.enable()
        
        # Reduce PyQt5 debug output
        import os
        os.environ['QT_LOGGING_RULES'] = '*.debug=false'
        
        # Periodic optimizations
        self.optimization_timer.timeout.connect(self.periodic_optimization)
        self.optimization_timer.start(30000)  # Optimize every 30 seconds
        
    def periodic_optimization(self):
        """Run periodic performance optimizations"""
        try:
            # Force garbage collection
            gc.collect()
            
            # Compact memory if available
            if hasattr(gc, 'compact'):
                try:
                    gc.compact()  # type: ignore[attr-defined]
                except Exception:
                    pass
            
            # Clear unused caches
            self.clear_unused_caches()
            
        except Exception as e:
            print(f"Optimization error: {e}")
    
    def clear_unused_caches(self):
        """Clear unused caches to free memory"""
        try:
            import sys
            if hasattr(sys, '_clear_type_cache'):
                sys._clear_type_cache()
            
            # Clear functools cache if present (Py3.9+ lru_cache uses internal cache)
            try:
                import functools
                if hasattr(functools, '_cache'):
                    functools._cache.clear()  # type: ignore[attr-defined]
            except Exception:
                pass
        except Exception:
            pass
    
    def optimize_ui_rendering(self):
        """Optimize UI rendering performance"""
        try:
            # Use native windowing where possible
            self.main_window.setAttribute(11, True)  # Qt.WA_NativeWindow
            # Enable paint-on-screen hint
            self.main_window.setAttribute(13, True)  # Qt.WA_PaintOnScreen
        except Exception:
            pass


class LazyLoader:
    """Lazy load modules to improve startup time"""
    _modules = {}
    
    @classmethod
    def load_module(cls, module_name):
        if module_name not in cls._modules:
            try:
                module = __import__(module_name)
                cls._modules[module_name] = module
            except ImportError:
                cls._modules[module_name] = None
        return cls._modules[module_name]
