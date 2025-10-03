import time
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtWidgets import QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt5.QtGui import QFont, QPainter, QLinearGradient, QColor

class AdvancedFPSOverlay(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_fps = 60
        self.current_source = "Initializing"
        self.current_ping = 0
        self.current_game = "None"
        self.last_fps_update = 0
        self.last_fps_value = 0
        self.last_source = ""
        
        self.setup_window()
        self.setup_ui()
        self.setup_animations()
        self.setup_real_fps_monitoring()
        self.setup_ping_monitoring()
        print("🎮 Advanced FPS Overlay created!")
        
    def setup_window(self):
        """Setup advanced window properties"""
        self.setWindowTitle("Squire Advanced FPS Overlay")
        self.setFixedSize(350, 140)  # Larger for more metrics
        
        # Advanced window flags
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool |
            Qt.X11BypassWindowManagerHint
        )
        
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        
        # Move to safe position
        self.move_to_corner()
    
    def move_to_corner(self):
        """Position window in corner with animation"""
        try:
            screen = self.screen().availableGeometry()
            x = screen.width() - self.width() - 20
            y = 20
            self.animate_move(x, y)
        except:
            self.move(100, 100)
    
    def animate_move(self, x, y):
        """Animate window movement"""
        self.animation = QPropertyAnimation(self, b"pos")
        self.animation.setDuration(500)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        self.animation.setEndValue(self.pos())
        self.animation.start()
    
    def setup_ui(self):
        """Setup advanced user interface"""
        # Create central widget with layout
        central_widget = QWidget()
        central_widget.setStyleSheet("background: transparent;")
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        # FPS Display
        self.fps_label = QLabel("🎮 FPS: --")
        self.fps_label.setAlignment(Qt.AlignCenter)
        self.fps_label.setStyleSheet(self.get_fps_style(60, "Initializing"))
        
        # Source Display
        self.source_label = QLabel("Source: --")
        self.source_label.setAlignment(Qt.AlignCenter)
        self.source_label.setStyleSheet("""
            QLabel {
                color: #cccccc;
                font-size: 12px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 5px;
                padding: 3px;
            }
        """)
        
        # Ping Display
        self.ping_label = QLabel("🏓 Ping: -- ms")
        self.ping_label.setAlignment(Qt.AlignCenter)
        self.ping_label.setStyleSheet("""
            QLabel {
                color: #00ff00;
                font-size: 12px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 5px;
                padding: 3px;
            }
        """)
        
        # Game Display
        self.game_label = QLabel("🎯 Game: None")
        self.game_label.setAlignment(Qt.AlignCenter)
        self.game_label.setStyleSheet("""
            QLabel {
                color: #ff00ff;
                font-size: 12px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 5px;
                padding: 3px;
            }
        """)
        
        # Add to layout
        layout.addWidget(self.fps_label)
        layout.addWidget(self.source_label)
        layout.addWidget(self.ping_label)
        layout.addWidget(self.game_label)
        
        central_widget.setLayout(layout)
        
        # Apply initial display
        self.update_display(60, "Initializing", 0, "None")
    
    def setup_animations(self):
        """Setup UI animations"""
        # Pulse animation for FPS changes
        self.pulse_animation = QPropertyAnimation(self.fps_label, b"styleSheet")
        self.pulse_animation.setDuration(300)
        self.pulse_animation.setEasingCurve(QEasingCurve.OutCubic)
        
        # Initialize animation state
        self._animation_ready = True
    
    def setup_real_fps_monitoring(self):
        """Setup real FPS monitoring"""
        try:
            from core.real_fps_master import RealFPSMaster
            
            self.real_fps_master = RealFPSMaster()
            
            # Connect signals
            self.real_fps_master.real_fps_updated.connect(self.store_fps_update)
            self.real_fps_master.monitoring_status_changed.connect(self.on_monitoring_status_changed)
            self.real_fps_master.game_detected.connect(self.on_game_detected)
            
            # UI update timer
            self.ui_update_timer = QTimer()
            self.ui_update_timer.timeout.connect(self.update_ui_from_stored)
            self.ui_update_timer.start(300)  # Faster updates for smoother UI
            
            self.real_fps_master.start_real_monitoring()
            print("✅ Advanced FPS monitoring integrated")
            
        except Exception as e:
            print(f"❌ Advanced FPS setup failed: {e}")
            self.setup_fallback_monitoring()
    
    def setup_ping_monitoring(self):
        """Setup ping monitoring"""
        try:
            from core.ping_monitor import PingMonitor
            
            self.ping_monitor = PingMonitor()
            self.ping_monitor.ping_updated.connect(self.on_ping_updated)
            self.ping_monitor.start_monitoring()
            
            print("✅ Ping monitoring integrated")
            
        except Exception as e:
            print(f"❌ Ping monitoring setup failed: {e}")
            self.setup_fallback_ping()
    
    def store_fps_update(self, fps, source):
        """Store FPS updates"""
        self.last_fps_value = fps
        self.last_source = source
        self.last_fps_update = time.time()
    
    def on_ping_updated(self, ping_ms):
        """Handle ping updates"""
        self.current_ping = ping_ms
    
    def update_ui_from_stored(self):
        """Update UI from stored values"""
        if self.last_fps_update > 0:
            self.update_display(self.last_fps_value, self.last_source, self.current_ping, self.current_game)
    
    def update_display(self, fps, source, ping, game):
        """Update all display elements"""
        try:
            # Update FPS with animation
            self.animate_fps_change(fps, source)
            
            # Update source
            self.source_label.setText(f"Source: {source}")
            
            # Update ping with color coding
            ping_color = self.get_ping_color(ping)
            ping_text = f"🏓 Ping: {ping} ms" if ping > 0 else "🏓 Ping: -- ms"
            self.ping_label.setText(ping_text)
            self.ping_label.setStyleSheet(f"""
                QLabel {{
                    color: {ping_color};
                    font-size: 12px;
                    font-weight: bold;
                    background: rgba(0, 0, 0, 0.7);
                    border-radius: 5px;
                    padding: 3px;
                }}
            """)
            
            # Update game
            self.game_label.setText(f"🎯 Game: {game}")
            
        except Exception as e:
            print(f"❌ Display update error: {e}")
    
    def animate_fps_change(self, fps, source):
        """Animate FPS changes"""
        try:
            color = self.get_fps_color(fps)
            icon = self.get_source_icon(source)
            
            # Update text
            self.fps_label.setText(f"{icon} FPS: {fps}")
            
            # Animate style change if animations are ready
            if hasattr(self, '_animation_ready') and self._animation_ready:
                new_style = self.get_fps_style(fps, source)
                
                self.pulse_animation.stop()
                self.pulse_animation.setStartValue(self.fps_label.styleSheet())
                self.pulse_animation.setEndValue(new_style)
                self.pulse_animation.start()
            else:
                # Fallback to direct style update
                new_style = self.get_fps_style(fps, source)
                self.fps_label.setStyleSheet(new_style)
            
        except Exception as e:
            print(f"❌ FPS animation error: {e}")
            # Fallback to direct update
            try:
                color = self.get_fps_color(fps)
                icon = self.get_source_icon(source)
                self.fps_label.setText(f"{icon} FPS: {fps}")
                new_style = self.get_fps_style(fps, source)
                self.fps_label.setStyleSheet(new_style)
            except Exception as e2:
                print(f"❌ FPS fallback error: {e2}")
    
    def get_fps_style(self, fps, source):
        """Get FPS label style with gradient"""
        color = self.get_fps_color(fps)
        border_color = self.get_border_color(source)
        
        return f"""
            QLabel {{
                color: {color};
                font-size: 18px;
                font-weight: bold;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(0, 0, 0, 0.9),
                    stop:1 rgba(30, 30, 30, 0.9));
                border: 2px solid {border_color};
                border-radius: 12px;
                padding: 10px;
                font-family: "Segoe UI", Arial, sans-serif;
            }}
        """
    
    def get_fps_color(self, fps):
        """Get color based on FPS value with smooth transitions"""
        if fps >= 90: return "#00ff00"    # Green (excellent)
        elif fps >= 60: return "#aaff00"  # Lime (very good)
        elif fps >= 45: return "#ffff00"  # Yellow (good)
        elif fps >= 30: return "#ffaa00"  # Orange (acceptable)
        else: return "#ff0000"            # Red (poor)
    
    def get_ping_color(self, ping):
        """Get color based on ping value"""
        if ping == 0: return "#cccccc"    # Gray (no data)
        elif ping < 50: return "#00ff00"  # Green (excellent)
        elif ping < 100: return "#ffff00" # Yellow (good)
        elif ping < 200: return "#ffaa00" # Orange (acceptable)
        else: return "#ff0000"            # Red (poor)
    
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
        self.fallback_timer.start(2000)
        print("🔄 Using fallback FPS monitoring")
    
    def setup_fallback_ping(self):
        """Fallback ping simulation"""
        self.fallback_ping_timer = QTimer()
        self.fallback_ping_timer.timeout.connect(self.update_fallback_ping)
        self.fallback_ping_timer.start(3000)
    
    def update_fallback_fps(self):
        """Update fallback FPS"""
        import random
        change = random.randint(-8, 8)
        new_fps = max(20, min(120, self.current_fps + change))
        self.store_fps_update(new_fps, "Simulated")
    
    def update_fallback_ping(self):
        """Update fallback ping"""
        import random
        self.current_ping = random.randint(20, 80)
    
    def on_monitoring_status_changed(self, is_active):
        """Handle monitoring status changes"""
        status = "ACTIVE" if is_active else "INACTIVE"
        status_color = "#00ff00" if is_active else "#ff0000"
        self.source_label.setStyleSheet(f"""
            QLabel {{
                color: {status_color};
                font-size: 12px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 5px;
                padding: 3px;
            }}
        """)
    
    def on_game_detected(self, game_name):
        """Handle game detection"""
        self.current_game = game_name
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
        print("🛑 Closing Advanced FPS Overlay...")
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.stop_monitoring()
        if hasattr(self, 'ping_monitor'):
            self.ping_monitor.stop_monitoring()
        if hasattr(self, 'ui_update_timer'):
            self.ui_update_timer.stop()
        if hasattr(self, 'fallback_timer'):
            self.fallback_timer.stop()
        if hasattr(self, 'fallback_ping_timer'):
            self.fallback_ping_timer.stop()
        super().closeEvent(event)
