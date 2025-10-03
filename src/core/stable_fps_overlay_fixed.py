import ctypes
from ctypes import wintypes
from PyQt5.QtCore import Qt, QTimer, QPoint
from PyQt5.QtGui import QPainter, QColor, QFont, QPen
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel

class StableFPSOverlay(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_window_properties()
        self.setup_ui()
        self.setup_real_fps_monitoring()
        
    def setup_window_properties(self):
        """Setup transparent overlay window properties"""
        # Set window properties for overlay
        self.setWindowTitle("Squire FPS Overlay")
        self.setFixedSize(300, 100)
        
        # Make window transparent and always on top
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool |
            Qt.X11BypassWindowManagerHint  # Helps with some rendering issues
        )
        
        # Set translucent background
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        
        # Set window opacity
        self.setWindowOpacity(0.9)
        
        # Move to top-right corner
        self.move_to_corner()
    
    def move_to_corner(self):
        """Move window to top-right corner"""
        screen_geometry = QApplication.primaryScreen().availableGeometry()
        x = screen_geometry.width() - self.width() - 20
        y = 20
        self.move(x, y)
    
    def setup_ui(self):
        """Setup the user interface"""
        # Create central widget
        central_widget = QLabel(self)
        central_widget.setAlignment(Qt.AlignCenter)
        central_widget.setStyleSheet("""
            QLabel {
                background: rgba(0, 0, 0, 0.8);
                border: 2px solid #8b4513;
                border-radius: 10px;
                color: white;
                font-size: 24px;
                font-weight: bold;
                font-family: "Segoe UI", Arial, sans-serif;
                padding: 10px;
            }
        """)
        
        self.setCentralWidget(central_widget)
        self.fps_label = central_widget
        self.fps_label.setText("🎮 FPS: --")
        
        # Add a subtle shadow effect using multiple labels
        self.setup_shadow_effect()
    
    def setup_shadow_effect(self):
        """Create a shadow effect using multiple layered labels"""
        # This is a simple shadow implementation
        shadow_style = """
            QLabel {
                background: rgba(0, 0, 0, 0.3);
                border: 2px solid rgba(139, 69, 19, 0.5);
                border-radius: 10px;
            }
        """
        
    def setup_real_fps_monitoring(self):
        """Setup real FPS monitoring system"""
        try:
            from core.real_fps_master import RealFPSMaster
            
            self.real_fps_master = RealFPSMaster()
            self.real_fps_master.real_fps_updated.connect(self.on_real_fps_updated)
            
            # Start monitoring
            self.real_fps_master.start_real_monitoring()
            
            print("✅ Real FPS monitoring integrated")
            
        except Exception as e:
            print(f"❌ Real FPS setup failed: {e}")
            # Fallback to simulated FPS
            self.setup_simulated_fps_monitoring()
    
    def setup_simulated_fps_monitoring(self):
        """Fallback to simulated FPS monitoring"""
        self.simulated_timer = QTimer()
        self.simulated_timer.timeout.connect(self.update_simulated_fps)
        self.simulated_timer.start(1000)  # Update every second
        self.current_fps = 60
    
    def update_simulated_fps(self):
        """Update simulated FPS value"""
        import random
        # Simulate realistic FPS variations
        variation = random.randint(-5, 5)
        new_fps = max(30, min(144, self.current_fps + variation))
        self.current_fps = new_fps
        self.fps_label.setText(f"🔄 Simulated FPS: {new_fps}")
    
    def on_real_fps_updated(self, fps, source):
        """Update display with real FPS data"""
        self.current_fps = fps
        
        # Enhanced display with source indicator
        color = self.get_fps_color(fps)
        source_icon = self.get_source_icon(source)
        
        self.fps_label.setText(f"{source_icon} {source} FPS: {fps}")
        
        # Update styling
        self.update_fps_style(color, source)
        
        # Force window update
        self.update()
    
    def get_fps_color(self, fps):
        """Get color based on FPS value"""
        if fps >= 100:
            return "#00ff00"  # Green (excellent)
        elif fps >= 60:
            return "#ffff00"  # Yellow (good)
        elif fps >= 30:
            return "#ffa500"  # Orange (acceptable)
        else:
            return "#ff0000"  # Red (poor)
    
    def get_source_icon(self, source):
        """Get icon for FPS source"""
        icons = {
            "NVIDIA": "🎮",
            "AMD": "🔥", 
            "INTEL": "💻",
            "Simulated": "🔄"
        }
        return icons.get(source, "📊")
    
    def update_fps_style(self, color, source):
        """Update FPS label style"""
        border_colors = {
            "NVIDIA": "#76b900",  # NVIDIA Green
            "AMD": "#ed1c24",     # AMD Red
            "INTEL": "#0071c5",   # Intel Blue
            "Simulated": "#8b4513" # Brown
        }
        
        border_color = border_colors.get(source, "#8b4513")
        
        style = f"""
            QLabel {{
                background: rgba(0, 0, 0, 0.8);
                border: 2px solid {border_color};
                border-radius: 10px;
                color: {color};
                font-size: 20px;
                font-weight: bold;
                font-family: "Segoe UI", Arial, sans-serif;
                padding: 10px;
            }}
        """
        self.fps_label.setStyleSheet(style)
    
    def mousePressEvent(self, event):
        """Allow window dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_start_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """Handle window dragging"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_start_position'):
            self.move(event.globalPos() - self.drag_start_position)
            event.accept()
    
    def closeEvent(self, event):
        """Cleanup when closing"""
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.stop_monitoring()
        if hasattr(self, 'simulated_timer'):
            self.simulated_timer.stop()
        super().closeEvent(event)
