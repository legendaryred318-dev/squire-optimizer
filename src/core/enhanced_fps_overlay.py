import time
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QMainWindow, QLabel

class EnhancedFPSOverlay(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_fps = 60
        self.current_source = "Initializing"
        self.last_fps_update = 0
        self.last_fps_value = 0
        self.last_source = ""
        
        self.setup_window()
        self.setup_ui()
        self.setup_real_fps_monitoring()
        print("🎮 Enhanced FPS Overlay created successfully!")
        
    def setup_window(self):
        """Setup window properties"""
        self.setWindowTitle("Squire FPS Overlay")
        self.setFixedSize(300, 80)
        
        # Window flags for overlay
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )
        
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        
        # Move to safe position
        self.move_to_corner()
    
    def move_to_corner(self):
        """Position window in corner"""
        try:
            screen = self.screen().availableGeometry()
            x = screen.width() - self.width() - 50
            y = 50
            self.move(x, y)
        except:
            self.move(100, 100)
    
    def setup_ui(self):
        """Setup the user interface"""
        self.fps_label = QLabel(self)
        self.fps_label.setGeometry(0, 0, 300, 80)
        self.fps_label.setAlignment(Qt.AlignCenter)
        self.fps_label.setText("🎮 FPS: --")
        
        # Apply initial style
        self.update_display(60, "Initializing")
    
    def setup_real_fps_monitoring(self):
        """Setup real FPS monitoring"""
        try:
            from core.real_fps_master import RealFPSMaster
            
            self.real_fps_master = RealFPSMaster()
            
            # Store FPS updates instead of direct UI updates
            self.real_fps_master.real_fps_updated.connect(self.store_fps_update)
            self.real_fps_master.monitoring_status_changed.connect(self.on_monitoring_status_changed)
            self.real_fps_master.game_detected.connect(self.on_game_detected)
            
            # Use timer to safely update UI from stored values
            self.ui_update_timer = QTimer()
            self.ui_update_timer.timeout.connect(self.update_ui_from_stored)
            self.ui_update_timer.start(500)  # Update UI every 500ms
            
            # Start monitoring
            self.real_fps_master.start_real_monitoring()
            
            print("✅ Real FPS monitoring integrated")
            
        except Exception as e:
            print(f"❌ Real FPS setup failed: {e}")
            self.setup_fallback_monitoring()
    
    def store_fps_update(self, fps, source):
        """Store FPS updates without touching UI directly"""
        self.last_fps_value = fps
        self.last_source = source
        self.last_fps_update = time.time()
        #print(f"📊 Stored FPS: {fps} from {source}")  # Debug
    
    def update_ui_from_stored(self):
        """Update UI from stored FPS values (runs in main thread)"""
        if self.last_fps_update > 0:
            self.update_display(self.last_fps_value, self.last_source)
    
    def update_display(self, fps, source):
        """Update display safely - NO INVOKEMETHOD USED"""
        try:
            self.current_fps = fps
            self.current_source = source
            
            color = self.get_fps_color(fps)
            icon = self.get_source_icon(source)
            
            # Update text immediately
            display_text = f"{icon} {source}: {fps}"
            self.fps_label.setText(display_text)
            
            # Throttle style updates to prevent performance issues
            current_time = time.time()
            if not hasattr(self, '_last_style_update'):
                self._last_style_update = 0
                
            # Update style only every 2 seconds or when source changes
            if (current_time - self._last_style_update > 2.0) or (source != getattr(self, '_last_source', '')):
                border_color = self.get_border_color(source)
                style = f"""
                    QLabel {{
                        color: {color};
                        font-size: 16px;
                        font-weight: bold;
                        background: rgba(0, 0, 0, 0.85);
                        border: 2px solid {border_color};
                        border-radius: 10px;
                        padding: 8px;
                        font-family: "Segoe UI", Arial, sans-serif;
                    }}
                """
                self.fps_label.setStyleSheet(style)
                self._last_style_update = current_time
                self._last_source = source
                
        except Exception as e:
            print(f"❌ Display update error: {e}")
    
    def get_fps_color(self, fps):
        """Get color based on FPS value"""
        if fps >= 60: return "#00ff00"  # Green (excellent)
        elif fps >= 30: return "#ffff00"  # Yellow (good)
        else: return "#ff0000"  # Red (poor)
    
    def get_source_icon(self, source):
        """Get icon for source"""
        icons = {
            "GPU: INTEL": "💻",
            "GPU: NVIDIA": "🎮", 
            "GPU: AMD": "🔥",
            "MSI Afterburner": "🔧",
            "RTSS": "📊",
            "Game": "🎯",
            "Simulated": "🔄"
        }
        return icons.get(source, "📊")
    
    def get_border_color(self, source):
        """Get border color based on source"""
        colors = {
            "GPU: INTEL": "#0071c5",   # Intel Blue
            "GPU: NVIDIA": "#76b900",  # NVIDIA Green
            "GPU: AMD": "#ed1c24",     # AMD Red
            "MSI Afterburner": "#8b4513", # Brown
            "RTSS": "#666666",         # Gray
            "Game": "#ff00ff",         # Magenta
            "Simulated": "#8b4513"     # Brown
        }
        return colors.get(source, "#666666")
    
    def setup_fallback_monitoring(self):
        """Fallback to simulated FPS"""
        self.fallback_timer = QTimer()
        self.fallback_timer.timeout.connect(self.update_fallback_fps)
        self.fallback_timer.start(2000)  # Update every 2 seconds
        self.update_display(60, "Simulated")
        print("🔄 Using fallback FPS monitoring")
    
    def update_fallback_fps(self):
        """Update fallback FPS"""
        import random
        change = random.randint(-5, 5)
        new_fps = max(20, min(120, self.current_fps + change))
        self.update_display(new_fps, "Simulated")
    
    def on_monitoring_status_changed(self, is_active):
        """Handle monitoring status changes"""
        status = "ACTIVE" if is_active else "INACTIVE"
        print(f"🔧 Monitoring {status}")
    
    def on_game_detected(self, game_name):
        """Handle game detection"""
        print(f"🎮 Game detected: {game_name}")
    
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
        if hasattr(self, 'ui_update_timer'):
            self.ui_update_timer.stop()
        super().closeEvent(event)