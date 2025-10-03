from PyQt5.QtWidgets import (QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QWidget, QSlider, QComboBox, 
                             QProgressBar, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor

class InteractiveOverlay(QMainWindow):
    profile_selected = pyqtSignal(str)  # profile_name
    optimization_requested = pyqtSignal(str)  # optimization_type
    fps_limit_changed = pyqtSignal(int)  # fps_limit
    
    def __init__(self):
        super().__init__()
        self.performance_profiles = None
        self._is_visible = False
        self.setup_ui()
        self.setup_styling()
        self.setup_animations()
        # Start hidden (persist window instance for fast toggling)
        try:
            self.hide()
        except Exception:
            pass
        print("🎮 Interactive Overlay created!")
    
    def setup_ui(self):
        """Setup interactive overlay UI"""
        self.setWindowTitle("Squire Control Panel")
        self.setFixedSize(380, 280)
        
        # Window flags for overlay
        self.setWindowFlags(
            Qt.WindowStaysOnTopHint | 
            Qt.FramelessWindowHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        central_widget = QWidget()
        central_widget.setObjectName("mainWidget")
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(10)
        
        # Header
        header_layout = QHBoxLayout()
        self.title_label = QLabel("⚔️ Squire Optimizer")
        self.title_label.setObjectName("titleLabel")
        
        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(20, 20)
        self.close_btn.clicked.connect(self.hide_overlay)
        self.close_btn.setObjectName("closeButton")
        
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.close_btn)
        
        # Performance metrics
        self.metrics_label = QLabel("System: Ready | FPS: -- | Ping: -- ms")
        self.metrics_label.setObjectName("metricsLabel")
        
        # Quick profile buttons
        self.setup_quick_buttons(main_layout)
        
        # Profile selector
        self.setup_profile_selector(main_layout)
        
        # FPS limiter
        self.setup_fps_limiter(main_layout)
        
        # Status bar
        self.setup_status_bar(main_layout)
        
        # Add all to main layout
        main_layout.addLayout(header_layout)
        main_layout.addWidget(self.metrics_label)
        main_layout.addStretch()
        
        central_widget.setLayout(main_layout)
        
        # Move to corner
        self.move_to_corner()
    
    def setup_quick_buttons(self, layout):
        """Setup quick optimization buttons"""
        quick_layout = QHBoxLayout()
        
        self.ultra_btn = self.create_profile_button("🚀 Ultra", "Ultra_Performance", "#ff6b6b")
        self.gaming_btn = self.create_profile_button("🎮 Gaming", "Balanced_Gaming", "#4ecdc4") 
        self.silent_btn = self.create_profile_button("🔇 Silent", "Silent_Mode", "#45b7d1")
        self.battery_btn = self.create_profile_button("🔋 Battery", "Battery_Saver", "#96ceb4")
        
        quick_layout.addWidget(self.ultra_btn)
        quick_layout.addWidget(self.gaming_btn)
        quick_layout.addWidget(self.silent_btn)
        quick_layout.addWidget(self.battery_btn)
        
        layout.addLayout(quick_layout)
    
    def create_profile_button(self, text, profile, color):
        """Create a profile button"""
        btn = QPushButton(text)
        btn.setFixedHeight(32)
        btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {color}, stop:1 {self.darken_color(color)});
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 6px;
                padding: 5px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {self.lighten_color(color)}, stop:1 {color});
            }}
            QPushButton:pressed {{
                background: {self.darken_color(color)};
            }}
        """)
        btn.clicked.connect(lambda: self.on_profile_selected(profile))
        return btn
    
    def setup_profile_selector(self, layout):
        """Setup profile dropdown selector"""
        profile_layout = QHBoxLayout()
        profile_layout.addWidget(QLabel("Profile:"))
        
        self.profile_combo = QComboBox()
        self.profile_combo.setFixedHeight(28)
        self.profile_combo.currentTextChanged.connect(self.on_profile_combo_changed)
        
        self.apply_btn = QPushButton("Apply")
        self.apply_btn.setFixedSize(60, 28)
        self.apply_btn.clicked.connect(self.on_apply_profile)
        
        profile_layout.addWidget(self.profile_combo)
        profile_layout.addWidget(self.apply_btn)
        layout.addLayout(profile_layout)
    
    def setup_fps_limiter(self, layout):
        """Setup FPS limiter controls"""
        fps_layout = QVBoxLayout()
        fps_layout.addWidget(QLabel("FPS Limit:"))
        
        slider_layout = QHBoxLayout()
        self.fps_slider = QSlider(Qt.Horizontal)
        self.fps_slider.setRange(30, 240)
        self.fps_slider.setValue(144)
        self.fps_slider.valueChanged.connect(self.on_fps_limit_changed)
        
        self.fps_value_label = QLabel("144")
        self.fps_value_label.setFixedWidth(30)
        
        slider_layout.addWidget(self.fps_slider)
        slider_layout.addWidget(self.fps_value_label)
        fps_layout.addLayout(slider_layout)
        
        layout.addLayout(fps_layout)
    
    def setup_status_bar(self, layout):
        """Setup status bar"""
        self.status_label = QLabel("Ready to optimize...")
        self.status_label.setObjectName("statusLabel")
        layout.addWidget(self.status_label)
    
    def setup_styling(self):
        """Setup overlay styling"""
        self.setStyleSheet("""
            #mainWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(40, 40, 60, 0.95),
                    stop:1 rgba(20, 20, 40, 0.95));
                border: 2px solid #5d5d8c;
                border-radius: 12px;
            }
            #titleLabel {
                color: #ffffff;
                font-size: 16px;
                font-weight: bold;
                background: transparent;
            }
            #metricsLabel {
                color: #aaccff;
                font-size: 11px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.3);
                border-radius: 4px;
                padding: 4px;
            }
            #statusLabel {
                color: #88ff88;
                font-size: 10px;
                background: rgba(0, 0, 0, 0.4);
                border-radius: 3px;
                padding: 3px;
            }
            QComboBox {
                background: rgba(255, 255, 255, 0.1);
                color: white;
                border: 1px solid #5d5d8c;
                border-radius: 4px;
                padding: 4px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background: rgba(40, 40, 60, 0.95);
                color: white;
                selection-background-color: #5d5d8c;
            }
            #closeButton {
                background: rgba(255, 100, 100, 0.3);
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
            }
            #closeButton:hover {
                background: rgba(255, 100, 100, 0.6);
            }
        """)
    
    def setup_animations(self):
        """Setup UI animations"""
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.update_metrics)
        self.animation_timer.start(1000)  # Update every second
    
    def set_performance_profiles(self, profiles):
        """Set the performance profiles instance"""
        self.performance_profiles = profiles
        self.update_profile_list()
    
    def update_profile_list(self):
        """Update profile dropdown list"""
        if self.performance_profiles:
            self.profile_combo.clear()
            profiles = self.performance_profiles.get_all_profiles()
            for profile_name in profiles.keys():
                self.profile_combo.addItem(profile_name)
    
    def update_metrics(self):
        """Update performance metrics display"""
        # This will be connected to real metrics later
        pass
    
    def on_profile_selected(self, profile_name):
        """Handle profile button click"""
        self.profile_selected.emit(profile_name)
        self.status_label.setText(f"Applied: {profile_name}")
        
        # Visual feedback
        self.animate_status_change("success")
    
    def on_profile_combo_changed(self, profile_name):
        """Handle profile combo box change"""
        if profile_name:
            self.status_label.setText(f"Selected: {profile_name}")
    
    def on_apply_profile(self):
        """Handle apply profile button"""
        profile_name = self.profile_combo.currentText()
        if profile_name:
            self.profile_selected.emit(profile_name)
            self.status_label.setText(f"Applied: {profile_name}")
            self.animate_status_change("success")
    
    def on_fps_limit_changed(self, value):
        """Handle FPS limit change"""
        self.fps_value_label.setText(str(value))
        self.fps_limit_changed.emit(value)
        self.status_label.setText(f"FPS limit: {value}")
    
    def animate_status_change(self, change_type):
        """Animate status change"""
        # Simple color flash animation
        original_style = self.status_label.styleSheet()
        color = "#88ff88" if change_type == "success" else "#ff8888"
        
        self.status_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 10px;
                background: rgba(0, 0, 0, 0.4);
                border-radius: 3px;
                padding: 3px;
            }}
        """)
        
        # Reset after delay
        QTimer.singleShot(1000, lambda: self.status_label.setStyleSheet(original_style))
    
    def darken_color(self, color):
        """Darken a hex color"""
        # Simple darkening for gradient effects
        return color  # Implementation details omitted for brevity
    
    def lighten_color(self, color):
        """Lighten a hex color"""  
        return color  # Implementation details omitted for brevity
    
    def move_to_corner(self):
        """Position overlay in corner"""
        try:
            screen = self.screen().availableGeometry()
            x = screen.width() - self.width() - 20
            y = 20
            self.move(x, y)
        except:
            self.move(100, 100)
    
    def mousePressEvent(self, event):
        """Enable window dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_start = event.globalPos() - self.frameGeometry().topLeft()
    
    def mouseMoveEvent(self, event):
        """Handle window dragging"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_start'):
            self.move(event.globalPos() - self.drag_start)
    
    def showEvent(self, event):
        """Handle show event"""
        self.update_profile_list()
        super().showEvent(event)

    # ===== Persistence and focus-enforced visibility control =====
    def show_overlay(self) -> bool:
        """Show the overlay with proper focus enforcement"""
        try:
            self.show()
            try:
                self.raise_()
                self.activateWindow()
                # Ensure not minimized
                self.setWindowState(self.windowState() & ~Qt.WindowMinimized)
            except Exception:
                pass
            self._is_visible = True
            print("🔓 PyQt Overlay shown and focused")
            return True
        except Exception as e:
            print(f"❌ Show overlay failed: {e}")
            self._is_visible = False
            return False

    def hide_overlay(self) -> bool:
        """Hide the overlay (keep it alive for next toggle)"""
        try:
            self.hide()
            self._is_visible = False
            print("🔒 PyQt Overlay hidden")
            return True
        except Exception as e:
            print(f"❌ Hide overlay failed: {e}")
            return False

    def toggle_overlay(self) -> bool:
        """Toggle overlay visibility"""
        try:
            if self.is_visible():
                return self.hide_overlay()
            else:
                return self.show_overlay()
        except Exception as e:
            print(f"❌ Toggle overlay failed: {e}")
            return False

    def is_visible(self) -> bool:
        """Check if overlay is currently visible"""
        try:
            return self._is_visible and self.isVisible()
        except Exception:
            return False
