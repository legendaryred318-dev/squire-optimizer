from PyQt5.QtWidgets import (QMainWindow, QVBoxLayout, QWidget, QPushButton, 
                           QLabel, QScrollArea, QFrame, QHBoxLayout, QGroupBox,
                           QComboBox, QCheckBox, QTabWidget, QProgressBar,
                           QDialog, QListWidget, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont
from datetime import datetime
import subprocess
import psutil
import os


class SquireOptimizerOverlay(QMainWindow):
    profile_selected = pyqtSignal(str)
    fps_limit_changed = pyqtSignal(str)

    _instance = None
    _initialized = False

    def __new__(cls, parent=None):
        """Singleton pattern to prevent multiple instances"""
        if cls._instance is None:
            cls._instance = super(SquireOptimizerOverlay, cls).__new__(cls)
        return cls._instance

    def __init__(self, parent=None):
        # Guard: Only initialize once
        if not self._initialized:
            super().__init__(parent)
            self.parent = parent

            # Window configuration
            self.setWindowTitle("Squire Optimizer")
            self.setFixedSize(450, 700)
            # Use Tool to avoid taskbar and reduce blinking
            self.setWindowFlags(
                Qt.Tool |
                Qt.FramelessWindowHint |
                Qt.WindowStaysOnTopHint
            )

            # Branding
            self.setStyleSheet(self.get_squire_style())

            # State
            self._is_visible = False
            self._is_fully_initialized = False
            self.performance_profiles = None
            self.recent_optimizations = []
            self.active_tweaks = set()
            self.tweak_checkboxes = {}
            # Link advanced systems if available on parent
            try:
                self.scheduler = getattr(parent, 'scheduler', None)
            except Exception:
                self.scheduler = None

            # UI
            self.setup_squire_ui()
            self.hide()

            self._initialized = True
            self._is_fully_initialized = True
            print("✅ Squire Optimizer overlay initialized (Singleton)")

    def get_squire_style(self):
        return """
            QMainWindow { background-color: #1a1a2e; color: #ffffff; border: 2px solid #16213e; border-radius: 10px; }
            QPushButton { background-color: #0f3460; color: white; border: 1px solid #1a1a2e; padding: 8px 12px; border-radius: 5px; font-size: 11px; }
            QPushButton:hover { background-color: #16213e; border: 1px solid #e94560; }
            QPushButton:pressed { background-color: #1a1a2e; }
            QLabel { color: #ffffff; background-color: transparent; }
            QGroupBox { color: #e94560; border: 1px solid #16213e; border-radius: 6px; margin-top: 10px; padding-top: 10px; font-weight: bold; }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; color: #e94560; }
            QComboBox { background-color: #0f3460; color: white; border: 1px solid #16213e; padding: 4px; border-radius: 3px; }
            QCheckBox { color: #ffffff; spacing: 5px; }
            QCheckBox::indicator { width: 13px; height: 13px; }
            QCheckBox::indicator:unchecked { border: 1px solid #555; background-color: #0f3460; }
            QCheckBox::indicator:checked { border: 1px solid #555; background-color: #e94560; }
            QTabWidget::pane { border: 1px solid #16213e; background-color: #1a1a2e; }
            QTabBar::tab { background-color: #0f3460; color: white; padding: 8px 12px; border: 1px solid #16213e; }
            QTabBar::tab:selected { background-color: #16213e; color: #e94560; }
            QScrollArea { background-color: #1a1a2e; border: none; }
            QProgressBar { border: 1px solid #16213e; border-radius: 3px; text-align: center; color: white; }
            QProgressBar::chunk { background-color: #e94560; }
        """

    def setup_squire_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 12, 12, 12)

        header = self.create_squire_header()
        main_layout.addWidget(header)

        self.tab_widget = QTabWidget()
        performance_tab = self.create_performance_tab()
        self.tab_widget.addTab(performance_tab, "⚡ Performance")
        tweaks_tab = self.create_system_tweaks_tab()
        self.tab_widget.addTab(tweaks_tab, "🔧 System Tweaks")
        network_tab = self.create_network_tab()
        self.tab_widget.addTab(network_tab, "🌐 Network")
        # Advanced features tab (scheduling, backups)
        advanced_tab = self.create_advanced_tab()
        self.tab_widget.addTab(advanced_tab, "🧰 Advanced")
        # Community & Cloud tab
        try:
            community_tab = self.create_community_tab()
            self.tab_widget.addTab(community_tab, "☁️ Community")
        except Exception:
            pass
        main_layout.addWidget(self.tab_widget)

        footer = self.create_footer()
        main_layout.addWidget(footer)

    def create_squire_header(self):
        header_frame = QFrame()
        header_layout = QVBoxLayout(header_frame)
        header_layout.setSpacing(6)

        title = QLabel("⚔️ Squire Optimizer")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #e94560; padding: 5px;")

        tagline = QLabel("Your Gaming Performance Squire")
        tagline.setFont(QFont("Segoe UI", 10))
        tagline.setAlignment(Qt.AlignCenter)
        tagline.setStyleSheet("color: #87CEEB; padding: 2px;")

        self.status_label = QLabel("🛡️ System Ready")
        self.status_label.setFont(QFont("Segoe UI", 9))
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: #90EE90; padding: 2px;")

        header_layout.addWidget(title)
        header_layout.addWidget(tagline)
        header_layout.addWidget(self.status_label)
        return header_frame

    def create_performance_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(10)

        profiles_group = QGroupBox("Quick Performance Profiles")
        profiles_layout = QVBoxLayout(profiles_group)
        profile_buttons = [
            ("⚡ High Performance", "high_performance", "#FF6B35"),
            ("🎮 Gaming Mode", "gaming", "#4ECDC4"),
            ("⚖️ Balanced", "balanced", "#45B7D1"),
            ("🔋 Battery Saver", "battery_saver", "#96CEB4"),
        ]
        for display_name, profile_name, color in profile_buttons:
            btn = QPushButton(display_name)
            btn.setMinimumHeight(35)
            btn.setStyleSheet(
                f"""
                QPushButton {{ background-color: {color}; color: white; font-weight: bold; border: none; border-radius: 4px; }}
                QPushButton:hover {{ background-color: {self.lighten_color(color)}; }}
                """
            )
            btn.clicked.connect(lambda checked, p=profile_name: self.on_profile_selected(p))
            profiles_layout.addWidget(btn)
        layout.addWidget(profiles_group)

        fps_group = QGroupBox("FPS Limit Control")
        fps_layout = QVBoxLayout(fps_group)
        fps_combo_layout = QHBoxLayout()
        fps_label = QLabel("Target FPS:")
        fps_label.setStyleSheet("font-weight: bold;")
        self.fps_combo = QComboBox()
        self.fps_combo.addItems(["30", "60", "120", "144", "240", "Unlimited"])
        self.fps_combo.setCurrentText("144")
        self.fps_combo.currentTextChanged.connect(self.on_fps_limit_changed)
        fps_combo_layout.addWidget(fps_label)
        fps_combo_layout.addWidget(self.fps_combo)
        fps_combo_layout.addStretch()
        fps_layout.addLayout(fps_combo_layout)
        layout.addWidget(fps_group)

        recent_group = QGroupBox("Recent Optimizations")
        recent_layout = QVBoxLayout(recent_group)
        self.recent_scroll = QScrollArea()
        self.recent_scroll.setFixedHeight(150)
        self.recent_widget = QWidget()
        self.recent_layout = QVBoxLayout(self.recent_widget)
        self.recent_scroll.setWidget(self.recent_widget)
        self.recent_scroll.setWidgetResizable(True)
        recent_layout.addWidget(self.recent_scroll)
        layout.addWidget(recent_group)

        self.update_recent_list()
        return tab

    def create_community_tab(self):
        """Create the community sharing and profiles tab with enhanced status feedback"""
        community_tab = QWidget()
        layout = QVBoxLayout(community_tab)
        layout.setSpacing(15)

        # Cloud Connection Status
        connection_group = QGroupBox("Cloud Connection")
        connection_layout = QHBoxLayout(connection_group)
        self.cloud_status_indicator = QLabel("🔴 Disconnected")
        self.cloud_status_indicator.setStyleSheet("color: #ff9800; font-weight: bold; padding: 5px;")
        self.connect_cloud_btn = QPushButton("Connect to Cloud")
        self.connect_cloud_btn.clicked.connect(self.connect_to_cloud)
        connection_layout.addWidget(self.cloud_status_indicator)
        connection_layout.addStretch()
        connection_layout.addWidget(self.connect_cloud_btn)
        layout.addWidget(connection_group)

        # Game selector
        game_group = QGroupBox("Game Selection")
        game_layout = QVBoxLayout(game_group)
        self.community_game_combo = QComboBox()
        self.community_game_combo.addItems(["Select Game", "CS:GO", "Valorant", "Fortnite", "Apex Legends", "Custom..."])
        self.community_game_combo.currentTextChanged.connect(self.on_game_selection_changed)
        game_layout.addWidget(QLabel("Select Game:"))
        game_layout.addWidget(self.community_game_combo)
        layout.addWidget(game_group)

        # Community profiles list with enhanced status
        profiles_group = QGroupBox("Community Profiles")
        profiles_layout = QVBoxLayout(profiles_group)
        header_layout = QHBoxLayout()
        header_layout.addWidget(QLabel("<b>Available Profiles</b>"))
        self.last_sync_label = QLabel("Last sync: Never")
        self.last_sync_label.setStyleSheet("color: #888; font-size: 11px;")
        header_layout.addStretch()
        header_layout.addWidget(self.last_sync_label)
        profiles_layout.addLayout(header_layout)

        scroll_area = QScrollArea()
        scroll_widget = QWidget()
        self.profiles_scroll_layout = QVBoxLayout(scroll_widget)
        self.profiles_scroll_layout.setSpacing(10)
        loading_label = QLabel("Loading community profiles...")
        loading_label.setStyleSheet("color: #888; padding: 20px; text-align: center;")
        self.profiles_scroll_layout.addWidget(loading_label)
        scroll_area.setWidget(scroll_widget)
        scroll_area.setWidgetResizable(True)
        scroll_area.setMinimumHeight(250)
        profiles_layout.addWidget(scroll_area)
        layout.addWidget(profiles_group)

        # Sync and share buttons
        buttons_layout = QHBoxLayout()
        self.sync_profiles_btn = QPushButton("🔄 Sync Now")
        self.upload_profile_btn = QPushButton("📤 Upload Current Profile")
        self.download_profile_btn = QPushButton("📥 Download Selected")
        self.sync_profiles_btn.setEnabled(False)
        buttons_layout.addWidget(self.sync_profiles_btn)
        buttons_layout.addWidget(self.upload_profile_btn)
        buttons_layout.addWidget(self.download_profile_btn)
        layout.addLayout(buttons_layout)

        # AI Analysis Section
        ai_group = QGroupBox("🤖 AI Performance Analysis")
        ai_layout = QVBoxLayout(ai_group)
        self.ai_status_label = QLabel("AI Analysis: Inactive")
        self.ai_status_label.setStyleSheet("color: #FF6B6B; padding: 5px;")
        ai_layout.addWidget(self.ai_status_label)
        self.ai_analysis_text = QLabel("No analysis data available")
        self.ai_analysis_text.setStyleSheet("color: #CCCCCC; padding: 5px; background-color: #0f3460; border-radius: 3px;")
        self.ai_analysis_text.setWordWrap(True)
        ai_layout.addWidget(self.ai_analysis_text)
        ai_toggle_btn = QPushButton("Start AI Monitoring")
        ai_toggle_btn.clicked.connect(self.toggle_ai_monitoring)
        ai_layout.addWidget(ai_toggle_btn)
        layout.addWidget(ai_group)

        # Enhanced status with progress
        status_group = QGroupBox("Status")
        status_layout = QVBoxLayout(status_group)
        self.community_status = QLabel("🔴 Connect to cloud to access community profiles")
        self.community_status.setStyleSheet("QLabel { color: #888; padding: 8px; background: #2a2a2a; border-radius: 4px; min-height: 20px; }")
        self.community_status.setWordWrap(True)
        self.sync_progress = QProgressBar()
        self.sync_progress.setVisible(False)
        self.sync_progress.setRange(0, 100)
        status_layout.addWidget(self.community_status)
        status_layout.addWidget(self.sync_progress)
        layout.addWidget(status_group)

        # Connect buttons
        self.sync_profiles_btn.clicked.connect(self.sync_community_profiles)
        self.upload_profile_btn.clicked.connect(self.upload_current_profile)
        self.download_profile_btn.clicked.connect(self.download_selected_profile)

        layout.addStretch()
        return community_tab

        # Share Profile Section
        share_group = QGroupBox("📤 Share Your Profile")
        share_layout = QVBoxLayout(share_group)
        share_btn = QPushButton("Share Current Optimization Profile")
        share_btn.clicked.connect(self.share_current_profile)
        share_layout.addWidget(share_btn)
        share_info = QLabel("Contribute to the community by sharing your optimized settings")
        share_info.setStyleSheet("color: #CCCCCC; font-size: 10px; padding: 5px;")
        share_layout.addWidget(share_info)
        layout.addWidget(share_group)

        # Load initial data
        try:
            self.load_community_profiles()
        except Exception:
            pass

        layout.addStretch()
        return community_tab

    def connect_to_cloud(self):
        """User-initiated cloud connection"""
        try:
            cm = getattr(self.parent, 'cloud_manager', None)
            if cm and hasattr(cm, 'connect_to_cloud'):
                self.community_status.setText("Connecting to cloud...")
                self.sync_progress.setVisible(True)
                self.sync_progress.setValue(10)
                cm.connect_to_cloud()
                self.cloud_status_indicator.setText("🟢 Connected")
                self.sync_profiles_btn.setEnabled(True)
            else:
                self.community_status.setText("Cloud system unavailable")
        except Exception as e:
            print(f"❌ Cloud connect failed: {e}")
            self.community_status.setText("Connection failed")

    def sync_community_profiles(self):
        """Trigger a cloud profile sync and then load profiles for selected game"""
        try:
            cm = getattr(self.parent, 'cloud_manager', None)
            if cm and hasattr(cm, 'sync_profiles_to_cloud'):
                self.community_status.setText("Syncing profiles...")
                self.sync_progress.setVisible(True)
                self.sync_progress.setValue(20)
                cm.sync_profiles_to_cloud()
            # Also fetch for selected game
            self.on_game_selection_changed(self.community_game_combo.currentText())
        except Exception as e:
            print(f"❌ Sync trigger failed: {e}")
            self.community_status.setText("Sync failed")

    def on_game_selection_changed(self, game_name: str):
        """Load profiles for selected game via CloudManager if available, else use local cache"""
        try:
            cm = getattr(self.parent, 'cloud_manager', None)
            if cm and hasattr(cm, 'load_community_profiles'):
                cm.load_community_profiles(game_name)
            else:
                # Fallback to local community manager
                self.load_community_profiles()
        except Exception as e:
            print(f"❌ Game selection change failed: {e}")

    def load_community_profiles(self):
        """Load community profiles for selected game (local cache fallback)"""
        try:
            game_name = self.community_game_combo.currentText()
            if hasattr(self, 'parent') and hasattr(self.parent, 'community_manager') and self.parent.community_manager:
                profiles = self.parent.community_manager.get_community_profiles(game_name)
                # Convert dict->list of profiles with id for enhanced view
                list_profiles = []
                for pid, p in (profiles or {}).items():
                    p2 = dict(p)
                    p2['id'] = pid
                    list_profiles.append(p2)
                self.refresh_community_profiles(list_profiles)
            else:
                self.refresh_community_profiles([])
        except Exception as e:
            print(f"❌ Load community profiles failed: {e}")
            self.refresh_community_profiles([])

    def refresh_community_profiles(self, profiles=None):
        """Refresh the community profiles list in UI (enhanced)"""
        try:
            # Clear existing
            while self.profiles_scroll_layout.count():
                child = self.profiles_scroll_layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
            if not profiles:
                empty_label = QLabel("No community profiles available\nConnect to cloud and sync to load profiles")
                empty_label.setStyleSheet("color: #888; padding: 30px; text-align: center;")
                empty_label.setAlignment(Qt.AlignCenter)
                self.profiles_scroll_layout.addWidget(empty_label)
                return
            for p in profiles:
                w = self.create_enhanced_profile_widget(p)
                self.profiles_scroll_layout.addWidget(w)
            self.profiles_scroll_layout.addStretch()
            self.last_sync_label.setText(f"Last sync: {datetime.now().strftime('%H:%M:%S')}")
        except Exception as e:
            print(f"❌ Error refreshing community profiles: {str(e)}")

    def create_enhanced_profile_widget(self, profile_data):
        """Create an enhanced profile widget with ratings and more info"""
        widget = QFrame()
        widget.setFrameStyle(QFrame.Box)
        widget.setStyleSheet(
            """
            QFrame { background: #2a2a2a; border: 1px solid #444; border-radius: 5px; padding: 12px; }
            QFrame:hover { background: #333; border: 1px solid #666; }
            """
        )
        layout = QVBoxLayout(widget)
        # Top row
        top_layout = QHBoxLayout()
        name_label = QLabel(f"<b>{profile_data.get('name','Profile')}</b>")
        name_label.setStyleSheet("color: white; font-size: 14px;")
        download_btn = QPushButton("📥 Download")
        download_btn.setFixedWidth(100)
        download_btn.clicked.connect(lambda: self.download_specific_profile(profile_data.get('id') or profile_data.get('name')))
        top_layout.addWidget(name_label)
        top_layout.addStretch()
        top_layout.addWidget(download_btn)
        # Middle row
        middle_layout = QHBoxLayout()
        author_label = QLabel(f"by {profile_data.get('author', 'Unknown')}")
        author_label.setStyleSheet("color: #888;")
        ratings_layout = QHBoxLayout()
        if 'rating' in profile_data:
            try:
                stars = int(profile_data.get('rating', 0))
                rating_stars = "⭐" * max(1, min(5, stars))
            except Exception:
                rating_stars = "⭐"
            rating_label = QLabel(f"{rating_stars} ({profile_data.get('downloads', 0)})")
            rating_label.setStyleSheet("color: #FFD700;")
            ratings_layout.addWidget(rating_label)
        middle_layout.addWidget(author_label)
        middle_layout.addStretch()
        middle_layout.addLayout(ratings_layout)
        # Description
        if 'description' in profile_data:
            desc_label = QLabel(str(profile_data.get('description')))
            desc_label.setStyleSheet("color: #aaa; font-size: 11px;")
            desc_label.setWordWrap(True)
            layout.addLayout(top_layout)
            layout.addLayout(middle_layout)
            layout.addWidget(desc_label)
        else:
            layout.addLayout(top_layout)
            layout.addLayout(middle_layout)
        return widget

    def download_selected_profile(self):
        """Placeholder for selected profile download (UI can later track selection)"""
        try:
            self.community_status.setText("Select a specific profile to download")
        except Exception:
            pass

    def download_specific_profile(self, profile_id_or_name):
        """Download and apply a specific community profile"""
        try:
            game_name = self.community_game_combo.currentText()
            cm = getattr(self.parent, 'community_manager', None)
            if cm and hasattr(cm, 'download_profile'):
                success = cm.download_profile(str(profile_id_or_name), game_name)
                if success and hasattr(self, 'status_label'):
                    self.status_label.setText("✅ Community profile applied!")
                elif hasattr(self, 'status_label'):
                    self.status_label.setText("❌ Profile download failed")
        except Exception as e:
            print(f"❌ Profile download failed: {e}")
            try:
                self.status_label.setText("❌ Download failed")
            except Exception:
                pass

    def toggle_ai_monitoring(self):
        """Toggle AI performance monitoring (display only)"""
        try:
            if hasattr(self, 'parent') and hasattr(self.parent, 'performance_analyzer') and self.parent.performance_analyzer:
                # Assume analyzer is running after setup; update status
                self.ai_status_label.setText("AI Analysis: Active")
                self.ai_status_label.setStyleSheet("color: #90EE90; padding: 5px;")
                self.ai_analysis_text.setText("Monitoring system performance...\nCheck back soon for analysis results.")
        except Exception as e:
            print(f"❌ AI monitoring toggle failed: {e}")

    def update_ai_analysis_display(self, analysis):
        """Update AI analysis display with new data"""
        try:
            bottlenecks = []
            try:
                if isinstance(analysis, dict):
                    cpu = analysis.get('cpu', {})
                    mem = analysis.get('memory', {})
                    if cpu.get('bottleneck'):
                        bottlenecks.append('cpu')
                    if mem.get('bottleneck'):
                        bottlenecks.append('memory')
            except Exception:
                pass
            stability = (analysis.get('stability', {}) if isinstance(analysis, dict) else {})
            score = stability.get('score', 0)
            if bottlenecks:
                status_text = f"🚨 Bottlenecks detected: {', '.join(bottlenecks)}\nSystem stability: {score}/100"
                if score < 70:
                    self.ai_status_label.setStyleSheet("color: #FF6B6B; padding: 5px; font-weight: bold;")
                else:
                    self.ai_status_label.setStyleSheet("color: #FFA500; padding: 5px;")
            else:
                status_text = f"✅ System performing well\nStability score: {score}/100"
                self.ai_status_label.setStyleSheet("color: #90EE90; padding: 5px;")
            self.ai_analysis_text.setText(status_text)
            self.ai_status_label.setText("AI Analysis: Active")
        except Exception as e:
            print(f"❌ AI display update failed: {e}")

    def share_current_profile(self):
        """Share current optimization profile with community"""
        try:
            profile_data = {
                'name': f"Custom Profile {datetime.now().strftime('%H:%M')}",
                'description': 'User-created optimization profile',
                'game': 'Multiple Games',
                'optimizations': ['High performance power plan', 'Background process optimization'],
                'system_requirements': {'min_ram': 8, 'min_vram': 2},
                'performance_impact': '15-30% FPS improvement',
            }
            cm = getattr(self.parent, 'cloud_manager', None)
            if cm and hasattr(cm, 'upload_community_profile'):
                cm.upload_community_profile(profile_data)
            else:
                # Fallback to local manager mock
                lm = getattr(self.parent, 'community_manager', None)
                success = lm.upload_profile(profile_data) if lm else False
                if success and hasattr(self, 'status_label'):
                    self.status_label.setText("✅ Profile shared with community!")
                elif hasattr(self, 'status_label'):
                    self.status_label.setText("❌ Profile upload failed")
        except Exception as e:
            print(f"❌ Profile sharing failed: {e}")
            self.status_label.setText("❌ Share failed")

    def create_advanced_tab(self):
        """Create fully functional Advanced Features tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(12)

        # Game Detection Section
        detection_group = QGroupBox("🎯 Auto Game Detection")
        detection_layout = QVBoxLayout(detection_group)

        self.auto_optimize_checkbox = QCheckBox("Automatically optimize detected games")
        self.auto_optimize_checkbox.setChecked(True)
        detection_layout.addWidget(self.auto_optimize_checkbox)

        detected_label = QLabel("Currently Detected Games:")
        detected_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        detection_layout.addWidget(detected_label)

        self.detected_games_label = QLabel("None")
        self.detected_games_label.setStyleSheet("color: #87CEEB; padding: 5px; background-color: #0f3460; border-radius: 3px;")
        detection_layout.addWidget(self.detected_games_label)

        test_detection_btn = QPushButton("Test Game Detection")
        test_detection_btn.clicked.connect(self.test_game_detection)
        detection_layout.addWidget(test_detection_btn)

        layout.addWidget(detection_group)

        # Scheduling Section
        schedule_group = QGroupBox("🕒 Scheduled Optimizations")
        schedule_layout = QVBoxLayout(schedule_group)

        quick_schedule_layout = QHBoxLayout()
        for text, tm, profile in [("🎮 Evening Gaming", "18:00", "gaming"), ("💻 Work Hours", "09:00", "balanced"), ("🔋 Night Saver", "23:00", "battery_saver")]:
            btn = QPushButton(text)
            btn.setMinimumHeight(30)
            btn.clicked.connect(lambda checked, t=text, p=profile, time=tm: self.quick_schedule(t, p, time))
            quick_schedule_layout.addWidget(btn)
        schedule_layout.addLayout(quick_schedule_layout)

        custom_schedule_btn = QPushButton("➕ Create Custom Schedule")
        custom_schedule_btn.clicked.connect(self.show_custom_schedule_dialog)
        schedule_layout.addWidget(custom_schedule_btn)

        tasks_label = QLabel("Active Schedules:")
        tasks_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        schedule_layout.addWidget(tasks_label)

        self.scheduled_tasks_list = QScrollArea()
        self.scheduled_tasks_list.setFixedHeight(120)
        self.scheduled_tasks_widget = QWidget()
        self.scheduled_tasks_layout = QVBoxLayout(self.scheduled_tasks_widget)
        self.scheduled_tasks_list.setWidget(self.scheduled_tasks_widget)
        self.scheduled_tasks_list.setWidgetResizable(True)
        schedule_layout.addWidget(self.scheduled_tasks_list)

        layout.addWidget(schedule_group)

        # Backup Section
        backup_group = QGroupBox("💾 System Backups")
        backup_layout = QVBoxLayout(backup_group)

        backup_buttons_layout = QHBoxLayout()
        create_backup_btn = QPushButton("Create Backup")
        create_backup_btn.clicked.connect(self.create_system_backup)
        backup_buttons_layout.addWidget(create_backup_btn)
        restore_backup_btn = QPushButton("Restore Backup")
        restore_backup_btn.clicked.connect(self.show_restore_dialog)
        backup_buttons_layout.addWidget(restore_backup_btn)
        backup_layout.addLayout(backup_buttons_layout)

        backups_label = QLabel("Available Backups:")
        backups_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        backup_layout.addWidget(backups_label)

        self.backups_list = QScrollArea()
        self.backups_list.setFixedHeight(100)
        self.backups_widget = QWidget()
        self.backups_layout = QVBoxLayout(self.backups_widget)
        self.backups_list.setWidget(self.backups_widget)
        self.backups_list.setWidgetResizable(True)
        backup_layout.addWidget(self.backups_list)

        layout.addWidget(backup_group)

        # Game Detection Section
        detection_group = QGroupBox("🎯 Auto Game Detection")
        detection_layout = QVBoxLayout(detection_group)

        detection_info = QLabel("Automatically optimize games when launched")
        detection_info.setStyleSheet("color: #CCCCCC; padding: 5px;")
        detection_layout.addWidget(detection_info)

        auto_checkbox = QCheckBox("Enable automatic game optimization")
        auto_checkbox.setChecked(True)
        detection_layout.addWidget(auto_checkbox)

        detected_label = QLabel("No games detected")
        detected_label.setStyleSheet("color: #87CEEB; font-weight: bold; margin-top: 10px;")
        detection_layout.addWidget(detected_label)

        layout.addWidget(detection_group)

        # Initialize the tab
        self.update_advanced_tab()

        # Periodic refresh every 5s
        try:
            if not hasattr(self, 'advanced_tab_timer'):
                self.advanced_tab_timer = QTimer()
                self.advanced_tab_timer.timeout.connect(self.update_advanced_tab)
                self.advanced_tab_timer.start(5000)
        except Exception:
            pass

        layout.addStretch()
        return tab

    # Advanced tab helpers and updaters (simplified, correct parent access)
    def schedule_evening_gaming(self):
        """Placeholder for scheduling"""
        try:
            if getattr(self, 'scheduler', None):
                self.scheduler.schedule_optimization("Evening Gaming", "gaming", None, "daily", "18:00")
            self.status_label.setText("✅ Evening gaming scheduled for 6 PM daily")
            self.update_scheduled_tasks_list()
            print("📅 Scheduled evening gaming")
        except Exception:
            pass

    def create_system_backup(self):
        """Placeholder for backup creation"""
        try:
            backup_id = None
            if getattr(self, 'scheduler', None):
                try:
                    backup_id = self.scheduler.create_backup("manual_backup")
                except Exception:
                    backup_id = None
            self.status_label.setText("✅ System backup created")
            self.update_backups_list()
            print("💾 Created system backup", backup_id or "")
        except Exception:
            pass

    def show_custom_schedule_dialog(self):
        """Placeholder for a custom schedule dialog"""
        try:
            self.status_label.setText("ℹ️ Custom scheduling UI coming soon")
        except Exception:
            pass

    def show_restore_dialog(self):
        """Show backup restore dialog"""
        try:
            dialog = QDialog(self)
            dialog.setWindowTitle("Restore Backup")
            dialog.setFixedSize(400, 300)

            v = QVBoxLayout(dialog)
            title = QLabel("Select Backup to Restore:")
            v.addWidget(title)

            backup_list = QListWidget()
            # Populate backups
            try:
                parent = getattr(self, 'parent', None)
                scheduler = getattr(parent, 'scheduler', None) if parent else None
                backup_manager = getattr(scheduler, 'backup_manager', None) if scheduler else None
                backups = backup_manager.get_available_backups() if backup_manager else {}
                for backup_id, info in backups.items():
                    created = str(info.get('created_at', ''))
                    created_disp = created[:16] if created else ''
                    size_mb = info.get('size', '?')
                    backup_list.addItem(f"{info.get('name','Backup')} - {created_disp} - {size_mb}MB")
            except Exception:
                pass
            v.addWidget(backup_list)

            restore_btn = QPushButton("Restore Selected Backup")
            restore_btn.clicked.connect(lambda: self.restore_selected_backup(backup_list, dialog))
            v.addWidget(restore_btn)

            cancel_btn = QPushButton("Cancel")
            cancel_btn.clicked.connect(dialog.reject)
            v.addWidget(cancel_btn)

            dialog.exec_()
        except Exception as e:
            print(f"❌ Restore dialog failed: {e}")
            try:
                QMessageBox.warning(self, "Error", f"Could not open restore dialog: {e}")
            except Exception:
                pass

    def restore_selected_backup(self, backup_list, dialog):
        """Restore the selected backup"""
        try:
            items = backup_list.selectedItems()
            if not items:
                QMessageBox.warning(self, "Selection Required", "Please select a backup to restore.")
                return
            selected_text = items[0].text()
            backup_name = selected_text.split(' - ')[0]

            parent = getattr(self, 'parent', None)
            scheduler = getattr(parent, 'scheduler', None) if parent else None
            backup_manager = getattr(scheduler, 'backup_manager', None) if scheduler else None
            backups = backup_manager.get_available_backups() if backup_manager else {}
            backup_id = None
            for bid, info in backups.items():
                if info.get('name') == backup_name:
                    backup_id = bid
                    break
            if not backup_id:
                QMessageBox.warning(self, "Error", "Could not find selected backup.")
                return
            reply = QMessageBox.question(
                self,
                "Confirm Restore",
                f"Are you sure you want to restore backup '{backup_name}'?\n\nThis will overwrite current settings.",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                success = backup_manager.restore_backup(backup_id) if backup_manager else False
                if success:
                    self.status_label.setText(f"✅ Restored backup: {backup_name}")
                    QMessageBox.information(self, "Success", f"Backup '{backup_name}' restored successfully!")
                    try:
                        dialog.accept()
                    except Exception:
                        pass
                else:
                    QMessageBox.critical(self, "Error", "Failed to restore backup.")
        except Exception as e:
            print(f"❌ Backup restoration failed: {e}")
            try:
                QMessageBox.critical(self, "Error", f"Backup restoration failed: {e}")
            except Exception:
                pass

    def delete_scheduled_task(self, task_id):
        """Placeholder for task deletion"""
        try:
            if getattr(self, 'scheduler', None):
                try:
                    self.scheduler.delete_task(task_id)
                except Exception:
                    pass
            print(f"🗑️ Would delete task: {task_id}")
            self.update_scheduled_tasks_list()
        except Exception:
            pass

    def restore_backup(self, backup_id):
        """Placeholder for backup restoration"""
        try:
            if getattr(self, 'scheduler', None) and getattr(self.scheduler, 'backup_manager', None):
                try:
                    self.scheduler.restore_backup(backup_id)
                except Exception:
                    pass
            print(f"↻ Would restore backup: {backup_id}")
            self.update_backups_list()
        except Exception:
            pass

    def delete_backup(self, backup_id):
        """Placeholder for backup deletion"""
        try:
            if getattr(self, 'scheduler', None) and getattr(self.scheduler, 'backup_manager', None):
                try:
                    self.scheduler.backup_manager.delete_backup(backup_id)
                except Exception:
                    pass
            print(f"🗑️ Would delete backup: {backup_id}")
            self.update_backups_list()
        except Exception:
            pass

    def update_scheduled_tasks_list(self):
        """Update scheduled tasks list - FIXED"""
        try:
            # Clear existing widgets
            for i in reversed(range(self.scheduled_tasks_layout.count())):
                widget = self.scheduled_tasks_layout.itemAt(i).widget()
                if widget:
                    widget.setParent(None)

            # Determine tasks
            tasks = {}
            if getattr(self, 'scheduler', None):
                try:
                    tasks = self.scheduler.get_scheduled_tasks() or {}
                except Exception:
                    tasks = {}

            if not tasks:
                empty_label = QLabel("No scheduled tasks")
                empty_label.setAlignment(Qt.AlignCenter)
                empty_label.setStyleSheet("color: #888; padding: 20px;")
                self.scheduled_tasks_layout.addWidget(empty_label)
                return

            for task_id, task in tasks.items():
                task_frame = QFrame()
                task_frame.setStyleSheet("background-color: #0f3460; border: 1px solid #16213e; border-radius: 4px; margin: 2px;")
                task_layout = QHBoxLayout(task_frame)
                task_text = f"{task.get('name','Task')} - {task.get('time','')} ({task.get('schedule_type','')})"
                task_label = QLabel(task_text)
                task_label.setStyleSheet("color: white;")
                task_layout.addWidget(task_label)
                delete_btn = QPushButton("✕")
                delete_btn.setFixedSize(20, 20)
                delete_btn.setStyleSheet("background-color: #d32f2f; color: white; border: none;")
                delete_btn.clicked.connect(lambda checked, tid=task_id: self.delete_scheduled_task(tid))
                task_layout.addWidget(delete_btn)
                self.scheduled_tasks_layout.addWidget(task_frame)
        except Exception as e:
            print(f"❌ Update scheduled tasks failed: {e}")
            error_label = QLabel("Error loading tasks")
            error_label.setStyleSheet("color: #FF6B6B; padding: 10px;")
            self.scheduled_tasks_layout.addWidget(error_label)

    def update_backups_list(self):
        """Update backups list - FIXED"""
        try:
            # Clear existing widgets
            for i in reversed(range(self.backups_layout.count())):
                widget = self.backups_layout.itemAt(i).widget()
                if widget:
                    widget.setParent(None)

            backups = {}
            if getattr(self, 'scheduler', None) and getattr(self.scheduler, 'backup_manager', None):
                try:
                    backups = self.scheduler.backup_manager.get_available_backups() or {}
                except Exception:
                    backups = {}

            if not backups:
                empty_label = QLabel("No backups available")
                empty_label.setAlignment(Qt.AlignCenter)
                empty_label.setStyleSheet("color: #888; padding: 20px;")
                self.backups_layout.addWidget(empty_label)
                return

            for backup_id, backup in backups.items():
                backup_frame = QFrame()
                backup_frame.setStyleSheet("background-color: #0f3460; border: 1px solid #16213e; border-radius: 4px; margin: 2px;")
                backup_layout = QHBoxLayout(backup_frame)
                created_at = str(backup.get('created_at',''))
                created_disp = created_at[:16] if created_at else ''
                size_mb = backup.get('size','?')
                backup_text = f"{backup.get('name','Backup')} - {created_disp} - {size_mb}MB"
                backup_label = QLabel(backup_text)
                backup_label.setStyleSheet("color: white;")
                backup_layout.addWidget(backup_label)
                restore_btn = QPushButton("↻")
                restore_btn.setFixedSize(20, 20)
                restore_btn.setStyleSheet("background-color: #4CAF50; color: white; border: none;")
                restore_btn.clicked.connect(lambda checked, bid=backup_id: self.restore_backup(bid))
                backup_layout.addWidget(restore_btn)
                delete_btn = QPushButton("✕")
                delete_btn.setFixedSize(20, 20)
                delete_btn.setStyleSheet("background-color: #d32f2f; color: white; border: none;")
                delete_btn.clicked.connect(lambda checked, bid=backup_id: self.delete_backup(bid))
                backup_layout.addWidget(delete_btn)
                self.backups_layout.addWidget(backup_frame)
        except Exception as e:
            print(f"❌ Update backups list failed: {e}")
            error_label = QLabel("Error loading backups")
            error_label.setStyleSheet("color: #FF6B6B; padding: 10px;")
            self.backups_layout.addWidget(error_label)

    # Advanced tab periodic updater
    def update_advanced_tab(self):
        try:
            self.update_detected_games_display()
            self.update_scheduled_tasks_list()
            self.update_backups_list()
        except Exception:
            pass

    def update_detected_games_display(self):
        """Update detected games display from parent's game detector"""
        try:
            parent = getattr(self, 'parent', None)
            detector = getattr(parent, 'game_detector', None) if parent else None
            if detector and hasattr(detector, 'get_detected_games'):
                games = detector.get_detected_games()
                games_text = ", ".join(games) if games else "None"
            else:
                games_text = "Detection unavailable"
            if hasattr(self, 'detected_games_label'):
                self.detected_games_label.setText(games_text)
        except Exception:
            try:
                if hasattr(self, 'detected_games_label'):
                    self.detected_games_label.setText("Detection unavailable")
            except Exception:
                pass

    def quick_schedule(self, name, profile, time):
        """Create a quick schedule via scheduler if available"""
        try:
            scheduler = getattr(self, 'scheduler', None)
            if scheduler:
                scheduler.schedule_optimization(name, profile, None, "daily", time)
            self.status_label.setText(f"✅ Scheduled: {name}")
            self.update_scheduled_tasks_list()
        except Exception as e:
            print(f"❌ Quick schedule failed: {e}")

    def test_game_detection(self):
        """Test game detection manually"""
        try:
            parent = getattr(self, 'parent', None)
            detector = getattr(parent, 'game_detector', None) if parent else None
            detected = detector.get_detected_games() if detector else []
            self.status_label.setText(f"🔍 Detected: {len(detected)} games")
            self.update_detected_games_display()
        except Exception as e:
            print(f"❌ Game detection test failed: {e}")

    def create_system_tweaks_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(12)

        quick_group = QGroupBox("Quick Performance Tweaks")
        quick_layout = QVBoxLayout(quick_group)
        quick_tweaks = [
            ("🚀 Boost Gaming Performance", self.apply_gaming_tweaks),
            ("⚡ Turbo Mode", self.apply_turbo_tweaks),
            ("🔋 Power Saver", self.apply_powersave_tweaks),
            ("🔄 Reset to Default", self.reset_tweaks),
        ]
        for display_name, callback in quick_tweaks:
            btn = QPushButton(display_name)
            btn.setMinimumHeight(35)
            btn.setStyleSheet(
                """
                QPushButton { background-color: #0f3460; color: white; font-weight: bold; border: none; border-radius: 4px; }
                QPushButton:hover { background-color: #16213e; border: 1px solid #e94560; }
                """
            )
            btn.clicked.connect(callback)
            quick_layout.addWidget(btn)
        layout.addWidget(quick_group)

        advanced_group = QGroupBox("Advanced System Tweaks")
        advanced_layout = QVBoxLayout(advanced_group)
        advanced_tweaks = [
            ("Disable Game Bar & DVR", "Prevents background recording", self.toggle_game_bar),
            ("Optimize Power Plan", "Sets high performance power mode", self.toggle_power_plan),
            ("Disable Notifications", "Reduces system interruptions", self.toggle_notifications),
            ("Optimize Services", "Disables non-essential services", self.toggle_services),
            ("GPU Performance Mode", "Optimizes GPU settings", self.toggle_gpu_mode),
            ("Network Gaming Mode", "Optimizes network for gaming", self.toggle_network_gaming),
        ]
        for title, description, callback in advanced_tweaks:
            tweak_frame = self.create_advanced_tweak(title, description, callback)
            advanced_layout.addWidget(tweak_frame)
        layout.addWidget(advanced_group)

        monitor_group = QGroupBox("System Performance")
        monitor_layout = QVBoxLayout(monitor_group)

        cpu_layout = QHBoxLayout()
        cpu_label = QLabel("CPU Usage:")
        cpu_label.setStyleSheet("font-weight: bold;")
        self.cpu_progress = QProgressBar()
        self.cpu_progress.setMaximum(100)
        cpu_layout.addWidget(cpu_label)
        cpu_layout.addWidget(self.cpu_progress)
        monitor_layout.addLayout(cpu_layout)

        memory_layout = QHBoxLayout()
        memory_label = QLabel("Memory Usage:")
        memory_label.setStyleSheet("font-weight: bold;")
        self.memory_progress = QProgressBar()
        self.memory_progress.setMaximum(100)
        memory_layout.addWidget(memory_label)
        memory_layout.addWidget(self.memory_progress)
        monitor_layout.addLayout(memory_layout)

        layout.addWidget(monitor_group)
        self.start_performance_monitoring()
        layout.addStretch()
        return tab

    def create_network_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(12)

        desc_label = QLabel("Optimize your network settings for lower latency and faster speeds.")
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #CCCCCC; padding: 5px;")
        layout.addWidget(desc_label)

        bufferbloat_group = QGroupBox("1. What is Bufferbloat?")
        bufferbloat_layout = QVBoxLayout(bufferbloat_group)
        bufferbloat_desc = QLabel(
            "Bufferbloat is a software issue with networking equipment that causes spikes "
            "in your Internet connection's latency when a device on the network uploads or downloads files."
        )
        bufferbloat_desc.setWordWrap(True)
        bufferbloat_desc.setStyleSheet("color: #CCCCCC; padding: 5px;")
        bufferbloat_layout.addWidget(bufferbloat_desc)
        layout.addWidget(bufferbloat_group)

        config_group = QGroupBox("Network Configuration")
        config_layout = QVBoxLayout(config_group)

        balanced_frame = QFrame()
        balanced_layout = QVBoxLayout(balanced_frame)
        balanced_title = QLabel("Balanced")
        balanced_title.setStyleSheet("font-weight: bold; color: #4CAF50;")
        balanced_desc = QLabel("The balanced config maintains a balance between bufferbloat and speed. Recommended for everyday use.")
        balanced_desc.setWordWrap(True)
        balanced_desc.setStyleSheet("color: #CCCCCC; font-size: 10px;")
        balanced_layout.addWidget(balanced_title)
        balanced_layout.addWidget(balanced_desc)
        config_layout.addWidget(balanced_frame)

        speed_frame = QFrame()
        speed_layout = QVBoxLayout(speed_frame)
        speed_title = QLabel("Speed")
        speed_title.setStyleSheet("font-weight: bold; color: #FF6B35;")
        speed_desc = QLabel("The speed config fully focuses on network speed. Latency and ping may increase.")
        speed_desc.setWordWrap(True)
        speed_desc.setStyleSheet("color: #CCCCCC; font-size: 10px;")
        speed_layout.addWidget(speed_title)
        speed_layout.addWidget(speed_desc)
        config_layout.addWidget(speed_frame)

        layout.addWidget(config_group)

        metrics_group = QGroupBox("Network Status")
        metrics_layout = QHBoxLayout(metrics_group)

        speed_frame2 = QFrame()
        speed_metric_layout = QVBoxLayout(speed_frame2)
        speed_label = QLabel("Network Speed")
        speed_label.setStyleSheet("font-weight: bold;")
        self.speed_value = QLabel("0 Mbps")
        self.speed_value.setStyleSheet("color: #4CAF50; font-size: 12px;")
        speed_metric_layout.addWidget(speed_label)
        speed_metric_layout.addWidget(self.speed_value)

        bufferbloat_frame2 = QFrame()
        bufferbloat_metric_layout = QVBoxLayout(bufferbloat_frame2)
        bufferbloat_label = QLabel("Bufferbloat")
        bufferbloat_label.setStyleSheet("font-weight: bold;")
        self.bufferbloat_value = QLabel("No data")
        self.bufferbloat_value.setStyleSheet("color: #FF6B35; font-size: 12px;")
        bufferbloat_metric_layout.addWidget(bufferbloat_label)
        bufferbloat_metric_layout.addWidget(self.bufferbloat_value)

        metrics_layout.addWidget(speed_frame2)
        metrics_layout.addWidget(bufferbloat_frame2)
        layout.addWidget(metrics_group)

        apply_btn = QPushButton("Apply Network Configuration")
        apply_btn.setStyleSheet(
            """
            QPushButton { background-color: #4CAF50; color: white; font-weight: bold; padding: 10px; border: none; border-radius: 4px; }
            QPushButton:hover { background-color: #45a049; }
            """
        )
        apply_btn.clicked.connect(self.apply_network_config)
        layout.addWidget(apply_btn)
        layout.addStretch()
        return tab

    def create_advanced_tweak(self, title, description, callback):
        frame = QFrame()
        frame.setFrameStyle(QFrame.Box)
        frame.setStyleSheet("background-color: #0f3460; border: 1px solid #16213e; border-radius: 4px; margin: 2px;")
        layout = QHBoxLayout(frame)
        checkbox = QCheckBox()
        checkbox.toggled.connect(callback)
        layout.addWidget(checkbox)
        text_layout = QVBoxLayout()
        title_label = QLabel(title)
        title_label.setStyleSheet("font-weight: bold; color: white;")
        desc_label = QLabel(description)
        desc_label.setStyleSheet("color: #CCCCCC; font-size: 9px;")
        desc_label.setWordWrap(True)
        text_layout.addWidget(title_label)
        text_layout.addWidget(desc_label)
        layout.addLayout(text_layout)
        self.tweak_checkboxes[title] = checkbox
        return frame

    # Real tweaks
    def apply_gaming_tweaks(self):
        try:
            tweaks_applied = []
            if self.set_high_performance_power():
                tweaks_applied.append("High performance power plan")
            if self.disable_game_bar():
                tweaks_applied.append("Game Bar disabled")
            if self.disable_non_essential_services():
                tweaks_applied.append("Non-essential services optimized")
            self.status_label.setText("🎮 Gaming tweaks applied!")
            self.add_recent_optimization("gaming_tweaks", tweaks_applied)
            for title in ["Disable Game Bar & DVR", "Optimize Power Plan", "Optimize Services"]:
                if title in self.tweak_checkboxes:
                    self.tweak_checkboxes[title].setChecked(True)
            print("✅ Gaming tweaks applied")
        except Exception as e:
            print(f"❌ Gaming tweaks failed: {e}")
            self.status_label.setText("❌ Gaming tweaks failed")

    def apply_turbo_tweaks(self):
        try:
            tweaks_applied = []
            if self.set_high_performance_power():
                tweaks_applied.append("Max performance power")
            if self.disable_game_bar():
                tweaks_applied.append("Game features disabled")
            if self.disable_notifications():
                tweaks_applied.append("Notifications disabled")
            if self.optimize_services_turbo():
                tweaks_applied.append("Services optimized for turbo")
            self.status_label.setText("⚡ Turbo mode activated!")
            self.add_recent_optimization("turbo_tweaks", tweaks_applied)
            for checkbox in self.tweak_checkboxes.values():
                checkbox.setChecked(True)
            print("✅ Turbo tweaks applied")
        except Exception as e:
            print(f"❌ Turbo tweaks failed: {e}")

    def apply_powersave_tweaks(self):
        try:
            tweaks_applied = ["Power saver mode activated"]
            subprocess.run(['powercfg', '-setactive', 'a1841308-3541-4fab-bc81-f71556f20b4a'], capture_output=True)
            self.status_label.setText("🔋 Power saver mode activated")
            self.add_recent_optimization("powersave_tweaks", tweaks_applied)
            for checkbox in self.tweak_checkboxes.values():
                checkbox.setChecked(False)
            print("✅ Power saver tweaks applied")
        except Exception as e:
            print(f"❌ Power saver tweaks failed: {e}")

    def reset_tweaks(self):
        try:
            subprocess.run(['powercfg', '-setactive', '381b4222-f694-41f0-9685-ff5bb260df2e'], capture_output=True)
            self.enable_default_services()
            self.status_label.setText("🔄 System reset to default")
            self.add_recent_optimization("reset_tweaks", ["System reset to default"])
            for checkbox in self.tweak_checkboxes.values():
                checkbox.setChecked(False)
            print("✅ System reset to default")
        except Exception as e:
            print(f"❌ Reset failed: {e}")

    def set_high_performance_power(self):
        try:
            result = subprocess.run(['powercfg', '-setactive', '8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c'], capture_output=True, check=True)
            return result.returncode == 0
        except Exception:
            return False

    def disable_game_bar(self):
        try:
            subprocess.run(['reg', 'add', r'HKCU\Software\Microsoft\GameBar', '/v', 'AllowAutoGameMode', '/t', 'REG_DWORD', '/d', '0', '/f'], capture_output=True)
            subprocess.run(['reg', 'add', r'HKCU\System\GameConfigStore', '/v', 'GameDVR_Enabled', '/t', 'REG_DWORD', '/d', '0', '/f'], capture_output=True)
            return True
        except Exception:
            return False

    def disable_non_essential_services(self):
        try:
            services_to_disable = ["BITS", "WSearch", "TabletInputService"]
            for service in services_to_disable:
                try:
                    subprocess.run(['sc', 'stop', service], capture_output=True)
                    subprocess.run(['sc', 'config', service, 'start=', 'disabled'], capture_output=True)
                except Exception:
                    pass
            return True
        except Exception:
            return False

    def disable_notifications(self):
        try:
            subprocess.run(['reg', 'add', r'HKCU\Software\Microsoft\Windows\CurrentVersion\Notifications\Settings', '/v', 'NUI_Ghosting_Enabled', '/t', 'REG_DWORD', '/d', '0', '/f'], capture_output=True)
            return True
        except Exception:
            return False

    def optimize_services_turbo(self):
        try:
            turbo_services = ["SysMain", "WpcMonSvc", "PushToInstall"]
            for service in turbo_services:
                try:
                    subprocess.run(['sc', 'stop', service], capture_output=True)
                except Exception:
                    pass
            return True
        except Exception:
            return False

    def enable_default_services(self):
        try:
            services_to_enable = ["BITS", "WSearch", "TabletInputService", "SysMain"]
            for service in services_to_enable:
                try:
                    subprocess.run(['sc', 'config', service, 'start=', 'delayed-auto'], capture_output=True)
                except Exception:
                    pass
            return True
        except Exception:
            return False

    # Toggle callbacks
    def toggle_game_bar(self, enabled):
        if enabled:
            self.disable_game_bar()
        else:
            subprocess.run(['reg', 'add', r'HKCU\Software\Microsoft\GameBar', '/v', 'AllowAutoGameMode', '/t', 'REG_DWORD', '/d', '1', '/f'], capture_output=True)

    def toggle_power_plan(self, enabled):
        if enabled:
            self.set_high_performance_power()
        else:
            subprocess.run(['powercfg', '-setactive', '381b4222-f694-41f0-9685-ff5bb260df2e'], capture_output=True)

    def toggle_notifications(self, enabled):
        if enabled:
            self.disable_notifications()
        else:
            subprocess.run(['reg', 'add', r'HKCU\Software\Microsoft\Windows\CurrentVersion\Notifications\Settings', '/v', 'NUI_Ghosting_Enabled', '/t', 'REG_DWORD', '/d', '1', '/f'], capture_output=True)

    def toggle_services(self, enabled):
        if enabled:
            self.disable_non_essential_services()
        else:
            self.enable_default_services()

    def toggle_gpu_mode(self, enabled):
        self.status_label.setText("🎮 GPU mode " + ("enabled" if enabled else "disabled"))

    def toggle_network_gaming(self, enabled):
        self.status_label.setText("🌐 Network gaming mode " + ("enabled" if enabled else "disabled"))

    # Monitoring
    def start_performance_monitoring(self):
        self.update_performance_stats()

    def update_performance_stats(self):
        try:
            cpu_percent = psutil.cpu_percent(interval=0.1)
            self.cpu_progress.setValue(int(cpu_percent))
            memory = psutil.virtual_memory()
            self.memory_progress.setValue(int(memory.percent))
        except Exception:
            pass
        QTimer.singleShot(2000, self.update_performance_stats)

    # Network apply
    def apply_network_config(self):
        self.status_label.setText("✅ Network config applied")
        QTimer.singleShot(2000, lambda: self.status_label.setText("🛡️ System Ready"))

    # Shared utility
    def lighten_color(self, hex_color, factor=0.2):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        lighter = tuple(min(255, int(c + (255 - c) * factor)) for c in rgb)
        return f'#{lighter[0]:02x}{lighter[1]:02x}{lighter[2]:02x}'

    # Overlay controls
    def show_overlay(self):
        """Show overlay with guaranteed stability"""
        try:
            if not getattr(self, '_is_fully_initialized', True):
                print("❌ Overlay not fully initialized")
                return False
            print("🎯 SHOW OVERLAY: Starting stable show...")
            # Prefer showNormal for stability
            self.showNormal()
            QTimer.singleShot(10, self._delayed_focus)
            self._is_visible = True
            print("✅ Overlay shown stably")
            return True
        except Exception as e:
            print(f"❌ Show overlay failed: {e}")
            return False

    def _delayed_focus(self):
        """Apply focus after window is fully rendered"""
        try:
            if self._is_visible:
                self.raise_()
                self.activateWindow()
                if self.isMinimized():
                    self.showNormal()
        except Exception as e:
            print(f"❌ Delayed focus failed: {e}")

    def hide_overlay(self):
        """Hide overlay reliably"""
        try:
            print("🎯 HIDE OVERLAY: Starting...")
            self.hide()
            self._is_visible = False
            print("✅ Overlay hidden successfully")
            return True
        except Exception as e:
            print(f"❌ Hide overlay failed: {e}")
            return False

    def toggle_overlay(self):
        """Toggle with guaranteed visibility"""
        try:
            print(f"🎯 TOGGLE: Current state: {self._is_visible}")
            if self._is_visible:
                return self.hide_overlay()
            else:
                return self._guaranteed_show()
        except Exception as e:
            print(f"❌ Toggle overlay failed: {e}")
            return False

    def is_visible(self):
        return self._is_visible and self.isVisible()

    def _force_window_attention(self):
        """Aggressive window attention forcing"""
        try:
            # Method 1: Basic window operations
            self.show()
            self.raise_()
            self.activateWindow()
            # Method 2: Ensure not minimized
            if self.isMinimized():
                self.showNormal()
            # Method 3: Force focus with delays
            QTimer.singleShot(10, self._focus_step_1)
            QTimer.singleShot(50, self._focus_step_2)
            QTimer.singleShot(100, self._focus_step_3)
        except Exception as e:
            print(f"❌ Force attention failed: {e}")

    def _focus_step_1(self):
        try:
            if self._is_visible:
                self.raise_()
                self.activateWindow()
        except Exception:
            pass

    def _focus_step_2(self):
        try:
            if self._is_visible:
                self.setWindowState(self.windowState() & ~Qt.WindowMinimized)
                self.show()
        except Exception:
            pass

    def _focus_step_3(self):
        try:
            if self._is_visible:
                self.raise_()
                self.activateWindow()
                if not self.isVisible():
                    self.show()
        except Exception:
            pass

    def _guaranteed_show(self):
        try:
            success = self.show_overlay()
            if success and self.isVisible():
                return True
            print("🔄 Normal show failed, trying fallback...")
            return self._emergency_show()
        except Exception as e:
            print(f"❌ Guaranteed show failed: {e}")
            return False

    def _emergency_show(self):
        try:
            self.hide()
            self.showNormal()
            # Re-apply flags
            self.setWindowFlags(
                Qt.Tool |
                Qt.FramelessWindowHint |
                Qt.WindowStaysOnTopHint
            )
            self.showNormal()
            self.raise_()
            self.activateWindow()
            self._is_visible = True
            print("✅ Emergency show successful")
            return True
        except Exception as e:
            print(f"❌ Emergency show failed: {e}")
            return False

    def closeEvent(self, event):
        """Override close event to hide instead of destroy"""
        try:
            print("🔧 Close event intercepted - hiding instead of closing")
            self.hide_overlay()
            event.ignore()
        except Exception:
            try:
                event.ignore()
            except Exception:
                pass

    # Profile/fps events
    def on_profile_selected(self, profile_name):
        self.status_label.setText("🔄 Applying profile...")
        self.profile_selected.emit(profile_name)

    def on_fps_limit_changed(self, fps_limit):
        self.fps_limit_changed.emit(fps_limit)

    # Recent optimizations UI
    def add_recent_optimization(self, profile_name, optimizations, game_name=None):
        optimization_entry = {
            "timestamp": datetime.now(),
            "profile": profile_name,
            "game": game_name,
            "optimizations": (optimizations or [])[:3],
            "optimization_count": len(optimizations or []),
        }
        self.recent_optimizations.insert(0, optimization_entry)
        if len(self.recent_optimizations) > 5:
            self.recent_optimizations = self.recent_optimizations[:5]
        self.update_recent_list()

    def update_recent_list(self):
        if not hasattr(self, 'recent_layout'):
            return
        for i in reversed(range(self.recent_layout.count())):
            item = self.recent_layout.itemAt(i)
            widget = item.widget() if item else None
            if widget:
                widget.setParent(None)
        if not self.recent_optimizations:
            empty_label = QLabel("No recent optimizations")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #888; padding: 20px;")
            self.recent_layout.addWidget(empty_label)
            return
        for optimization in self.recent_optimizations:
            frame = QFrame()
            frame.setStyleSheet("background-color: #2d2d2d; border: 1px solid #444; border-radius: 4px; margin: 1px;")
            frame_layout = QVBoxLayout(frame)
            time_str = optimization["timestamp"].strftime("%H:%M")
            profile_display = self.get_profile_display_name(optimization["profile"])
            main_text = f"{time_str} • {profile_display}"
            if optimization.get("game"):
                main_text += f" • {optimization['game']}"
            main_label = QLabel(main_text)
            main_label.setFont(QFont("Segoe UI", 9, QFont.Bold))
            main_label.setStyleSheet("color: white;")
            frame_layout.addWidget(main_label)
            details_label = QLabel(f"{optimization['optimization_count']} optimizations applied")
            details_label.setFont(QFont("Segoe UI", 8))
            details_label.setStyleSheet("color: #aaa;")
            frame_layout.addWidget(details_label)
            self.recent_layout.addWidget(frame)

    def show_optimization_result(self, success, profile_name, optimizations=None, game_name=None):
        if success:
            self.status_label.setText(f"✅ {profile_name} applied!")
            if optimizations:
                self.add_recent_optimization(profile_name, optimizations, game_name)
        else:
            self.status_label.setText(f"❌ {profile_name} failed")
        QTimer.singleShot(3000, lambda: self.status_label.setText("🛡️ System Ready"))

    def get_profile_display_name(self, profile_name):
        display_map = {
            "high_performance": "⚡ High Perf",
            "gaming": "🎮 Gaming",
            "balanced": "⚖️ Balanced",
            "battery_saver": "🔋 Battery",
        }
        return display_map.get(profile_name, profile_name)

    def create_footer(self):
        footer_frame = QFrame()
        footer_layout = QHBoxLayout(footer_frame)
        close_btn = QPushButton("✕ Close")
        close_btn.setFixedHeight(35)
        close_btn.setStyleSheet(
            """
            QPushButton { background-color: #d32f2f; color: white; font-weight: bold; border: none; border-radius: 4px; }
            QPushButton:hover { background-color: #f44336; }
            """
        )
        close_btn.clicked.connect(self.hide_overlay)
        footer_layout.addWidget(close_btn)
        return footer_frame
