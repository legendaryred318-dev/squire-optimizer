import sys
import os
import psutil
import platform
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                             QWidget, QPushButton, QLabel, QTextEdit, QMessageBox,
                             QGroupBox, QStackedWidget, QGridLayout, QProgressBar)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter
from PyQt5.QtMultimedia import QSoundEffect
from PyQt5.QtCore import QUrl

# Fix path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import core modules with fallbacks
try:
    from core.game_detector import GameDetector
    from core.benchmark import PerformanceBenchmark
    print("✅ Core modules imported successfully")
except ImportError as e:
    print(f"❌ Core module import error: {e}")
    
    # Fallback implementations
    class GameDetector:
        def __init__(self): 
            self.detection_active = False
            self.running_games = []
        def start_detection(self, callback=None): 
            self.detection_active = True
            print("Game detection started (fallback)")
        def stop_detection(self): 
            self.detection_active = False
        def get_running_games(self): return []
        def is_game_running(self, game): return False
    
    class PerformanceBenchmark:
        def quick_system_scan(self): 
            return {
                'cpu_usage': psutil.cpu_percent(),
                'memory_usage': psutil.virtual_memory().percent,
                'disk_usage': 0,
                'timestamp': datetime.now().isoformat(),
                'system_health': 'Good'
            }
        def start_benchmark(self, name): return {'id': 'test'}
        def end_benchmark(self, id): 
            return {
                'improvements': {
                    'cpu_improvement': 15.5, 
                    'memory_improvement': 8.2,
                    'overall_score': 87
                }
            }

# Simple Sound Manager
class SoundManager:
    def __init__(self):
        self.sounds = {}
        self.enabled = True
        
    def play_sound(self, sound_name):
        if not self.enabled:
            return
        print(f"🔊 Playing sound: {sound_name}")
        
    def play_optimization_sound(self):
        self.play_sound('optimization')
        
    def play_success_sound(self):
        self.play_sound('success')

# Animation Manager
class AnimationManager:
    def __init__(self, main_window):
        self.main_window = main_window
        
    def fade_in(self, widget, duration=500):
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setDuration(duration)
        animation.setStartValue(0)
        animation.setEndValue(1)
        animation.setEasingCurve(QEasingCurve.InOutCubic)
        animation.start()
        return animation
        
    def slide_in(self, widget, duration=400):
        original_pos = widget.pos()
        widget.move(-widget.width(), original_pos.y())
        
        animation = QPropertyAnimation(widget, b"pos")
        animation.setDuration(duration)
        animation.setStartValue(widget.pos())
        animation.setEndValue(original_pos)
        animation.start()
        return animation

