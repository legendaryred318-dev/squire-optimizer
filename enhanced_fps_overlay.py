from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QMainWindow, QLabel
from src.core.real_fps_master import RealFPSMaster


class EnhancedFPSOverlay(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_fps = 60
        self.setup_window()
        self.setup_ui()
        self.setup_real_fps_monitoring()

    def setup_window(self):
        """Setup window properties"""
        self.setWindowTitle("Squire FPS Overlay")
        self.setFixedSize(300, 100)

        # Window flags for overlay
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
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
        self.fps_label.setGeometry(0, 0, 300, 100)
        self.fps_label.setAlignment(Qt.AlignCenter)
        self.fps_label.setText("\U0001F3AE FPS: --")

        self.update_display(60, "Initializing")

    def setup_real_fps_monitoring(self):
        """Setup real FPS monitoring"""
        try:
            self.real_fps_master = RealFPSMaster()

            # Connect signals - fixed parameter counts
            self.real_fps_master.real_fps_updated.connect(self.on_real_fps_updated)
            self.real_fps_master.monitoring_status_changed.connect(self.on_monitoring_status_changed)

            # Start monitoring
            self.real_fps_master.start_real_monitoring()

            print("\u2705 Real FPS monitoring started")

        except Exception as e:
            print(f"\u274c Real FPS setup failed: {e}")
            self.setup_fallback_monitoring()

    def on_real_fps_updated(self, fps, source):
        """Handle real FPS updates"""
        self.current_fps = fps
        self.update_display(fps, source)

    def on_monitoring_status_changed(self, is_active, method):
        """Handle monitoring status changes"""
        status = "ACTIVE" if is_active else "INACTIVE"
        print(f"\U0001F4CA Monitoring {status} using {method}")

        if not is_active:
            self.fps_label.setText(f"\u274c {method} | FPS: {self.current_fps}")

    def update_display(self, fps, source):
        """Update the FPS display"""
        color = self.get_fps_color(fps)
        icon = self.get_source_icon(source)

        # Update label text and style
        self.fps_label.setText(f"{icon} {source} FPS: {fps}")

        style = f"""
            QLabel {{
                color: {color};
                font-size: 20px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.85);
                border: 2px solid {self.get_border_color(source)};
                border-radius: 12px;
                padding: 12px;
                font-family: 'Segoe UI', Arial, sans-serif;
            }}
        """
        self.fps_label.setStyleSheet(style)

    def get_fps_color(self, fps):
        """Get color based on FPS value"""
        if fps >= 100:
            return "#00ff00"  # Green
        elif fps >= 60:
            return "#ffff00"  # Yellow
        elif fps >= 30:
            return "#ffa500"  # Orange
        else:
            return "#ff0000"  # Red

    def get_source_icon(self, source):
        """Get icon for source"""
        icons = {
            "NVIDIA": "\U0001F3AE",
            "AMD": "\U0001F525",
            "INTEL": "\U0001F4BB",
            "Simulated": "\U0001F504",
        }
        return icons.get(source, "\U0001F4CA")

    def get_border_color(self, source):
        """Get border color based on source"""
        colors = {
            "NVIDIA": "#76b900",  # Green
            "AMD": "#ed1c24",     # Red
            "INTEL": "#0071c5",   # Blue
            "Simulated": "#8b4513",  # Brown
        }
        return colors.get(source, "#8b4513")

    def setup_fallback_monitoring(self):
        """Fallback to simulated FPS"""
        self.fallback_timer = QTimer()
        self.fallback_timer.timeout.connect(self.update_fallback_fps)
        self.fallback_timer.start(1000)
        self.update_display(60, "Simulated")
        print("\U0001F504 Using fallback FPS monitoring")

    def update_fallback_fps(self):
        """Update fallback FPS"""
        import random
        # Simulate realistic FPS changes
        change = random.randint(-5, 5)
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
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.stop_monitoring()
        if hasattr(self, 'fallback_timer'):
            self.fallback_timer.stop()
        super().closeEvent(event)
