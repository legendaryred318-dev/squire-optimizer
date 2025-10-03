from PyQt5.QtCore import QPropertyAnimation, QEasingCurve, QTimer
from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt


class MedievalAnimations:
    def __init__(self, main_window):
        self.main_window = main_window
        print("🎬 Animation system initialized")
    
    def fade_in_widget(self, widget, duration=500):
        """Fade in a widget"""
        try:
            animation = QPropertyAnimation(widget, b"windowOpacity")
            animation.setDuration(duration)
            animation.setStartValue(0.0)
            animation.setEndValue(1.0)
            animation.setEasingCurve(QEasingCurve.OutCubic)
            animation.start()
            return animation
        except:
            widget.show()
            return None
    
    def fade_out_widget(self, widget, duration=300):
        """Fade out a widget"""
        try:
            animation = QPropertyAnimation(widget, b"windowOpacity")
            animation.setDuration(duration)
            animation.setStartValue(1.0)
            animation.setEndValue(0.0)
            animation.setEasingCurve(QEasingCurve.OutCubic)
            animation.start()
            
            # Hide widget after animation
            QTimer.singleShot(duration, widget.hide)
            return animation
        except:
            widget.hide()
            return None
    
    def show_optimization_animation(self, message="Optimizing your system..."):
        """Show optimization animation"""
        try:
            overlay = QLabel(self.main_window)
            overlay.setStyleSheet("""
                QLabel {
                    background: rgba(139, 69, 19, 0.95);
                    border: 3px solid #ffd700;
                    border-radius: 15px;
                    color: #ffd700;
                    font-size: 18px;
                    font-weight: bold;
                    padding: 30px;
                }
            """)
            overlay.setAlignment(Qt.AlignCenter)
            overlay.setText(f"⚔️ {message} ⚔️")
            overlay.setFixedSize(400, 150)
            overlay.move(
                (self.main_window.width() - 400) // 2,
                (self.main_window.height() - 150) // 2
            )
            overlay.setWindowOpacity(0.0)
            overlay.show()
            
            # Animate in
            self.fade_in_widget(overlay, 500)
            
            # Auto-remove after delay
            QTimer.singleShot(2000, overlay.deleteLater)
            return overlay
        except Exception as e:
            print(f"Animation error: {e}")
            return None