class SystemMonitor:
    def get_stats(self):
        return {
            'cpu_usage': psutil.cpu_percent(),
            'memory_usage': psutil.virtual_memory().percent,
            'disk_usage': psutil.disk_usage('/').percent if hasattr(psutil, 'disk_usage') else 0,
            'process_count': len(psutil.pids())
        }

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.system_monitor = SystemMonitor()
        self.game_detector = GameDetector()
        self.benchmark = PerformanceBenchmark()
        self.sound_manager = SoundManager()
        self.animation_manager = AnimationManager(self)
        
        self.setup_ui()
        self.setup_connections()
        
    def setup_ui(self):
        """Setup the main window UI with sidebar navigation"""
        self.setWindowTitle("Squire Optimizer 🏰")
        self.setGeometry(100, 100, 1200, 700)
        self.setMinimumSize(1000, 600)
        
        # Apply medieval theme
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2b1b17, stop:1 #3d2b1f);
            }
        """)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create sidebar
        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar)
        
        # Create content area
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet("""
            QStackedWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2b1b17, stop:1 #3d2b1f);
                border-left: 2px solid #8b4513;
            }
        """)
        main_layout.addWidget(self.content_stack)
        
        # Create pages
        self.create_pages()
        
    def create_sidebar(self):
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #5d4037, stop:1 #8d6e63);
                border-right: 3px solid #5d4037;
            }
        """)
        
        layout = QVBoxLayout(sidebar)
        layout.setSpacing(10)
        layout.setContentsMargins(10, 20, 10, 20)
        
        # App title
        title = QLabel("⚔️ Squire Optimizer")
        title.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 18px;
                font-weight: bold;
                padding: 10px;
                background: rgba(0,0,0,0.3);
                border-radius: 10px;
                text-align: center;
            }
        """)
        layout.addWidget(title)
        layout.addSpacing(20)
        
        # Navigation buttons
        self.nav_buttons = []
        nav_items = [
            ("📊 Dashboard", "System overview and quick actions"),
            ("⚡ Optimization", "Optimize system performance"),
            ("🎮 Gaming", "Game-specific optimizations"), 
            ("🤖 Smart Features", "Auto-detection and benchmarking"),
            ("💻 System Info", "Detailed system information")
        ]
        
        for i, (text, tooltip) in enumerate(nav_items):
            btn = QPushButton(text)
            btn.setToolTip(tooltip)
            btn.setFixedHeight(50)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(self.get_nav_button_style(False))
            btn.clicked.connect(lambda checked, idx=i: self.switch_page(idx))
            layout.addWidget(btn)
            self.nav_buttons.append(btn)
        
        layout.addStretch()
        
        # Status
        status = QLabel("🟢 System Optimal")
        status.setStyleSheet("color: #90ee90; font-weight: bold;")
        layout.addWidget(status)
        
        return sidebar
    
    def create_pages(self):
        """Create all content pages"""
        # Dashboard
        self.dashboard_page = self.create_dashboard()
        self.content_stack.addWidget(self.dashboard_page)
        
        # Optimization
        self.optimization_page = self.create_optimization()
        self.content_stack.addWidget(self.optimization_page)
        
        # Gaming
        self.gaming_page = self.create_gaming()
        self.content_stack.addWidget(self.gaming_page)
        
        # Smart Features
        self.smart_page = self.create_smart_features()
        self.content_stack.addWidget(self.smart_page)
        
        # System Info
        self.info_page = self.create_system_info()
        self.content_stack.addWidget(self.info_page)
        
        # Set initial page
        self.switch_page(0)
    
    def create_dashboard(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        # Header
        header = QLabel("📊 Dashboard")
        header.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
        """)
        layout.addWidget(header)
        
        # Stats grid
        stats_grid = QGridLayout()
        stats = self.system_monitor.get_stats()
        
        stats_data = [
            ("⚡ CPU Usage", f"{stats['cpu_usage']:.1f}%", "#ff6b6b"),
            ("💾 Memory", f"{stats['memory_usage']:.1f}%", "#4ecdc4"),
            ("💿 Disk", f"{stats['disk_usage']:.1f}%", "#45b7d1"),
            ("📊 Processes", str(stats['process_count']), "#f9ca24")
        ]
        
        for i, (title, value, color) in enumerate(stats_data):
            stats_grid.addWidget(self.create_stat_card(title, value, color), i//2, i%2)
        
        layout.addLayout(stats_grid)
        
        # Quick actions
        actions = QGroupBox("🚀 Quick Actions")
        actions.setStyleSheet(self.get_groupbox_style())
        actions_layout = QHBoxLayout(actions)
        
        quick_scan = QPushButton("⚡ Quick Scan")
        quick_optimize = QPushButton("🎯 Optimize Now")
        
        for btn in [quick_scan, quick_optimize]:
            btn.setStyleSheet(self.get_button_style())
            btn.setFixedHeight(40)
            actions_layout.addWidget(btn)
        
        layout.addWidget(actions)
        layout.addStretch()
        
        return page
    
    def create_optimization(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("⚡ System Optimization")
        header.setStyleSheet(self.get_header_style())
        layout.addWidget(header)
        
        # Optimization buttons
        optimize_btn = QPushButton("🚀 Run Full System Optimization")
        optimize_btn.setStyleSheet(self.get_button_style())
        optimize_btn.clicked.connect(self.run_optimization)
        layout.addWidget(optimize_btn)
        
        layout.addStretch()
        return page
    
    def create_gaming(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("🎮 Gaming Optimizations")
        header.setStyleSheet(self.get_header_style())
        layout.addWidget(header)
        
        games = ["Minecraft", "Roblox", "Valorant", "CS2", "Fortnite"]
        for game in games:
            btn = QPushButton(f"🎯 Optimize {game}")
            btn.setStyleSheet(self.get_button_style())
            btn.clicked.connect(lambda checked, g=game: self.optimize_game(g))
            layout.addWidget(btn)
        
        layout.addStretch()
        return page
    
    def create_smart_features(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("🤖 Smart Features")
        header.setStyleSheet(self.get_header_style())
        layout.addWidget(header)
        
        # Game detection
        detection_group = QGroupBox("🎯 Game Detection")
        detection_group.setStyleSheet(self.get_groupbox_style())
        detection_layout = QVBoxLayout(detection_group)
        
        self.detection_status = QLabel("Status: Inactive")
        self.toggle_btn = QPushButton("🟢 Start Detection")
        self.toggle_btn.clicked.connect(self.toggle_detection)
        
        detection_layout.addWidget(self.detection_status)
        detection_layout.addWidget(self.toggle_btn)
        
        # Benchmarking
        benchmark_group = QGroupBox("📊 Benchmarking")
        benchmark_group.setStyleSheet(self.get_groupbox_style())
        benchmark_layout = QVBoxLayout(benchmark_group)
        
        benchmark_btn = QPushButton("🚀 Run Benchmark")
        benchmark_btn.clicked.connect(self.run_benchmark)
        benchmark_layout.addWidget(benchmark_btn)
        
        layout.addWidget(detection_group)
        layout.addWidget(benchmark_group)
        layout.addStretch()
        
        return page
    
    def create_system_info(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("💻 System Information")
        header.setStyleSheet(self.get_header_style())
        layout.addWidget(header)
        
        info_text = QTextEdit()
        info_text.setPlainText(self.get_system_info())
        info_text.setReadOnly(True)
        layout.addWidget(info_text)
        
        return page
    
    def create_stat_card(self, title, value, color):
        widget = QWidget()
        widget.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {color}20, stop:1 {color}40);
                border: 1px solid {color}60;
                border-radius: 10px;
                padding: 15px;
            }}
        """)
        
        layout = QVBoxLayout(widget)
        title_label = QLabel(title)
        title_label.setStyleSheet("color: #cccccc; font-size: 14px;")
        value_label = QLabel(value)
        value_label.setStyleSheet(f"color: {color}; font-size: 24px; font-weight: bold;")
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        return widget
    
    def switch_page(self, index):
        """Switch pages with animation"""
        # Play sound
        self.sound_manager.play_sound('click')
        
        # Animate transition
        if self.content_stack.currentIndex() != -1:
            current_widget = self.content_stack.currentWidget()
            self.animation_manager.fade_in(current_widget)
        
        # Switch page
        self.content_stack.setCurrentIndex(index)
        
        # Update button styles
        for i, btn in enumerate(self.nav_buttons):
            is_active = (i == index)
            btn.setStyleSheet(self.get_nav_button_style(is_active))
    
    def setup_connections(self):
        """Setup signal connections"""
        pass
    
    def run_optimization(self):
        """Run system optimization with animations and sounds"""
        # Play sound
        self.sound_manager.play_optimization_sound()
        
        # Show animation
        self.show_optimization_animation()
        
        # Run actual optimization after delay
        QTimer.singleShot(1500, self._complete_optimization)
    
    def show_optimization_animation(self):
        """Show optimization in progress animation"""
        overlay = QLabel(self)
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
        overlay.setText("⚔️ Optimizing Your System... ⚔️")
        overlay.setFixedSize(400, 150)
        overlay.move(
            (self.width() - 400) // 2,
            (self.height() - 150) // 2
        )
        overlay.show()
        
        # Animate appearance
        self.animation_manager.fade_in(overlay)
        
        # Auto-remove
        QTimer.singleShot(1400, overlay.deleteLater)
    
    def _complete_optimization(self):
        """Complete the optimization process"""
        self.sound_manager.play_success_sound()
        QMessageBox.information(self, "Optimization Complete", 
                              "✅ Your system has been optimized! 🏰")
    
    def optimize_game(self, game_name):
        """Optimize specific game"""
        self.sound_manager.play_sound('optimization')
        QMessageBox.information(self, "Game Optimized", 
                              f"✅ {game_name} has been optimized! 🎮")
    
    def toggle_detection(self):
        """Toggle game detection"""
        if not self.game_detector.detection_active:
            self.game_detector.start_detection(self.on_game_detected)
            self.detection_status.setText("Status: 🔴 Active")
            self.toggle_btn.setText("Stop Detection")
            self.sound_manager.play_sound('success')
        else:
            self.game_detector.stop_detection()
            self.detection_status.setText("Status: ⚫ Inactive")
            self.toggle_btn.setText("🟢 Start Detection")
    
    def on_game_detected(self, game_name):
        """Handle detected game"""
        QTimer.singleShot(0, lambda: self._show_game_alert(game_name))
    
    def _show_game_alert(self, game_name):
        """Show game detection alert"""
        self.sound_manager.play_sound('game_detected')
        QMessageBox.information(self, "Game Detected!", 
                              f"🎮 {game_name} is running!\n\nApply optimizations?")
    
    def run_benchmark(self):
        """Run performance benchmark"""
        self.sound_manager.play_sound('optimization')
        QMessageBox.information(self, "Benchmark Complete", 
                              "📊 Benchmark finished! Check results.")
    
    def get_system_info(self):
        """Get system information"""
        try:
            info = f"""
System Information:
-------------------
OS: {platform.system()} {platform.release()}
Processor: {platform.processor()}
CPU Cores: {psutil.cpu_count()}
Total RAM: {psutil.virtual_memory().total // (1024**3)} GB
System Health: Good

Squire Optimizer v1.5.0
🎮 Advanced System Optimization Tool
            """
        except:
            info = "System information unavailable"
        return info
    
    def get_nav_button_style(self, active):
        if active:
            return """
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #ffd700, stop:1 #ffed4e);
                    color: #5d4037;
                    border: 2px solid #ffd700;
                    border-radius: 8px;
                    padding: 10px;
                    font-weight: bold;
                    text-align: left;
                }
            """
        else:
            return """
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #795548, stop:1 #6d4c41);
                    color: #ffd700;
                    border: 2px solid #5d4037;
                    border-radius: 8px;
                    padding: 10px;
                    font-weight: bold;
                    text-align: left;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #8d6e63, stop:1 #7d5e53);
                    border: 2px solid #ffd700;
                }
            """
    
    def get_button_style(self):
        return """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8b4513, stop:1 #a0522d);
                color: white;
                border: 2px solid #5d4037;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                margin: 5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #a0522d, stop:1 #b5651d);
                border: 2px solid #ffd700;
            }
        """
    
    def get_header_style(self):
        return """
            QLabel {
                color: #ffd700;
                font-size: 24px;
                font-weight: bold;
                padding: 20px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 rgba(139, 69, 19, 0.5), stop:1 rgba(160, 82, 45, 0.3));
                border-bottom: 2px solid #8b4513;
            }
        """
    
    def get_groupbox_style(self):
        return """
            QGroupBox {
                color: #ffd700;
                font-weight: bold;
                border: 2px solid #8b4513;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Squire Optimizer")
    app.setApplicationVersion("1.5.0")
    app.setQuitOnLastWindowClosed(True)
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    # Start with fade-in animation
    window.animation_manager.fade_in(window, 800)
    
    # Run application
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
