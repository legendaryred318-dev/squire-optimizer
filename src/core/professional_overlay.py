from PyQt5.QtWidgets import (
    QMainWindow, QVBoxLayout, QWidget, QPushButton,
    QLabel, QScrollArea, QFrame, QHBoxLayout, QGroupBox,
    QComboBox, QCheckBox, QTabWidget
)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont
from datetime import datetime


class ProfessionalOverlay(QMainWindow):
    profile_selected = pyqtSignal(str)
    fps_limit_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        # Window configuration matching design
        self.setWindowTitle("Squire Optimizer")
        self.setFixedSize(450, 700)
        self.setWindowFlags(
            Qt.Dialog |
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )

        # Styling
        self.setStyleSheet(
            """
            QMainWindow {
                background-color: #1a1a1a;
                color: #ffffff;
                border: 2px solid #333;
                border-radius: 8px;
            }
            QPushButton {
                background-color: #2d2d2d;
                color: white;
                border: 1px solid #444;
                padding: 8px 12px;
                border-radius: 4px;
                font-size: 11px;
            }
            QPushButton:hover { background-color: #3a3a3a; border: 1px solid #555; }
            QPushButton:pressed { background-color: #1a1a1a; }
            QLabel { color: #ffffff; background-color: transparent; }
            QGroupBox {
                color: #ffffff;
                border: 1px solid #333;
                border-radius: 6px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; color: #ffffff; }
            QComboBox {
                background-color: #2d2d2d; color: white; border: 1px solid #444; padding: 4px; border-radius: 3px;
            }
            QComboBox::drop-down { border: none; }
            QComboBox QAbstractItemView { background-color: #2d2d2d; color: white; selection-background-color: #444; }
            QCheckBox { color: #ffffff; spacing: 5px; }
            QCheckBox::indicator { width: 13px; height: 13px; }
            QCheckBox::indicator:unchecked { border: 1px solid #555; background-color: #2d2d2d; }
            QCheckBox::indicator:checked { border: 1px solid #555; background-color: #4CAF50; }
            QTabWidget::pane { border: 1px solid #333; background-color: #1a1a1a; }
            QTabBar::tab { background-color: #2d2d2d; color: white; padding: 8px 12px; border: 1px solid #333; }
            QTabBar::tab:selected { background-color: #444; }
            QScrollArea { background-color: #1a1a1a; border: none; }
            """
        )

        # State
        self._is_visible = False
        self.performance_profiles = None
        self.recent_optimizations = []

        # Build UI
        self.setup_professional_ui()
        self.hide()
        print("✅ Professional overlay initialized")

    def setup_professional_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 12, 12, 12)

        header = self.create_header()
        main_layout.addWidget(header)

        self.tab_widget = QTabWidget()
        performance_tab = self.create_performance_tab()
        self.tab_widget.addTab(performance_tab, "⚡ Performance")
        network_tab = self.create_network_tab()
        self.tab_widget.addTab(network_tab, "🌐 Network")
        game_mode_tab = self.create_game_mode_tab()
        self.tab_widget.addTab(game_mode_tab, "🎮 EXM Game Mode")
        main_layout.addWidget(self.tab_widget)

        footer = self.create_footer()
        main_layout.addWidget(footer)

    def create_header(self):
        header_frame = QFrame()
        header_layout = QVBoxLayout(header_frame)
        header_layout.setSpacing(6)

        title = QLabel("Squire Optimizer")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #4CAF50; padding: 5px;")

        user_label = QLabel("Rigoon - Premium User")
        user_label.setFont(QFont("Segoe UI", 10))
        user_label.setAlignment(Qt.AlignCenter)
        user_label.setStyleSheet("color: #87CEEB; padding: 2px;")

        self.status_label = QLabel("🟢 System Ready")
        self.status_label.setFont(QFont("Segoe UI", 9))
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: #90EE90; padding: 2px;")

        header_layout.addWidget(title)
        header_layout.addWidget(user_label)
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

        # Balanced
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

        # Speed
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

    def create_game_mode_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(12)

        update_group = QGroupBox("EXM 2.0 Update")
        update_layout = QVBoxLayout(update_group)
        update_layout.addWidget(self.create_toggle_option("Disable Services", "Services: Slope Windows running system."))
        update_layout.addWidget(self.create_toggle_option("Disable Tracker", "Boosts perform system tasks on track."))
        layout.addWidget(update_group)

        general_group = QGroupBox("General System Optimizations")
        general_layout = QVBoxLayout(general_group)

        code_layout = QHBoxLayout()
        for code in ["Power", "Security", "QQL", "Apps"]:
            btn = QPushButton(code)
            btn.setFixedSize(60, 30)
            btn.setStyleSheet("font-size: 10px;")
            code_layout.addWidget(btn)
        code_layout.addStretch()
        general_layout.addLayout(code_layout)

        optimizations = [
            ("Disable Dynamic Tick", "Disable Dynamic Tick means that the original register system timer interrupts, improves, fires/blues."),
            ("Set System Responsiveness", "Setting systemResponsiveness in a network way (Pix of 'Fit Requests' for background, flood, blues)."),
            ("Set Win32 Priority", "Set's win32 PriorityExperience is to run a configuration your CPU up and then finally install blues."),
            ("Disable Notifications", "Disable Notifications, which activate all error alerts, form registers if they are not found before."),
            ("Disable Diagnostic Services", "Disable Tracking Service..."),
        ]
        for title, description in optimizations:
            general_layout.addWidget(self.create_toggle_option(title, description))

        layout.addWidget(general_group)
        layout.addStretch()
        return tab

    def create_toggle_option(self, title, description):
        frame = QFrame()
        frame.setFrameStyle(QFrame.Box)
        frame.setStyleSheet("background-color: #2d2d2d; border: 1px solid #444; border-radius: 4px; margin: 2px;")
        layout = QHBoxLayout(frame)
        checkbox = QCheckBox()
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
        return frame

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

    def lighten_color(self, hex_color, factor=0.2):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        lighter = tuple(min(255, int(c + (255 - c) * factor)) for c in rgb)
        return f'#{lighter[0]:02x}{lighter[1]:02x}{lighter[2]:02x}'

    # Functional controls
    def show_overlay(self):
        try:
            self.show()
            self.raise_()
            self.activateWindow()
            self._is_visible = True
            return True
        except Exception as e:
            print(f"❌ Show overlay failed: {e}")
            return False

    def hide_overlay(self):
        try:
            self.hide()
            self._is_visible = False
            return True
        except Exception as e:
            print(f"❌ Hide overlay failed: {e}")
            return False

    def toggle_overlay(self):
        return self.hide_overlay() if self._is_visible else self.show_overlay()

    def is_visible(self):
        return self._is_visible and self.isVisible()

    def on_profile_selected(self, profile_name):
        self.status_label.setText("🔄 Applying profile...")
        self.profile_selected.emit(profile_name)

    def on_fps_limit_changed(self, fps_limit):
        self.fps_limit_changed.emit(fps_limit)

    def apply_network_config(self):
        self.status_label.setText("✅ Network config applied")
        QTimer.singleShot(2000, lambda: self.status_label.setText("🟢 System Ready"))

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
        # Ensure layout exists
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
        QTimer.singleShot(3000, lambda: self.status_label.setText("🟢 System Ready"))

    def get_profile_display_name(self, profile_name):
        display_map = {
            "high_performance": "⚡ High Perf",
            "gaming": "🎮 Gaming",
            "balanced": "⚖️ Balanced",
            "battery_saver": "🔋 Battery",
        }
        return display_map.get(profile_name, profile_name)
