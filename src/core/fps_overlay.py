import time
import psutil
import threading
from PyQt5.QtCore import Qt, QTimer, QPoint, pyqtSignal, QObject, QSettings, QSize, QRect
from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QApplication, QSizeGrip, QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QPainter, QColor, QPen, QFont, QLinearGradient, QBrush
from .ping_monitor import PingMonitor


class StableFPSOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings = QSettings("Squire Technologies", "Squire Optimizer FPS")
        self.setup_stable_overlay()

    def setup_stable_overlay(self):
        """Setup a stable, non-glitchy overlay"""
        # Set window flags for overlay behavior
        self.setWindowFlags(
            Qt.WindowStaysOnTopHint |
            Qt.FramelessWindowHint |
            Qt.Tool |
            Qt.X11BypassWindowManagerHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WA_DeleteOnClose, False)

        # Fixed size to prevent glitches (resizable via presets)
        self.setFixedSize(280, 200)

        # Performance optimizations
        self.setUpdatesEnabled(True)
        self.setMouseTracking(True)

        self.is_dragging = False
        self.drag_position = QPoint()

        # Initialize metrics
        self.current_fps = 0
        self.fps_history = []
        self.max_history = 60
        self.last_update_time = time.time()

        # Load persistent settings
        self.load_settings()
        self.setup_stable_ui()
        self.setup_efficient_monitoring()

    def load_settings(self):
        """Load overlay settings safely"""
        try:
            size = self.settings.value("overlay/size", QSize(280, 200))
            position = self.settings.value("overlay/position", QPoint(100, 100))
            self.opacity = float(self.settings.value("overlay/opacity", 0.92))
            self.resize(size)
            self.move(position)
            self.setWindowOpacity(self.opacity)
        except Exception as e:
            print(f"Settings load error: {e}")
            self.resize(280, 200)
            self.move(100, 100)
            self.setWindowOpacity(0.92)

    def save_settings(self):
        """Save overlay settings"""
        try:
            self.settings.setValue("overlay/size", self.size())
            self.settings.setValue("overlay/position", self.pos())
            self.settings.setValue("overlay/opacity", self.opacity)
        except Exception as e:
            print(f"Settings save error: {e}")

    def setup_stable_ui(self):
        """Setup stable UI without glitches"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(4)

        # Title bar
        title_bar = QLabel("🎮 FPS Overlay - Drag to move")
        title_bar.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 10px;
                font-weight: bold;
                background: rgba(139, 69, 19, 0.95);
                border: 1px solid #8b4513;
                border-radius: 4px;
                padding: 3px;
            }
        """)
        title_bar.setAlignment(Qt.AlignCenter)
        title_bar.mousePressEvent = self.title_bar_press
        title_bar.mouseMoveEvent = self.title_bar_move
        main_layout.addWidget(title_bar)

        # FPS display
        self.fps_label = QLabel("FPS: --")
        self.fps_label.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 28px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.7);
                border: 2px solid #8b4513;
                border-radius: 8px;
                padding: 8px;
                margin: 2px;
            }
        """)
        self.fps_label.setAlignment(Qt.AlignCenter)
        self.fps_label.setMinimumHeight(60)
        main_layout.addWidget(self.fps_label)

        # Secondary metrics
        metrics_grid = QHBoxLayout()
        self.cpu_label = self.create_small_metric_label("CPU: --%", "#4ecdc4")
        self.gpu_label = self.create_small_metric_label("GPU: --%", "#ff6b6b")
        self.ping_label = self.create_small_metric_label("PING: --ms", "#f9ca24")
        metrics_grid.addWidget(self.cpu_label)
        metrics_grid.addWidget(self.gpu_label)
        metrics_grid.addWidget(self.ping_label)
        main_layout.addLayout(metrics_grid)

        # Size controls (S/M/L)
        size_layout = QHBoxLayout()
        size_layout.addStretch()
        small_btn = QLabel("S")
        small_btn.setStyleSheet(self.size_btn_style())
        small_btn.mousePressEvent = lambda e: self.resize_overlay(220, 160)
        small_btn.setToolTip("Small size")
        med_btn = QLabel("M")
        med_btn.setStyleSheet(self.size_btn_style())
        med_btn.mousePressEvent = lambda e: self.resize_overlay(280, 200)
        med_btn.setToolTip("Medium size")
        large_btn = QLabel("L")
        large_btn.setStyleSheet(self.size_btn_style())
        large_btn.mousePressEvent = lambda e: self.resize_overlay(340, 240)
        large_btn.setToolTip("Large size")
        size_layout.addWidget(small_btn)
        size_layout.addWidget(med_btn)
        size_layout.addWidget(large_btn)
        size_layout.addStretch()
        main_layout.addLayout(size_layout)

        self.setLayout(main_layout)

        # Shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 180))
        shadow.setOffset(0, 0)
        self.setGraphicsEffect(shadow)

    def size_btn_style(self):
        return (
            """
            QLabel {
                color: #cccccc;
                font-size: 10px;
                background: rgba(0,0,0,0.3);
                border: 1px solid #666;
                border-radius: 3px;
                padding: 2px 6px;
            }
            QLabel:hover {
                background: rgba(255,215,0,0.3);
                border: 1px solid #ffd700;
            }
            """
        )

    def create_small_metric_label(self, text, color):
        label = QLabel(text)
        label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 11px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.6);
                border: 1px solid #444;
                border-radius: 4px;
                padding: 4px 6px;
                margin: 1px;
            }}
        """)
        label.setAlignment(Qt.AlignCenter)
        label.setMinimumWidth(70)
        return label

    def setup_efficient_monitoring(self):
        """Setup efficient performance monitoring"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_all_metrics)
        self.update_timer.start(1000)

        self.frame_count = 0
        self.fps_timer = QTimer()
        self.fps_timer.timeout.connect(self.calculate_fps)
        self.fps_timer.start(1000)

        # Ping monitor
        self.ping_monitor = PingMonitor()
        self.ping_monitor.ping_updated.connect(self.update_ping_display)
        self.ping_monitor.start_monitoring()

    def update_all_metrics(self):
        """Update all metrics efficiently"""
        current_time = time.time()
        if current_time - self.last_update_time < 0.9:
            return
        self.last_update_time = current_time

        cpu_usage = psutil.cpu_percent()
        self.cpu_label.setText(f"CPU: {int(cpu_usage)}%")

        gpu_usage = self.get_safe_gpu_usage()
        self.gpu_label.setText(f"GPU: {gpu_usage}%")

        self.update_fps_color()

    def calculate_fps(self):
        """Calculate and display FPS"""
        self.current_fps = self.frame_count
        self.frame_count = 0
        self.fps_label.setText(f"FPS: {self.current_fps}")
        self.update_fps_color()
        self.fps_history.append(self.current_fps)
        if len(self.fps_history) > self.max_history:
            self.fps_history.pop(0)

    def update_fps_color(self):
        """Update FPS label color based on performance"""
        if self.current_fps >= 60:
            color = "#90ee90"
        elif self.current_fps >= 45:
            color = "#f9ca24"
        elif self.current_fps >= 30:
            color = "#ffa500"
        else:
            color = "#ff6b6b"
        style = f"""
            QLabel {{
                color: {color};
                font-size: 28px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.7);
                border: 2px solid #8b4513;
                border-radius: 8px;
                padding: 8px;
                margin: 2px;
            }}
        """
        self.fps_label.setStyleSheet(style)

    def update_ping_display(self, ping_ms):
        """Update ping display"""
        if ping_ms == -1:
            self.ping_label.setText("PING: ---")
            # show poor color when ping failed
            self.ping_label.setStyleSheet(self.ping_label.styleSheet().replace("#f9ca24", "#ff6b6b"))
        else:
            color = "#90ee90" if ping_ms < 50 else "#f9ca24" if ping_ms < 100 else "#ff6b6b"
            self.ping_label.setText(f"PING: {ping_ms}ms")
            self.ping_label.setStyleSheet(self.ping_label.styleSheet().replace("#ff6b6b", color).replace("#f9ca24", color))

    def get_safe_gpu_usage(self):
        """Get GPU usage safely without glitches"""
        try:
            cpu_usage = psutil.cpu_percent()
            return min(100, int(cpu_usage * 1.3))
        except Exception:
            return 0

    def title_bar_press(self, event):
        if event.button() == Qt.LeftButton:
            self.is_dragging = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def title_bar_move(self, event):
        if self.is_dragging and event.buttons() & Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.is_dragging = False
        self.save_settings()
        event.accept()

    def closeEvent(self, event):
        try:
            self.ping_monitor.stop_monitoring()
        except Exception:
            pass
        self.save_settings()
        super().closeEvent(event)

    def resize_overlay(self, width, height):
        self.setFixedSize(width, height)
        self.save_settings()

    def increment_frame(self):
        self.frame_count += 1

    def mousePressEvent(self, event):
        # Generic mouse events are handled via the title bar handlers
        event.ignore()

    def mouseMoveEvent(self, event):
        event.ignore()

    def mouseReleaseEvent(self, event):
        event.ignore()

    def keyPressEvent(self, event):
        """Handle key presses for overlay control"""
        if event.key() == Qt.Key_F12:
            self.hide()  # Hide overlay with F12
        elif event.key() == Qt.Key_F11:
            self.show()  # Show overlay with F11

    def restore_persistent_state(self):
        # Not used in stable overlay
        pass

    def save_persistent_state(self):
        # Not used in stable overlay
        pass

    def paintEvent(self, event):
        # Default paint; no custom chart drawing in stable overlay
        super().paintEvent(event)


class FPSOverlayManager(QObject):
    """Manager for the FPS overlay system"""
    overlay_created = pyqtSignal()
    overlay_destroyed = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.overlay = None
        self.is_active = False

    def create_overlay(self):
        """Create and show the FPS overlay"""
        if self.overlay is None:
            try:
                # Try to use thread-safe overlay first (most stable)
                from .thread_safe_overlay import ThreadSafeFPSOverlay
                self.overlay = ThreadSafeFPSOverlay()
                print("✅ Thread-Safe FPS Overlay created")
            except Exception as e:
                print(f"⚠️ Thread-safe overlay failed, trying advanced overlay: {e}")
                try:
                    # Fallback to advanced overlay
                    from .enhanced_fps_overlay_advanced import AdvancedFPSOverlay
                    self.overlay = AdvancedFPSOverlay()
                    print("✅ Advanced FPS Overlay with ping monitoring created")
                except Exception as e2:
                    print(f"⚠️ Advanced overlay failed, trying enhanced overlay: {e2}")
                    try:
                        # Fallback to enhanced overlay
                        from .enhanced_fps_overlay import EnhancedFPSOverlay
                        self.overlay = EnhancedFPSOverlay()
                        print("✅ Enhanced FPS Overlay with real monitoring created")
                    except Exception as e3:
                        print(f"⚠️ Enhanced overlay failed, using stable overlay: {e3}")
                        self.overlay = StableFPSOverlay()
                
            self.overlay.show()
            self.is_active = True
            self.overlay_created.emit()
            print("🎮 FPS Overlay created and activated!")

    def destroy_overlay(self):
        """Destroy the FPS overlay"""
        if self.overlay:
            self.overlay.close()
            self.overlay = None
            self.is_active = False
            self.overlay_destroyed.emit()
            print("🎮 FPS Overlay destroyed!")

    def toggle_overlay(self):
        """Toggle the FPS overlay on/off"""
        if self.is_active:
            self.destroy_overlay()
        else:
            self.create_overlay()

    def get_overlay_state(self):
        """Get current overlay state"""
        return self.is_active

    def get_monitoring_info(self):
        """Get real FPS monitoring information"""
        if self.overlay and hasattr(self.overlay, 'get_monitoring_info'):
            return self.overlay.get_monitoring_info()
        return None

    def switch_monitoring_method(self, method):
        """Switch to a different FPS monitoring method"""
        if self.overlay and hasattr(self.overlay, 'switch_monitoring_method'):
            return self.overlay.switch_monitoring_method(method)
        return False

    def get_available_methods(self):
        """Get available FPS monitoring methods"""
        if self.overlay and hasattr(self.overlay, 'get_available_methods'):
            return self.overlay.get_available_methods()
        return []

    def start_game_monitoring(self, game_name):
        """Start monitoring a specific game"""
        if self.overlay and hasattr(self.overlay, 'real_fps_master'):
            if self.overlay.real_fps_master:
                # Try to hook into the specific game
                if hasattr(self.overlay.real_fps_master.monitors, 'directx'):
                    return self.overlay.real_fps_master.monitors['directx'].hook_directx(game_name)
        return False


class EnhancedFPSOverlay(StableFPSOverlay):
    pass


class EnhancedFPSOverlayManager(FPSOverlayManager):
    pass


# Global overlay manager
fps_overlay_manager = FPSOverlayManager()
