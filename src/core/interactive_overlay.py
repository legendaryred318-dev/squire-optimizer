from PyQt5.QtWidgets import (QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QWidget, QSlider, QComboBox, 
                             QProgressBar, QFrame, QGroupBox, QGridLayout, 
                             QCheckBox, QScrollArea)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor

class InteractiveOverlay(QMainWindow):
    profile_selected = pyqtSignal(str)  # profile_name
    profile_changed = pyqtSignal(str)   # newly selected profile
    optimization_requested = pyqtSignal(str)  # optimization_type
    fps_limit_changed = pyqtSignal(int)  # fps_limit
    
    def __init__(self):
        super().__init__()
        # Recent optimizations tracking
        self.recent_optimizations = []
        self.max_recent_items = 5
        self.setup_ui()
        self.setup_styling()
        self.setup_timers()
        
    def setup_ui(self):
        """Setup interactive overlay with controls"""
        self.setWindowTitle("Squire Control Panel")
        self.setFixedSize(500, 350)
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Header with title and close button
        header_layout = QHBoxLayout()
        self.title_label = QLabel("⚔️ Squire Control Panel")
        self.title_label.setFont(QFont("Arial", 14, QFont.Bold))
        
        self.close_btn = QPushButton("✕")
        self.close_btn.setFixedSize(25, 25)
        self.close_btn.clicked.connect(self.close)
        
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.close_btn)
        
        # Performance metrics section
        metrics_group = QGroupBox("📊 Performance Metrics")
        metrics_layout = QGridLayout()
        
        self.cpu_label = QLabel("CPU: --%")
        self.ram_label = QLabel("RAM: --%")
        self.fps_label = QLabel("FPS: --")
        self.temp_label = QLabel("Temp: --°C")
        self.score_label = QLabel("Score: --")
        
        metrics_layout.addWidget(self.cpu_label, 0, 0)
        metrics_layout.addWidget(self.ram_label, 0, 1)
        metrics_layout.addWidget(self.fps_label, 0, 2)
        metrics_layout.addWidget(self.temp_label, 1, 0)
        metrics_layout.addWidget(self.score_label, 1, 1)
        
        metrics_group.setLayout(metrics_layout)
        
        # Performance profile selection
        profile_group = QGroupBox("🎮 Performance Profile")
        profile_layout = QHBoxLayout()
        
        self.profile_combo = QComboBox()
        self.profile_combo.addItems(["Minecraft", "Roblox", "Competitive", "Battery_Saver", "Streaming", "Content_Creation"])
        self.profile_combo.currentTextChanged.connect(self.on_profile_changed)
        
        self.apply_profile_btn = QPushButton("Apply Profile")
        self.apply_profile_btn.clicked.connect(self.apply_current_profile)
        
        profile_layout.addWidget(QLabel("Profile:"))
        profile_layout.addWidget(self.profile_combo)
        profile_layout.addWidget(self.apply_profile_btn)
        
        profile_group.setLayout(profile_layout)
        
        # Quick optimization buttons
        optimization_group = QGroupBox("🚀 Quick Optimizations")
        buttons_layout = QGridLayout()
        
        self.boost_btn = QPushButton("🚀 Boost")
        self.boost_btn.clicked.connect(lambda: self.optimization_requested.emit("boost"))
        
        self.silent_btn = QPushButton("🔇 Silent")
        self.silent_btn.clicked.connect(lambda: self.optimization_requested.emit("silent"))
        
        self.gaming_btn = QPushButton("🎮 Gaming")
        self.gaming_btn.clicked.connect(lambda: self.optimization_requested.emit("gaming"))
        
        self.streaming_btn = QPushButton("📺 Streaming")
        self.streaming_btn.clicked.connect(lambda: self.optimization_requested.emit("streaming"))
        
        buttons_layout.addWidget(self.boost_btn, 0, 0)
        buttons_layout.addWidget(self.silent_btn, 0, 1)
        buttons_layout.addWidget(self.gaming_btn, 1, 0)
        buttons_layout.addWidget(self.streaming_btn, 1, 1)
        
        optimization_group.setLayout(buttons_layout)
        
        # FPS and settings controls
        settings_group = QGroupBox("⚙️ Settings")
        settings_layout = QGridLayout()
        
        # FPS limiter
        fps_layout = QHBoxLayout()
        fps_layout.addWidget(QLabel("FPS Limit:"))
        self.fps_slider = QSlider(Qt.Horizontal)
        self.fps_slider.setRange(30, 240)
        self.fps_slider.setValue(144)
        self.fps_slider.valueChanged.connect(self.on_fps_limit_changed)
        
        self.fps_value_label = QLabel("144 FPS")
        fps_layout.addWidget(self.fps_slider)
        fps_layout.addWidget(self.fps_value_label)
        
        # Auto-optimization toggle
        self.auto_optimize_checkbox = QCheckBox("Auto-Optimize")
        self.auto_optimize_checkbox.setChecked(True)
        self.auto_optimize_checkbox.stateChanged.connect(self.on_auto_optimize_changed)
        
        # Performance monitoring toggle
        self.monitoring_checkbox = QCheckBox("Performance Monitoring")
        self.monitoring_checkbox.setChecked(True)
        self.monitoring_checkbox.stateChanged.connect(self.on_monitoring_changed)
        
        settings_layout.addLayout(fps_layout, 0, 0, 1, 2)
        settings_layout.addWidget(self.auto_optimize_checkbox, 1, 0)
        settings_layout.addWidget(self.monitoring_checkbox, 1, 1)
        settings_group.setLayout(settings_layout)
        
        # Recent Optimizations Panel
        recent_group = QGroupBox("Recent Optimizations")
        recent_group_layout = QVBoxLayout()
        self.recent_scroll = QScrollArea()
        self.recent_scroll.setWidgetResizable(True)
        self.recent_container = QWidget()
        self.recent_container_layout = QVBoxLayout(self.recent_container)
        self.recent_container_layout.setContentsMargins(8, 8, 8, 8)
        self.recent_container_layout.setSpacing(6)
        self.recent_scroll.setWidget(self.recent_container)
        recent_group_layout.addWidget(self.recent_scroll)
        recent_group.setLayout(recent_group_layout)

        # Initialize empty recent list UI
        self.update_recent_list()

        # Assemble main layout
        main_layout.addLayout(header_layout)
        main_layout.addWidget(metrics_group)
        main_layout.addWidget(profile_group)
        main_layout.addWidget(optimization_group)
        main_layout.addWidget(settings_group)
        main_layout.addWidget(recent_group)
        # Status label (bottom bar)
        self.status_label = QLabel("Ready to optimize...")
        self.status_label.setStyleSheet("color: #88ff88; font-weight: bold;")
        main_layout.addWidget(self.status_label)
        
        central_widget.setLayout(main_layout)
        
        # Make window draggable
        self.drag_position = None

    def update_recent_list(self):
        """Refresh recent optimizations scroll list"""
        # Clear layout
        while self.recent_container_layout.count():
            item = self.recent_container_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        if not self.recent_optimizations:
            self.recent_container_layout.addWidget(QLabel("No recent optimizations found."))
        self.drag_position = None
        
    def setup_styling(self):
        """Setup modern styling for the overlay"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
                color: #ffffff;
                border: 2px solid #444444;
                border-radius: 10px;
            }
            
            QGroupBox {
                font-weight: bold;
                border: 2px solid #444444;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #2a2a2a;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #ffffff;
            }
            
            QPushButton {
                background-color: #3a3a3a;
                border: 1px solid #555555;
                border-radius: 5px;
                padding: 8px;
                color: #ffffff;
                font-weight: bold;
            }
            
            QPushButton:hover {
                background-color: #4a4a4a;
                border-color: #666666;
            }
            
            QPushButton:pressed {
                background-color: #2a2a2a;
            }
            
            QComboBox {
                background-color: #3a3a3a;
                border: 1px solid #555555;
                border-radius: 5px;
                padding: 5px;
                color: #ffffff;
            }
            
            QComboBox::drop-down {
                border: none;
            }
            
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #ffffff;
                margin-right: 5px;
            }
            
            QSlider::groove:horizontal {
                border: 1px solid #555555;
                height: 8px;
                background: #3a3a3a;
                border-radius: 4px;
            }
            
            QSlider::handle:horizontal {
                background: #666666;
                border: 1px solid #888888;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }
            
            QSlider::handle:horizontal:hover {
                background: #777777;
            }
            
            QCheckBox {
                color: #ffffff;
                spacing: 5px;
            }
            
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
            
            QCheckBox::indicator:unchecked {
                border: 1px solid #555555;
                background-color: #3a3a3a;
                border-radius: 3px;
            }
            
            QCheckBox::indicator:checked {
                border: 1px solid #555555;
                background-color: #4a4a4a;
                border-radius: 3px;
            }
            
            QLabel {
                color: #ffffff;
            }
        """)
        
    def setup_timers(self):
        """Setup update timers"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_metrics_display)
        self.update_timer.start(1000)  # Update every second
        
    def mousePressEvent(self, event):
        """Handle mouse press for dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """Handle mouse move for dragging"""
        if event.buttons() == Qt.LeftButton and self.drag_position:
            self.move(event.globalPos() - self.drag_position)
            event.accept()
    
    def update_metrics_display(self, metrics=None):
        """Update the metrics display"""
        if metrics:
            self.cpu_label.setText(f"CPU: {metrics.get('cpu_percent', 0):.1f}%")
            self.ram_label.setText(f"RAM: {metrics.get('ram_percent', 0):.1f}%")
            self.fps_label.setText(f"FPS: {metrics.get('fps', 0)}")
            
            # Temperature (average of all sensors)
            temp_data = metrics.get('temperature', {})
            if temp_data and isinstance(temp_data, dict):
                avg_temp = sum(sensor.get('current', 0) for sensor in temp_data.values() if isinstance(sensor, dict)) / len(temp_data)
                self.temp_label.setText(f"Temp: {avg_temp:.1f}°C")
            else:
                self.temp_label.setText("Temp: --°C")
            
            # Performance score
            score = metrics.get('performance_score', 0)
            self.score_label.setText(f"Score: {score}")
            
            # Update status based on performance
            if score >= 80:
                self.status_label.setText("Excellent Performance")
                self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
            elif score >= 60:
                self.status_label.setText("Good Performance")
                self.status_label.setStyleSheet("color: #ffff00; font-weight: bold;")
            elif score >= 40:
                self.status_label.setText("Fair Performance")
                self.status_label.setStyleSheet("color: #ff8800; font-weight: bold;")
            else:
                self.status_label.setText("Poor Performance")
                self.status_label.setStyleSheet("color: #ff0000; font-weight: bold;")
    
    def on_profile_changed(self, profile_name):
        """Handle profile selection change"""
        try:
            self.profile_changed.emit(profile_name)
        except Exception:
            pass

    def add_recent_optimization(self, profile_name: str, optimizations: list, game_name: str = None):
        """Add an optimization entry and refresh list"""
        from datetime import datetime
        entry = {
            'timestamp': datetime.now(),
            'profile': profile_name,
            'game': game_name,
            'optimizations': list(optimizations)[:3],
            'optimization_count': len(optimizations or []),
        }
        self.recent_optimizations.insert(0, entry)
        if len(self.recent_optimizations) > self.max_recent_items:
            self.recent_optimizations = self.recent_optimizations[:self.max_recent_items]
        self.update_recent_list()

    def update_recent_list(self):
        """Refresh recent optimizations scroll list"""
        # Clear layout
        while self.recent_container_layout.count():
            item = self.recent_container_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        if not self.recent_optimizations:
            empty = QLabel("No recent optimizations")
            empty.setStyleSheet("color: #aaaaaa; font-size: 12px;")
            self.recent_container_layout.addWidget(empty)
            self.recent_container_layout.addStretch(1)
            return

        for opt in self.recent_optimizations:
            row = QWidget()
            row_layout = QVBoxLayout(row)
            row_layout.setContentsMargins(6, 4, 6, 4)
            row_layout.setSpacing(2)

            ts = opt['timestamp'].strftime('%H:%M')
            main_text = f"{ts} • {self.get_profile_display_name(opt['profile'])}"
            if opt.get('game'):
                main_text += f" • {opt['game']}"
            main_label = QLabel(main_text)
            main_label.setStyleSheet("font-weight: bold; font-size: 12px;")
            row_layout.addWidget(main_label)

            details = f"{opt['optimization_count']} optimizations"
            if opt.get('optimizations'):
                details += ": " + ", ".join(opt['optimizations'])
            details_label = QLabel(details)
            details_label.setStyleSheet("color: #87CEFA; font-size: 11px;")
            row_layout.addWidget(details_label)

            self.recent_container_layout.addWidget(row)

        self.recent_container_layout.addStretch(1)

    def get_profile_display_name(self, profile_name: str) -> str:
        mapping = {
            'high_performance': '⚡ High Perf',
            'gaming': '🎮 Gaming',
            'balanced': '⚖️ Balanced',
            'battery_saver': '🔋 Battery',
        }
        return mapping.get((profile_name or '').lower(), profile_name)

    def show_system_status(self, status_info: dict):
        """Display current system optimization status briefly"""
        try:
            plan = status_info.get('current_power_plan', 'Unknown')
            recent_count = len(status_info.get('recent_optimizations', []))
            self.status_label.setText(f"🟢 {plan} • {recent_count} recent ops")
            self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
        except Exception:
            pass

    def apply_current_profile(self):
        """Apply the currently selected profile"""
        profile_name = self.profile_combo.currentText()
        # Emit specific profile_selected signal for main integration
        try:
            self.profile_selected.emit(profile_name)
        except Exception:
            pass
        # Keep legacy optimization_requested for backwards compatibility
        try:
            self.optimization_requested.emit(f"profile_{profile_name}")
        except Exception:
            pass
        self.status_label.setText(f"Applying profile: {profile_name}")
    
    def on_fps_limit_changed(self, value):
        """Handle FPS limit change"""
        self.fps_value_label.setText(f"{value} FPS")
        self.optimization_requested.emit(f"fps_limit_{value}")
        self.status_label.setText(f"FPS limit set to: {value}")
    
    def on_auto_optimize_changed(self, state):
        """Handle auto-optimization toggle"""
        enabled = state == Qt.Checked
        self.optimization_requested.emit(f"auto_optimize_{enabled}")
        self.status_label.setText(f"Auto-optimization: {'Enabled' if enabled else 'Disabled'}")
    
    def on_monitoring_changed(self, state):
        """Handle performance monitoring toggle"""
        enabled = state == Qt.Checked
        self.optimization_requested.emit(f"monitoring_{enabled}")
        self.status_label.setText(f"Performance monitoring: {'Enabled' if enabled else 'Disabled'}")
    
    def set_profile_options(self, profiles):
        """Set available profile options"""
        self.profile_combo.clear()
        self.profile_combo.addItems(profiles)
    
    def set_current_profile(self, profile_name):
        """Set the current active profile"""
        index = self.profile_combo.findText(profile_name)
        if index >= 0:
            self.profile_combo.setCurrentIndex(index)
    
    def show_optimization_result(self, *args, **kwargs):
        """Show optimization result.
        Supports two call styles:
        1) Legacy: show_optimization_result(optimization_type: str, success: bool, message: str="")
        2) New:    show_optimization_result(success: bool, profile_name: str, optimizations: list|None=None)
        """
        try:
            # Detect new signature when first arg is bool
            if len(args) >= 2 and isinstance(args[0], bool):
                success = bool(args[0])
                profile_name = str(args[1])
                optimizations = kwargs.get('optimizations')
                game_name = kwargs.get('game_name')

                if success:
                    text = f"✅ {profile_name} profile applied successfully"
                    if optimizations:
                        text += f"  •  {len(optimizations)} optimizations"
                    self.status_label.setText(text)
                    self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
                    # Track in recent panel
                    if optimizations:
                        try:
                            self.add_recent_optimization(profile_name, optimizations, game_name)
                        except Exception:
                            pass
                else:
                    self.status_label.setText(f"❌ Failed to apply {profile_name} profile")
                    self.status_label.setStyleSheet("color: #ff0000; font-weight: bold;")
                return

            # Legacy signature fallback
            if len(args) >= 2 and isinstance(args[0], str) and isinstance(args[1], bool):
                optimization_type = args[0]
                success = bool(args[1])
                message = args[2] if len(args) >= 3 else kwargs.get('message', "")
                if success:
                    self.status_label.setText(f"✅ {optimization_type} applied successfully")
                    self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
                else:
                    self.status_label.setText(f"❌ {optimization_type} failed: {message}")
                    self.status_label.setStyleSheet("color: #ff0000; font-weight: bold;")
        except Exception:
            pass
    
    def show_alert(self, alert_type, message):
        """Show performance alert"""
        self.status_label.setText(f"⚠️ {alert_type}: {message}")
        self.status_label.setStyleSheet("color: #ff8800; font-weight: bold;")
    
    def get_current_settings(self):
        """Get current overlay settings"""
        return {
            'profile': self.profile_combo.currentText(),
            'fps_limit': self.fps_slider.value(),
            'auto_optimize': self.auto_optimize_checkbox.isChecked(),
            'monitoring': self.monitoring_checkbox.isChecked()
        }
    
    def set_settings(self, settings):
        """Set overlay settings"""
        if 'profile' in settings:
            self.set_current_profile(settings['profile'])
        if 'fps_limit' in settings:
            self.fps_slider.setValue(settings['fps_limit'])
        if 'auto_optimize' in settings:
            self.auto_optimize_checkbox.setChecked(settings['auto_optimize'])
        if 'monitoring' in settings:
            self.monitoring_checkbox.setChecked(settings['monitoring'])
    
    def minimize_to_tray(self):
        """Minimize overlay to system tray"""
        self.hide()
        # This would integrate with system tray functionality
    
    def restore_from_tray(self):
        """Restore overlay from system tray"""
        self.show()
        self.raise_()
        self.activateWindow()

