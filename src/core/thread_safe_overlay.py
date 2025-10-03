import time
from PyQt5.QtCore import Qt, QTimer, QObject, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QMainWindow, QLabel, QVBoxLayout, QWidget

class OverlaySignals(QObject):
    """Signals for thread-safe communication"""
    update_display_signal = pyqtSignal(int, str, int, str)  # fps, source, ping, game

class ThreadSafeFPSOverlay(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.signals = OverlaySignals()
        
        # Initialize variables in main thread
        self.current_fps = 60
        self.current_source = "Initializing"
        self.current_ping = 0
        self.current_game = "None"
        self.last_style_update = 0
        self.last_source = ""
        
        self.setup_window()
        self.setup_ui()
        self.connect_signals()
        self.setup_monitoring()
        
        print("🎮 Thread-Safe FPS Overlay created!")
        
    def setup_window(self):
        """Setup window properties"""
        self.setWindowTitle("Squire FPS Overlay")
        self.setFixedSize(320, 120)
        
        # Simple window flags - avoid complex flags that cause issues
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Move to corner
        self.move_to_corner()
    
    def move_to_corner(self):
        """Position window safely"""
        try:
            screen = self.screen().availableGeometry()
            x = screen.width() - self.width() - 20
            y = 20
            self.move(x, y)
        except:
            self.move(100, 100)
    
    def setup_ui(self):
        """Setup user interface - ALL in main thread"""
        central_widget = QWidget()
        central_widget.setStyleSheet("background: transparent;")
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(4)
        central_widget.setLayout(layout)
        
        # FPS Label
        self.fps_label = QLabel("🎮 FPS: --")
        self.fps_label.setAlignment(Qt.AlignCenter)
        self.fps_label.setMinimumHeight(35)
        
        # Source Label
        self.source_label = QLabel("Source: --")
        self.source_label.setAlignment(Qt.AlignCenter)
        self.source_label.setMinimumHeight(20)
        
        # Ping Label  
        self.ping_label = QLabel("🏓 Ping: -- ms")
        self.ping_label.setAlignment(Qt.AlignCenter)
        self.ping_label.setMinimumHeight(20)
        
        # Game Label
        self.game_label = QLabel("🎯 Game: None")
        self.game_label.setAlignment(Qt.AlignCenter)
        self.game_label.setMinimumHeight(20)
        
        # Add to layout
        layout.addWidget(self.fps_label)
        layout.addWidget(self.source_label)
        layout.addWidget(self.ping_label)
        layout.addWidget(self.game_label)
        
        # Apply initial styles
        self.apply_initial_styles()
    
    def apply_initial_styles(self):
        """Apply initial styles - called once in main thread"""
        self.fps_label.setStyleSheet("""
            QLabel {
                color: #ffff00;
                font-size: 16px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.85);
                border: 2px solid #666666;
                border-radius: 8px;
                padding: 6px;
            }
        """)
        
        self.source_label.setStyleSheet("""
            QLabel {
                color: #cccccc;
                font-size: 11px;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 4px;
                padding: 2px;
            }
        """)
        
        self.ping_label.setStyleSheet("""
            QLabel {
                color: #00ff00;
                font-size: 11px;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 4px;
                padding: 2px;
            }
        """)
        
        self.game_label.setStyleSheet("""
            QLabel {
                color: #ff00ff;
                font-size: 11px;
                background: rgba(0, 0, 0, 0.7);
                border-radius: 4px;
                padding: 2px;
            }
        """)
    
    def connect_signals(self):
        """Connect signals to slots - thread-safe communication"""
        self.signals.update_display_signal.connect(self.update_display_safe)
    
    @pyqtSlot(int, str, int, str)
    def update_display_safe(self, fps, source, ping, game):
        """Thread-safe display update - runs in main thread"""
        try:
            # Update text content
            self.fps_label.setText(f"🎮 FPS: {fps}")
            self.source_label.setText(f"Source: {source}")
            self.ping_label.setText(f"🏓 Ping: {ping} ms")
            self.game_label.setText(f"🎯 Game: {game}")
            
            # Throttle style updates to prevent repaint issues
            current_time = time.time()
            if current_time - self.last_style_update > 2.0 or source != self.last_source:
                self.update_styles(fps, source, ping)
                self.last_style_update = current_time
                self.last_source = source
                
        except Exception as e:
            print(f"❌ Safe display update error: {e}")
    
    def update_styles(self, fps, source, ping):
        """Update styles with throttling"""
        try:
            # FPS style
            fps_color = self.get_fps_color(fps)
            border_color = self.get_border_color(source)
            
            self.fps_label.setStyleSheet(f"""
                QLabel {{
                    color: {fps_color};
                    font-size: 16px;
                    font-weight: bold;
                    background: rgba(0, 0, 0, 0.85);
                    border: 2px solid {border_color};
                    border-radius: 8px;
                    padding: 6px;
                }}
            """)
            
            # Ping style
            ping_color = self.get_ping_color(ping)
            self.ping_label.setStyleSheet(f"""
                QLabel {{
                    color: {ping_color};
                    font-size: 11px;
                    background: rgba(0, 0, 0, 0.7);
                    border-radius: 4px;
                    padding: 2px;
                }}
            """)
            
        except Exception as e:
            print(f"❌ Style update error: {e}")
    
    def setup_monitoring(self):
        """Setup monitoring systems with thread-safe communication"""
        try:
            from core.real_fps_master import RealFPSMaster
            from core.ping_monitor import PingMonitor
            
            # Store updates instead of direct UI access
            self.fps_data = {'fps': 60, 'source': 'Initializing', 'timestamp': 0}
            self.ping_data = {'ping': 0, 'timestamp': 0}
            self.game_data = {'game': 'None', 'timestamp': 0}
            
            # Setup FPS monitoring
            self.real_fps_master = RealFPSMaster()
            self.real_fps_master.real_fps_updated.connect(self.store_fps_update)
            self.real_fps_master.game_detected.connect(self.store_game_update)
            
            # Setup Ping monitoring
            self.ping_monitor = PingMonitor()
            self.ping_monitor.ping_updated.connect(self.store_ping_update)
            
            # Single UI update timer
            self.ui_timer = QTimer()
            self.ui_timer.timeout.connect(self.process_stored_updates)
            self.ui_timer.start(500)  # Update UI every 500ms
            
            # Start monitoring
            self.real_fps_master.start_real_monitoring()
            self.ping_monitor.start_monitoring()
            
            print("✅ Thread-safe monitoring setup complete")
            
        except Exception as e:
            print(f"❌ Monitoring setup failed: {e}")
            self.setup_fallback()
    
    def store_fps_update(self, fps, source):
        """Store FPS update from any thread"""
        self.fps_data = {'fps': fps, 'source': source, 'timestamp': time.time()}
    
    def store_ping_update(self, ping):
        """Store ping update from any thread"""
        self.ping_data = {'ping': ping, 'timestamp': time.time()}
    
    def store_game_update(self, game):
        """Store game update from any thread"""
        self.game_data = {'game': game, 'timestamp': time.time()}
    
    def process_stored_updates(self):
        """Process stored updates in main thread"""
        try:
            # Get latest data
            fps = self.fps_data['fps']
            source = self.fps_data['source']
            ping = self.ping_data['ping']
            game = self.game_data['game']
            
            # Emit signal for thread-safe UI update
            self.signals.update_display_signal.emit(fps, source, ping, game)
            
        except Exception as e:
            print(f"❌ Process updates error: {e}")
    
    def get_fps_color(self, fps):
        """Get FPS color"""
        if fps >= 90: return "#00ff00"
        elif fps >= 60: return "#aaff00" 
        elif fps >= 45: return "#ffff00"
        elif fps >= 30: return "#ffaa00"
        else: return "#ff0000"
    
    def get_ping_color(self, ping):
        """Get ping color"""
        if ping == 0: return "#cccccc"
        elif ping < 50: return "#00ff00"
        elif ping < 100: return "#ffff00"
        elif ping < 200: return "#ffaa00"
        else: return "#ff0000"
    
    def get_border_color(self, source):
        """Get border color"""
        colors = {
            "GPU: INTEL": "#0071c5",
            "GPU: NVIDIA": "#76b900", 
            "GPU: AMD": "#ed1c24",
            "MSI Afterburner": "#8b4513",
            "RTSS": "#666666",
            "Game": "#ff00ff",
            "Simulated": "#8b4513"
        }
        return colors.get(source, "#666666")
    
    def setup_fallback(self):
        """Setup fallback monitoring"""
        self.fallback_timer = QTimer()
        self.fallback_timer.timeout.connect(self.fallback_update)
        self.fallback_timer.start(2000)
        print("🔄 Using fallback monitoring")
    
    def fallback_update(self):
        """Fallback update"""
        import random
        fps = random.randint(30, 90)
        ping = random.randint(20, 80)
        self.signals.update_display_signal.emit(fps, "Simulated", ping, "None")
    
    def mousePressEvent(self, event):
        """Window dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_start = event.globalPos() - self.frameGeometry().topLeft()
    
    def mouseMoveEvent(self, event):
        """Window dragging"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_start'):
            self.move(event.globalPos() - self.drag_start)
    
    def closeEvent(self, event):
        """Cleanup"""
        print("🛑 Closing Thread-Safe Overlay...")
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.stop_monitoring()
        if hasattr(self, 'ping_monitor'):
            self.ping_monitor.stop_monitoring()
        if hasattr(self, 'ui_timer'):
            self.ui_timer.stop()
        if hasattr(self, 'fallback_timer'):
            self.fallback_timer.stop()
        super().closeEvent(event)
