from PyQt5.QtWidgets import (QMainWindow, QVBoxLayout, QWidget, QPushButton,
                           QLabel, QScrollArea, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer
from PyQt5.QtGui import QFont
from datetime import datetime


class BulletproofOverlay(QMainWindow):
    profile_selected = pyqtSignal(str)
    fps_limit_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        # Window setup
        self.setWindowTitle("Squire Optimizer")
        self.setFixedSize(400, 650)
        self.setWindowFlags(
            Qt.Dialog |
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )

        # Styling
        self.setStyleSheet(
            """
            QMainWindow {
                background-color: #1e1e1e;
                color: white;
                border: 2px solid #444;
                border-radius: 12px;
            }
            QPushButton {
                background-color: #2d2d2d;
                color: white;
                border: 1px solid #555;
                padding: 10px;
                border-radius: 6px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
                border: 1px solid #666;
            }
            QLabel {
                color: white;
                padding: 4px;
            }
            QScrollArea {
                background-color: #252525;
                border: 1px solid #444;
                border-radius: 6px;
            }
            """
        )

        # State
        self._is_visible = False
        self._force_show_attempts = 0
        self.performance_profiles = None
        self.recent_optimizations = []

        # Build UI and start hidden
        self.setup_ui()
        self.hide()
        print("✅ Bulletproof overlay initialized")

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(8)
        layout.setContentsMargins(12, 12, 12, 12)

        # Header
        title = QLabel("🎮 Squire Optimizer")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("padding: 8px; background-color: #2d2d2d; border-radius: 6px;")
        layout.addWidget(title)

        self.status_label = QLabel("🟢 Ready - Click profiles to optimize")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setFont(QFont("Arial", 9))
        self.status_label.setStyleSheet("color: #90EE90;")
        layout.addWidget(self.status_label)

        # Profiles
        profile_label = QLabel("Performance Profiles")
        profile_label.setFont(QFont("Arial", 11, QFont.Bold))
        layout.addWidget(profile_label)

        profiles = [
            ("⚡ High Performance", "high_performance"),
            ("🎮 Gaming Mode", "gaming"),
            ("⚖️ Balanced", "balanced"),
            ("🔋 Battery Saver", "battery_saver"),
        ]
        for display_name, profile_name in profiles:
            btn = QPushButton(display_name)
            btn.setMinimumHeight(35)
            btn.clicked.connect(lambda checked, p=profile_name: self.on_profile_selected(p))
            layout.addWidget(btn)

        # Recent optimizations
        recent_label = QLabel("Recent Optimizations")
        recent_label.setFont(QFont("Arial", 11, QFont.Bold))
        layout.addWidget(recent_label)

        self.recent_scroll = QScrollArea()
        self.recent_scroll.setFixedHeight(120)
        self.recent_widget = QWidget()
        self.recent_layout = QVBoxLayout(self.recent_widget)
        self.recent_scroll.setWidget(self.recent_widget)
        self.recent_scroll.setWidgetResizable(True)
        layout.addWidget(self.recent_scroll)

        # Close button
        close_btn = QPushButton("✕ Close")
        close_btn.setMinimumHeight(35)
        close_btn.clicked.connect(self.hide_overlay)
        close_btn.setStyleSheet(
            """
            QPushButton { background-color: #d32f2f; color: white; font-weight: bold; }
            QPushButton:hover { background-color: #f44336; }
            """
        )
        layout.addWidget(close_btn)

        self.update_recent_list()

    # Visibility control
    def show_overlay(self):
        try:
            print("🎯 BULLETPROOF: Showing overlay...")
            self._force_show_attempts = 0
            self.show()
            self._force_window_attention()
            self._is_visible = True
            print("✅ Overlay shown (Method 1)")
            return True
        except Exception as e:
            print(f"❌ Show overlay failed: {e}")
            return False

    def _force_window_attention(self):
        try:
            self.raise_()
            self.activateWindow()
            QTimer.singleShot(10, self._reinforce_focus_1)
            QTimer.singleShot(30, self._reinforce_focus_2)
            QTimer.singleShot(100, self._final_focus_check)
        except Exception as e:
            print(f"❌ Force attention failed: {e}")

    def _reinforce_focus_1(self):
        try:
            if self._is_visible:
                self.raise_()
                self.activateWindow()
        except Exception:
            pass

    def _reinforce_focus_2(self):
        try:
            if self._is_visible:
                self.setWindowState(self.windowState() & ~Qt.WindowMinimized)
                self.show()
                self.raise_()
        except Exception:
            pass

    def _final_focus_check(self):
        try:
            if self._is_visible and not self.isActiveWindow():
                print("⚠️  Overlay lost focus, reapplying...")
                self._force_show_emergency()
        except Exception:
            pass

    def _force_show_emergency(self):
        try:
            self._force_show_attempts += 1
            if self._force_show_attempts <= 3:
                print(f"🔄 Emergency show attempt {self._force_show_attempts}")
                self.show()
                self.raise_()
                self.activateWindow()
                QTimer.singleShot(50, self._force_show_emergency)
        except Exception:
            pass

    def hide_overlay(self):
        try:
            self.hide()
            self._is_visible = False
            self._force_show_attempts = 0
            print("🔒 Overlay hidden")
            return True
        except Exception as e:
            print(f"❌ Hide overlay failed: {e}")
            return False

    def toggle_overlay(self):
        try:
            print(f"🎯 TOGGLE: Current state: {self._is_visible}")
            if self._is_visible:
                return self.hide_overlay()
            else:
                return self._guaranteed_show()
        except Exception as e:
            print(f"❌ Toggle overlay failed: {e}")
            return False

    def _guaranteed_show(self):
        try:
            success = self.show_overlay()
            if success and self._is_visible:
                return True
            print("🔄 Method 1 failed, trying emergency show...")
            self.show()
            self.setWindowState(Qt.WindowActive)
            self.raise_()
            self.activateWindow()
            QTimer.singleShot(100, lambda: self.raise_() if self._is_visible else None)
            self._is_visible = True
            return True
        except Exception as e:
            print(f"❌ Guaranteed show failed: {e}")
            return False

    def is_visible(self):
        return self._is_visible and self.isVisible()

    # Profile selection wiring
    def on_profile_selected(self, profile_name: str):
        self.status_label.setText("🔄 Applying...")
        self.status_label.setStyleSheet("color: #FFD700;")
        print(f"📢 Profile selected: {profile_name}")
        self.profile_selected.emit(profile_name)

    def add_recent_optimization(self, profile_name, optimizations, game_name=None):
        optimization_entry = {
            "timestamp": datetime.now(),
            "profile": profile_name,
            "game": game_name,
            "optimizations": optimizations[:3] if optimizations else [],
            "optimization_count": len(optimizations) if optimizations else 0,
        }
        self.recent_optimizations.insert(0, optimization_entry)
        if len(self.recent_optimizations) > 5:
            self.recent_optimizations = self.recent_optimizations[:5]
        self.update_recent_list()

    def update_recent_list(self):
        # Clear
        for i in reversed(range(self.recent_layout.count())):
            item = self.recent_layout.itemAt(i)
            widget = item.widget() if item else None
            if widget:
                widget.setParent(None)
        # Empty state
        if not self.recent_optimizations:
            empty_label = QLabel("No recent optimizations")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #888; padding: 20px;")
            self.recent_layout.addWidget(empty_label)
            return
        # Items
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
            main_label.setFont(QFont("Arial", 9, QFont.Bold))
            frame_layout.addWidget(main_label)
            details_label = QLabel(f"{optimization['optimization_count']} optimizations")
            details_label.setFont(QFont("Arial", 8))
            details_label.setStyleSheet("color: #aaa;")
            frame_layout.addWidget(details_label)
            self.recent_layout.addWidget(frame)

    def show_optimization_result(self, success, profile_name, optimizations=None, game_name=None):
        if success:
            self.status_label.setText(f"✅ {profile_name} applied!")
            self.status_label.setStyleSheet("color: #90EE90;")
            if optimizations:
                self.add_recent_optimization(profile_name, optimizations, game_name)
        else:
            self.status_label.setText(f"❌ {profile_name} failed")
            self.status_label.setStyleSheet("color: #FF6B6B;")

    def get_profile_display_name(self, profile_name):
        display_map = {
            "high_performance": "⚡ High Perf",
            "gaming": "🎮 Gaming",
            "balanced": "⚖️ Balanced",
            "battery_saver": "🔋 Battery",
        }
        return display_map.get(profile_name, profile_name)
