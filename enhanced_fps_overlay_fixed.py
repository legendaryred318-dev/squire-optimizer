from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QMainWindow, QLabel
from PyQt5.QtGui import QFont

class EnhancedFPSOverlay(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_fps = 60
        self.current_source = "Initializing"
        self.setup_window()
        self.setup_ui()
        self.setup_real_fps_monitoring()
        
    def setup_window(self):
        """Setup window properties"""
        self.setWindowTitle("Squire FPS Overlay - FIXED")
        self.setFixedSize(320, 100)
        
        # Window flags for overlay
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool |
            Qt.X11BypassWindowManagerHint
        )
        
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        
        # Position in top-right corner
        self.move_to_corner()
    
    def move_to_corner(self):
        """Position window in top-right corner"""
        screen = self.screen().availableGeometry()
        x = screen.width() - self.width() - 20
        y = 20
        self.move(x, y)
    
    def setup_ui(self):
        """Setup the user interface"""
        self.fps_label = QLabel(self)
        self.fps_label.setGeometry(0, 0, 320, 100)
        self.fps_label.setAlignment(Qt.AlignCenter)
        
        # Set font
        font = QFont("Segoe UI", 16, QFont.Bold)
        self.fps_label.setFont(font)
        
        self.update_display(60, "Initializing")
    
    def setup_real_fps_monitoring(self):
        """Setup real FPS monitoring"""
        try:
            from src.core.real_fps_master import RealFPSMaster
            
            self.real_fps_master = RealFPSMaster()
            
            # Connect signals - FIXED: Now with correct parameter counts
            self.real_fps_master.real_fps_updated.connect(self.on_real_fps_updated)
            self.real_fps_master.monitoring_status_changed.connect(self.on_monitoring_status_changed)
            
            # Start monitoring
            self.real_fps_master.start_real_monitoring()
            
            print("✅ Real FPS monitoring started successfully")
            
        except Exception as e:
            print(f"❌ Real FPS setup failed: {e}")
            self.setup_fallback_monitoring()
    
    def on_real_fps_updated(self, fps, source):
        """Handle real FPS updates - CORRECT: 2 parameters"""
        self.current_fps = fps
        self.current_source = source
        self.update_display(fps, source)
        print(f"📊 FPS Update: {fps} from {source}")
    
    def on_monitoring_status_changed(self, is_active):
        """Handle monitoring status changes - CORRECT: 1 parameter"""
        status = "ACTIVE" if is_active else "INACTIVE"
        print(f"🔧 Monitoring Status: {status}")
        
        if not is_active:
            # If monitoring becomes inactive, show warning
            self.fps_label.setText(f"⚠️ Monitoring Inactive\nFPS: {self.current_fps}")
    
    def update_display(self, fps, source):
        """Update the FPS display"""
        color = self.get_fps_color(fps)
        icon = self.get_source_icon(source)
        border_color = self.get_border_color(source)
        
        # Update label text
        self.fps_label.setText(f"{icon} {source}: {fps} FPS")
        
        # Update style
        style = f"""
            QLabel {{
                color: {color};
                font-size: 18px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.9);
                border: 3px solid {border_color};
                border-radius: 15px;
                padding: 15px;
                font-family: "Segoe UI", Arial, sans-serif;
            }}
        """
        self.fps_label.setStyleSheet(style)
    
    def get_fps_color(self, fps):
        """Get color based on FPS value"""
        if fps >= 100: return "#00ff00"  # Green
        elif fps >= 60: return "#ffff00"  # Yellow
        elif fps >= 30: return "#ffa500"  # Orange
        else: return "#ff0000"  # Red
    
    def get_source_icon(self, source):
        """Get icon for source"""
        icons = {
            "NVIDIA": "🎮",
            "AMD": "🔥",
            "INTEL": "💻", 
            "Simulated": "🔄",
            "Initializing": "⏳"
        }
        return icons.get(source, "📊")
    
    def get_border_color(self, source):
        """Get border color based on source"""
        colors = {
            "NVIDIA": "#76b900",  # Green
            "AMD": "#ed1c24",     # Red
            "INTEL": "#0071c5",   # Blue
            "Simulated": "#8b4513", # Brown
            "Initializing": "#666666" # Gray
        }
        return colors.get(source, "#666666")
    
    def setup_fallback_monitoring(self):
        """Fallback to simulated FPS"""
        self.fallback_timer = QTimer()
        self.fallback_timer.timeout.connect(self.update_fallback_fps)
        self.fallback_timer.start(1000)
        self.update_display(60, "Simulated")
        print("🔄 Using fallback FPS monitoring")
    
    def update_fallback_fps(self):
        """Update fallback FPS"""
        import random
        # Simulate realistic FPS changes
        change = random.randint(-8, 8)
        new_fps = max(30, min(144, self.current_fps + change))
        self.current_fps = new_fps
        self.update_display(new_fps, "Simulated")
    
    def mousePressEvent(self, event):
        """Enable window dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_start = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """Handle window dragging"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_start'):
            self.move(event.globalPos() - self.drag_start)
            event.accept()
    
    def closeEvent(self, event):
        """Cleanup on close"""
        print("🛑 Closing FPS Overlay...")
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.stop_monitoring()
        if hasattr(self, 'fallback_timer'):
            self.fallback_timer.stop()
        super().closeEvent(event)
