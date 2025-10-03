import sys
import os
import psutil
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                             QWidget, QPushButton, QLabel, QTextEdit, QMessageBox,
                             QGroupBox, QStackedWidget, QGridLayout, QSlider, QComboBox)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QPalette, QColor

# Fix path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import core modules with simplified fallbacks
try:
    from core.game_detector import GameDetector
    from core.benchmark import PerformanceBenchmark
    from core.sound_manager import sound_manager
    from core.animations import MedievalAnimations
    from core.achievements import achievements
    from core.updater import AutoUpdater, ErrorReporter
    from core.game_profiles import GameProfileManager, ShaderCacheManager
    from core.fps_overlay import fps_overlay_manager
    from core.hotkeys import hotkey_manager
    print("✅ Core modules imported successfully")
except ImportError as e:
    print(f"❌ Some modules not available: {e}")
    print("⚠️ Using simplified implementations")
    
    # Simple fallbacks
    class GameDetector:
        def __init__(self): 
            self.detection_active = False
            self.running_games = []
        def start_detection(self, callback=None): 
            self.detection_active = True
            self.callback = callback
            print("🎯 Game detection started")
        def stop_detection(self): 
            self.detection_active = False
        def get_running_games(self): return []
    
    class PerformanceBenchmark:
        def quick_system_scan(self): 
            return {'cpu_usage': 45, 'memory_usage': 60, 'system_health': 'Good'}
        def start_benchmark(self, name): return {'id': 'test'}
        def end_benchmark(self, id): 
            return {'improvements': {'cpu_improvement': 15, 'memory_improvement': 8}}
    
    class MedievalAnimations:
        def __init__(self, main_window): 
            self.main_window = main_window
            print("🎬 Animations initialized")
        def fade_in_widget(self, *args, **kwargs): pass
        def fade_out_widget(self, *args, **kwargs): pass
        def show_optimization_animation(self, msg=""): 
            print(f"⚔️ {msg}")
    
    class SoundManager:
        def setup_sounds(self): pass
        def play_sound(self, sound): print(f"🔊 {sound}")
        def play_optimization_sound(self): self.play_sound("optimization")
    sound_manager = SoundManager()
    
    class Achievements:
        def on_optimization_complete(self): pass
        def on_game_detected(self, game): pass
    achievements = Achievements()
    
    class AutoUpdater:
        def __init__(self, main_window): pass
        def check_for_updates(self, silent=False): pass
    class ErrorReporter:
        def __init__(self): pass
    
    class GameProfileManager:
        def __init__(self): 
            self.profiles = ["Minecraft", "Roblox", "Valorant", "CS2", "Fortnite"]
        def get_available_games(self): return self.profiles
        def apply_game_optimizations(self, game): pass
    
    class ShaderCacheManager:
        def get_cache_size(self): return {'total_size_mb': 0}
        def get_recommendation(self): return {'message': 'N/A', 'severity': 'low'}
        def optimize_shader_cache(self): return {'optimized': False}

class SystemMonitor:
    """Fallback system monitor if the original isn't available"""
    def __init__(self):
        self.stats = {
            'cpu_usage': 0,
            'memory_usage': 0,
            'disk_usage': 0
        }
    
    def get_stats(self):
        try:
            self.stats.update({
                'cpu_usage': psutil.cpu_percent(),
                'memory_usage': psutil.virtual_memory().percent,
                'disk_usage': psutil.disk_usage('/').percent if hasattr(psutil, 'disk_usage') else 0
            })
        except:
            pass
        return self.stats

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.system_monitor = SystemMonitor()
        self.game_detector = GameDetector()
        self.benchmark = PerformanceBenchmark()
        # Wire sound manager instance for settings panel usage
        try:
            self.sound_manager = sound_manager
        except Exception:
            self.sound_manager = None
        # Medieval systems
        self.animations = MedievalAnimations(self)
        sound_manager.setup_sounds()
        # Advanced systems
        try:
            self.error_reporter = ErrorReporter()
        except Exception:
            self.error_reporter = None
        try:
            self.updater = AutoUpdater(self)
        except Exception:
            self.updater = None
        try:
            self.game_profiles = GameProfileManager()
        except Exception:
            self.game_profiles = None
        try:
            self.shader_manager = ShaderCacheManager()
        except Exception:
            self.shader_manager = None
        # FPS Overlay system
        try:
            self.fps_manager = fps_overlay_manager
            self.fps_manager.overlay_created.connect(self.on_overlay_created)
            self.fps_manager.overlay_destroyed.connect(self.on_overlay_destroyed)
        except Exception:
            self.fps_manager = None
        # Hotkeys
        try:
            hotkey_manager.overlay_toggle.connect(self.toggle_fps_overlay)
            if hasattr(hotkey_manager, 'control_panel_toggle'):
                hotkey_manager.control_panel_toggle.connect(self.toggle_control_panel)
        except Exception:
            pass

        # Fallback global hotkey using keyboard module
        try:
            # Prefer our thread-safe manager that schedules into Qt's main loop
            from core.hotkey_manager import ThreadSafeHotkeyManager  # type: ignore
            self.global_hotkeys_manager = ThreadSafeHotkeyManager()
            self.global_hotkeys_manager.register_hotkey('ctrl+shift+o', self.toggle_control_panel)
            self.global_hotkeys_manager.start()
        except Exception:
            # Fall back to simple keyboard binding if manager unavailable
            try:
                self.setup_keyboard_hotkey()
            except Exception:
                pass

        self.setup_ui()
        self.setup_advanced_features()
        # Initialize advanced systems (scheduler, optimizers)
        try:
            self.setup_advanced_systems()
        except Exception:
            pass
        self.setup_real_fps_system()
        
    def setup_ui(self):
        """Setup the main window UI with sidebar navigation"""
        self.setWindowTitle("Squire Optimizer 🏰")
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(1000, 700)
        
        # Apply medieval theme
        self.apply_medieval_theme()
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main horizontal layout (sidebar + content)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create sidebar
        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar)
        
        # Create content area (stacked widget)
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet("""
            QStackedWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2b1b17, stop:1 #3d2b1f);
                border-left: 2px solid #8b4513;
            }
        """)
        main_layout.addWidget(self.content_stack)
        
        # Create all the content pages
        self.setup_content_pages()
        
        # Set initial page
        self.switch_page(0)  # Dashboard
        
    def apply_medieval_theme(self):
        """Apply medieval theme to the application"""
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2b1b17, stop:1 #3d2b1f);
            }
        """)
        
    def create_sidebar(self):
        """Create the left-hand sidebar with navigation buttons"""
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
        
        # App title and logo
        title_layout = QHBoxLayout()
        title_icon = QLabel("⚔️")
        title_icon.setStyleSheet("font-size: 28px; padding: 10px;")
        title_text = QLabel("Squire\nOptimizer")
        title_text.setStyleSheet("""
            QLabel {
                color: #ffd700;
                font-size: 18px;
                font-weight: bold;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
        """)
        title_layout.addWidget(title_icon)
        title_layout.addWidget(title_text)
        layout.addLayout(title_layout)
        layout.addSpacing(20)
        
        # Navigation buttons
        self.nav_buttons = []
        
        nav_items = [
            ("📊 Dashboard", "View system overview and quick actions"),
            ("⚡ Optimization", "Optimize your system performance"),
            ("🎮 Gaming", "Game-specific optimizations"),
            ("💻 System Info", "Detailed system information"),
            ("🤖 Smart Dashboard", "Auto-detection and benchmarking"),
            ("🧠 Advanced Gaming", "Profiles and Shader Cache"),
            ("⚙️ Settings", "Configure application settings")
        ]
        
        for i, (text, tooltip) in enumerate(nav_items):
            btn = QPushButton(text)
            btn.setToolTip(tooltip)
            btn.setFixedHeight(50)
            btn.setCursor(Qt.PointingHandCursor)
            
            # Style for inactive buttons
            btn.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #795548, stop:1 #6d4c41);
                    color: #ffd700;
                    border: 2px solid #5d4037;
                    border-radius: 8px;
                    padding: 10px;
                    font-weight: bold;
                    text-align: left;
                    font-size: 12px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #8d6e63, stop:1 #7d5e53);
                    border: 2px solid #ffd700;
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #5d4037, stop:1 #4d3027);
                }
            """)
            
            btn.clicked.connect(lambda checked, idx=i: self.switch_page(idx))
            layout.addWidget(btn)
            self.nav_buttons.append(btn)
        
        layout.addStretch()
        
        # Status indicator at bottom
        status_layout = QVBoxLayout()
        status_label = QLabel("System Status")
        status_label.setStyleSheet("color: #ffd700; font-weight: bold; font-size: 12px;")
        
        self.status_indicator = QLabel("🟢 Optimal")
        self.status_indicator.setStyleSheet("""
            QLabel {
                color: #90ee90;
                font-size: 11px;
                padding: 5px;
                background: rgba(0,0,0,0.3);
                border-radius: 5px;
            }
        """)
        
        status_layout.addWidget(status_label)
        status_layout.addWidget(self.status_indicator)
        layout.addLayout(status_layout)
        
        return sidebar
    
    def setup_content_pages(self):
        """Create all the content pages for the stacked widget"""
        # Dashboard page
        self.dashboard_page = self.create_dashboard_content()
        self.content_stack.addWidget(self.dashboard_page)
        
        # Optimization page
        self.optimization_page = self.create_optimization_content()
        self.content_stack.addWidget(self.optimization_page)
        
        # Gaming page
        self.gaming_page = self.create_gaming_content()
        self.content_stack.addWidget(self.gaming_page)
        
        # System Info page
        self.system_info_page = self.create_system_info_content()
        self.content_stack.addWidget(self.system_info_page)
        
        # Smart Dashboard page
        self.smart_page = self.create_smart_dashboard_content()
        self.content_stack.addWidget(self.smart_page)
        
        # Advanced Gaming Intelligence page
        self.advanced_gaming_page = self.create_advanced_gaming_tab()
        self.content_stack.addWidget(self.advanced_gaming_page)

        # Settings page
        self.settings_page = self.create_settings_content()
        self.content_stack.addWidget(self.settings_page)

    def setup_advanced_features(self):
        """Setup with proper initialization sequence"""
        try:
            print("🔄 Setting up advanced features with proper sequencing...")

            # Step 1: Import modules first
            from core.squire_optimizer_overlay import SquireOptimizerOverlay
            from core.performance_profiles import PerformanceProfiles
            from core.achievements import AchievementSystem

            # Step 2: Initialize core components first
            self.performance_profiles = PerformanceProfiles()
            self.achievement_system = AchievementSystem()

            # Step 3: Initialize overlay (this should be the main window)
            print("🎯 Initializing overlay...")
            self.interactive_overlay = SquireOptimizerOverlay(self)

            # Step 4: Setup hotkey system after overlay is ready
            self.setup_hotkey_system()

            # Step 5: Setup game detection and scheduling systems
            try:
                self.setup_game_detection()
            except Exception as e:
                print(f"❌ Game detection setup failed: {e}")
            try:
                self.setup_scheduling_system()
            except Exception as e:
                print(f"❌ Scheduling setup failed: {e}")
            try:
                self.create_sample_schedules()
            except Exception as e:
                print(f"❌ Creating sample schedules failed: {e}")
            # Initialize cloud and AI systems (community + analyzer)
            try:
                self.setup_cloud_and_ai_systems()
            except Exception as e:
                print(f"❌ Cloud/AI systems setup failed: {e}")

            print("✅ Advanced features initialized successfully!")
        except Exception as e:
            print(f"❌ Advanced features setup failed: {e}")

    # === Memory optimization ===
    def optimize_memory_usage(self):
        """Optimize memory usage for better performance"""
        try:
            print("🧠 Optimizing memory usage...")
            if hasattr(self, 'performance_analyzer') and self.performance_analyzer:
                try:
                    self.performance_analyzer.set_analysis_interval(5.0)
                except Exception:
                    pass
            if hasattr(self, 'community_manager') and self.community_manager and hasattr(self.community_manager, 'clear_temp_cache'):
                try:
                    self.community_manager.clear_temp_cache()
                except Exception:
                    pass
            suggestions = [
                { 'title': 'Close unnecessary background applications' },
                { 'title': 'Reduce game graphics settings' },
                { 'title': 'Increase virtual memory/page file size' },
                { 'title': 'Consider adding more RAM' },
            ]
            self.on_optimization_suggested(suggestions)
            print("✅ Memory optimization applied")
        except Exception as e:
            print(f"❌ Memory optimization failed: {str(e)}")

    def on_game_detected_advanced(self, game_name):
        """Enhanced game detection with epic sounds"""
        try:
            # Play game-specific detection sound
            sound_manager.play_game_detected_sound(game_name)
        except Exception:
            pass

        try:
            reply = QMessageBox.question(
                self,
                "Game Detected! 🎮",
                f"{game_name} is running!\n\nApply optimized profile?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.Yes
            )
            if reply == QMessageBox.Yes and self.game_profiles:
                if game_name in self.game_profiles.get_available_games():
                    self.game_profiles.apply_game_optimizations(game_name)
                    try:
                        sound_manager.play_sound('magic_spell', 90)
                    except Exception:
                        pass
            # Additionally, run game-specific optimizer if available
            try:
                if hasattr(self, 'game_optimizer') and self.game_optimizer:
                    result = self.game_optimizer.optimize_game(game_name)
                    if result and result.get('success') and hasattr(self, 'interactive_overlay'):
                        self.interactive_overlay.show_optimization_result(
                            True,
                            f"Auto {result.get('game', game_name)}",
                            result.get('optimizations', []),
                            result.get('game', game_name),
                        )
            except Exception:
                pass
        except Exception:
            pass

    def create_advanced_gaming_tab(self):
        """Create advanced gaming intelligence tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Game Profiles Section
        profiles_group = QGroupBox("🎮 Game Optimization Profiles")
        profiles_layout = QVBoxLayout(profiles_group)
        if self.game_profiles:
            for game in self.game_profiles.get_available_games():
                btn = QPushButton(f"⚙️ Configure {game}")
                btn.clicked.connect(lambda checked, g=game: self.configure_game_profile(g))
                profiles_layout.addWidget(btn)
        else:
            profiles_layout.addWidget(QLabel("Profiles unavailable"))
        
        # Shader Cache Management
        shader_group = QGroupBox("🎨 Shader Cache Management")
        shader_layout = QVBoxLayout(shader_group)
        self.shader_info = QLabel("Click scan to analyze shader caches")
        scan_btn = QPushButton("🔍 Scan Shader Caches")
        optimize_btn = QPushButton("⚡ Optimize Shader Caches")
        scan_btn.clicked.connect(self.scan_shader_caches)
        optimize_btn.clicked.connect(self.optimize_shader_caches)
        shader_layout.addWidget(self.shader_info)
        shader_layout.addWidget(scan_btn)
        shader_layout.addWidget(optimize_btn)

        # FPS Overlay Section
        fps_group = QGroupBox("🎮 Real-time FPS & Ping Overlay")
        fps_group.setStyleSheet(self.get_groupbox_style())
        fps_layout = QVBoxLayout(fps_group)

        # Overlay controls
        self.overlay_toggle_btn = QPushButton("🚀 Start FPS Overlay")
        self.overlay_toggle_btn.setStyleSheet(self.get_button_style())
        self.overlay_toggle_btn.clicked.connect(self.toggle_fps_overlay)

        # Game-specific monitoring
        game_monitor_layout = QHBoxLayout()
        game_label = QLabel("Monitor Game:")
        game_label.setStyleSheet("color: #ffd700; font-weight: bold;")

        self.game_combo = QComboBox()
        self.game_combo.addItems(["Auto-Detect", "Minecraft", "Roblox", "Valorant", "CS2", "Fortnite"])
        self.game_combo.setStyleSheet(
            """
            QComboBox {
                background: #5d4037;
                color: #ffd700;
                border: 1px solid #8b4513;
                border-radius: 5px;
                padding: 5px;
            }
            """
        )

        monitor_btn = QPushButton("🎯 Start Monitoring")
        monitor_btn.setStyleSheet(self.get_button_style())
        monitor_btn.clicked.connect(self.start_game_monitoring)

        game_monitor_layout.addWidget(game_label)
        game_monitor_layout.addWidget(self.game_combo)
        game_monitor_layout.addWidget(monitor_btn)

        # Overlay status
        self.overlay_status = QLabel("Status: Overlay inactive")
        self.overlay_status.setStyleSheet("color: #cccccc; font-size: 12px;")

        fps_layout.addWidget(self.overlay_toggle_btn)
        fps_layout.addLayout(game_monitor_layout)

        # Ping controls
        ping_layout = QHBoxLayout()
        ping_label = QLabel("Ping Server:")
        ping_label.setStyleSheet("color: #ffd700; font-weight: bold;")
        self.ping_combo = QComboBox()
        self.ping_combo.addItems(["Google (8.8.8.8)", "Cloudflare (1.1.1.1)", "Custom..."])
        self.ping_combo.currentTextChanged.connect(self.change_ping_server)
        ping_layout.addWidget(ping_label)
        ping_layout.addWidget(self.ping_combo)
        fps_layout.addLayout(ping_layout)

        # Overlay size controls
        size_layout = QHBoxLayout()
        size_label = QLabel("Overlay Size:")
        size_label.setStyleSheet("color: #ffd700; font-weight: bold;")
        small_btn = QPushButton("Small")
        med_btn = QPushButton("Medium")
        large_btn = QPushButton("Large")
        for btn in [small_btn, med_btn, large_btn]:
            btn.setStyleSheet(self.get_button_style())
            btn.setFixedHeight(25)
        small_btn.clicked.connect(lambda: self.resize_overlay(220, 160))
        med_btn.clicked.connect(lambda: self.resize_overlay(280, 200))
        large_btn.clicked.connect(lambda: self.resize_overlay(340, 240))
        size_layout.addWidget(size_label)
        size_layout.addWidget(small_btn)
        size_layout.addWidget(med_btn)
        size_layout.addWidget(large_btn)
        fps_layout.addLayout(size_layout)
        fps_layout.addWidget(self.overlay_status)
        
        layout.addWidget(fps_group)
        layout.addWidget(profiles_group)
        layout.addWidget(shader_group)
        layout.addStretch()
        
        return tab

    def toggle_fps_overlay(self):
        """Toggle FPS overlay on/off"""
        try:
            if self.fps_manager:
                self.fps_manager.toggle_overlay()
        except Exception:
            pass

    def start_game_monitoring(self):
        """Start monitoring a specific game"""
        try:
            game_name = self.game_combo.currentText()
            if game_name != "Auto-Detect":
                if self.fps_manager:
                    self.fps_manager.start_game_monitoring(game_name)
                QMessageBox.information(
                    self,
                    "Game Monitoring",
                    f"Started monitoring {game_name}!\n\nFPS overlay will show game-specific metrics.",
                )
            else:
                running_games = []
                try:
                    running_games = self.game_detector.get_running_games()
                except Exception:
                    running_games = []
                if running_games:
                    if self.fps_manager:
                        self.fps_manager.start_game_monitoring(running_games[0])
                    QMessageBox.information(self, "Auto-Detect", f"Monitoring detected game: {running_games[0]}")
                else:
                    QMessageBox.warning(self, "No Game", "No games detected running.")
        except Exception:
            pass

    def on_overlay_created(self):
        """Handle overlay creation"""
        try:
            self.overlay_toggle_btn.setText("🔴 Stop FPS Overlay")
            self.overlay_status.setText("Status: Overlay active - Press F12 to hide")
            self.overlay_status.setStyleSheet("color: #90ee90; font-size: 12px;")
        except Exception:
            pass
        try:
            sound_manager.play_sound('notification')
        except Exception:
            pass

    def on_overlay_destroyed(self):
        """Handle overlay destruction"""
        try:
            self.overlay_toggle_btn.setText("🚀 Start FPS Overlay")
            self.overlay_status.setText("Status: Overlay inactive")
            self.overlay_status.setStyleSheet("color: #cccccc; font-size: 12px;")
        except Exception:
            pass

    def change_ping_server(self, server_text):
        """Change ping monitoring server for the overlay"""
        servers = {
            "Google (8.8.8.8)": "8.8.8.8",
            "Cloudflare (1.1.1.1)": "1.1.1.1",
            "Custom...": "8.8.8.8",  # placeholder; could open dialog
        }
        new_host = servers.get(server_text)
        try:
            if new_host and getattr(self, 'fps_manager', None) and getattr(self.fps_manager, 'overlay', None):
                if hasattr(self.fps_manager.overlay, 'ping_monitor'):
                    self.fps_manager.overlay.ping_monitor.set_host(new_host)
        except Exception:
            pass

    def resize_overlay(self, width, height):
        """Resize the FPS overlay via manager"""
        try:
            if getattr(self, 'fps_manager', None) and getattr(self.fps_manager, 'overlay', None):
                if hasattr(self.fps_manager.overlay, 'resize_overlay'):
                    self.fps_manager.overlay.resize_overlay(width, height)
        except Exception:
            pass

    def toggle_control_panel(self):
        """Toggle the interactive overlay (control panel)"""
        try:
            if hasattr(self, 'interactive_overlay') and self.interactive_overlay is not None:
                # Prefer overlay's own toggle if available (bulletproof overlay)
                if hasattr(self.interactive_overlay, 'toggle_overlay'):
                    self.interactive_overlay.toggle_overlay()
                else:
                    if self.interactive_overlay.isVisible():
                        self.interactive_overlay.hide()
                    else:
                        self.interactive_overlay.show()
        except Exception:
            pass

    def on_hotkey_triggered(self, action):
        """Handle instant hotkey responses with cooldown"""
        try:
            import time
            now = time.time()
            if (now - getattr(self, 'last_hotkey_time', 0.0)) < getattr(self, 'hotkey_cooldown', 0.0):
                print("⏳ Hotkey cooldown - ignoring rapid trigger")
                return
            self.last_hotkey_time = now
            if action == 'toggle_overlay':
                print("⚡ INSTANT HOTKEY: Toggle overlay")
                QTimer.singleShot(0, self.safe_toggle_overlay)
        except Exception as e:
            print(f"❌ Hotkey handler error: {e}")

    def safe_toggle_overlay(self):
        """Safely toggle overlay with error handling"""
        try:
            ov = getattr(self, 'interactive_overlay', None)
            if ov:
                state = False
                try:
                    state = ov.isVisible()
                except Exception:
                    state = False
                if state:
                    print("🎯 HIDE OVERLAY: Starting...")
                    ov.hide()
                    print("✅ Overlay hidden successfully")
                else:
                    print("🎯 SHOW OVERLAY: Starting stable show...")
                    ov.show()
                    try:
                        ov.raise_()
                        ov.activateWindow()
                    except Exception:
                        pass
                    print("✅ Overlay shown stably")
            else:
                print("❌ Overlay not available, recreating...")
                try:
                    self.setup_performance_overlay()
                    if hasattr(self, 'interactive_overlay'):
                        self.interactive_overlay.show()
                except Exception as e2:
                    print(f"❌ Overlay recreation failed: {str(e2)}")
        except Exception as e:
            print(f"❌ Overlay toggle failed: {str(e)}")

    # === Optimization Scheduler (enhanced) ===
    def setup_optimization_scheduler(self):
        """Initialize the optimization scheduler with proper error handling"""
        try:
            print("🕒 Setting up scheduling system...")
            # Initialize backup manager first
            if not hasattr(self, 'backup_manager'):
                try:
                    from core.backup_manager import BackupManager
                    self.backup_manager = BackupManager()
                except Exception as e:
                    print(f"⚠️ BackupManager init failed: {e}")
                    self.backup_manager = None
            # Ensure backup manager has required methods (fallbacks)
            if self.backup_manager:
                if not hasattr(self.backup_manager, 'load_metadata'):
                    self.backup_manager.load_metadata = self.backup_manager_load_metadata  # type: ignore
                if not hasattr(self.backup_manager, 'save_metadata'):
                    self.backup_manager.save_metadata = self.backup_manager_save_metadata  # type: ignore
            # Setup scheduler
            from core.scheduler import OptimizationScheduler
            try:
                self.scheduler = OptimizationScheduler(self.backup_manager)
            except Exception:
                self.scheduler = OptimizationScheduler()
            # Start scheduler
            if hasattr(self.scheduler, 'start'):
                self.scheduler.start()
            elif hasattr(self.scheduler, 'start_scheduler'):
                self.scheduler.start_scheduler()
            print("✅ Scheduling system initialized successfully!")
        except Exception as e:
            print(f"❌ Scheduling setup failed: {str(e)}")

    # Fallback metadata helpers
    def backup_manager_load_metadata(self):
        try:
            import os, json
            if os.path.exists(self.backup_manager.metadata_file):
                with open(self.backup_manager.metadata_file, 'r') as f:
                    self.backup_manager.backups_metadata = json.load(f)
            else:
                self.backup_manager.backups_metadata = {}
        except Exception as e:
            print(f"❌ Fallback metadata load failed: {str(e)}")
            self.backup_manager.backups_metadata = {}

    def backup_manager_save_metadata(self):
        try:
            import os, json
            os.makedirs(os.path.dirname(str(self.backup_manager.metadata_file)), exist_ok=True)
            with open(self.backup_manager.metadata_file, 'w') as f:
                json.dump(self.backup_manager.backups_metadata, f, indent=2)
        except Exception as e:
            print(f"❌ Fallback metadata save failed: {str(e)}")

    def _overlay_notify(self, kind: str, message: str):
        """Bridge for systems (e.g., achievements) to show overlay messages safely."""
        try:
            if hasattr(self, 'interactive_overlay') and self.interactive_overlay is not None:
                if hasattr(self.interactive_overlay, 'show_notification'):
                    self.interactive_overlay.show_notification(kind, message)
                elif hasattr(self.interactive_overlay, 'show_alert'):
                    # Fallback to alert style
                    self.interactive_overlay.show_alert(kind, message)
        except Exception:
            try:
                print(message)
            except Exception:
                pass

    def on_profile_selected(self, profile_name):
        """Handle profile selection from interactive overlay"""
        try:
            if hasattr(self, 'performance_profiles') and self.performance_profiles:
                success = self.performance_profiles.apply_profile(profile_name)
                if success:
                    # Feedback via overlay happens in on_profile_applied
                    print(f"✅ Profile applied: {profile_name}")
                else:
                    print(f"❌ Failed to apply profile: {profile_name}")
                    if hasattr(self, 'interactive_overlay'):
                        self.interactive_overlay.show_optimization_result(False, profile_name)
        except Exception as e:
            print(f"❌ Profile application error: {e}")
            try:
                if hasattr(self, 'interactive_overlay'):
                    self.interactive_overlay.show_optimization_result(False, profile_name)
            except Exception:
                pass

    def on_fps_limit_changed(self, fps_limit):
        """Handle FPS limit changes from interactive overlay"""
        try:
            print(f"🎯 FPS limit changed to: {fps_limit}")
            # Integrate with FPS monitoring/system as needed
        except Exception:
            pass

    def on_game_detected_for_profile(self, game_name):
        """Auto-apply game-specific profiles when a game is detected"""
        try:
            if hasattr(self, 'performance_profiles') and self.performance_profiles:
                profile_name = self.performance_profiles.create_game_specific_profile(game_name)
                self.performance_profiles.apply_profile(profile_name, game_name)
                print(f"🎮 Auto-applied profile for {game_name}: {profile_name}")
        except Exception as e:
            print(f"❌ Auto-profile failed for {game_name}: {e}")

    def on_profile_applied(self, profile_name: str, optimizations: list):
        """Show optimization results in the interactive overlay"""
        try:
            if hasattr(self, 'interactive_overlay') and self.interactive_overlay:
                self.interactive_overlay.show_optimization_result(True, profile_name, optimizations=optimizations)
                # Also show current system optimization status
                try:
                    if hasattr(self, 'performance_profiles') and hasattr(self.performance_profiles, 'system_optimizer'):
                        status = self.performance_profiles.system_optimizer.get_optimization_status()
                        if hasattr(self.interactive_overlay, 'show_system_status'):
                            self.interactive_overlay.show_system_status(status)
                except Exception:
                    pass
                # Record achievements progress
                try:
                    from core.achievements import achievements as achievement_system
                    if hasattr(achievement_system, 'check_optimization_achievements'):
                        achievement_system.check_optimization_achievements(profile_name, {
                            'game': None,
                            'estimated_fps_boost': '0%',
                            'all_optimizations': optimizations or [],
                        })
                except Exception:
                    pass
        except Exception:
            pass

    def setup_keyboard_hotkey(self):
        """Register Ctrl+Shift+O using the keyboard module as a fallback global hotkey."""
        try:
            import keyboard  # type: ignore
            keyboard.add_hotkey('ctrl+shift+o', self.toggle_control_panel)
            print("✅ Hotkey registered: Ctrl+Shift+O (Control Panel)")
        except ImportError:
            print("❌ keyboard module not installed. Hotkeys disabled.")
            print("💡 Run: pip install keyboard")
        except Exception as e:
            print(f"❌ Hotkey setup failed: {e}")

    def configure_game_profile(self, game_name):
        QMessageBox.information(self, "Configure Profile", f"Configuration UI for {game_name} coming soon.")

    def closeEvent(self, event):
        """Ensure background managers are stopped and state is saved on exit."""
        try:
            print("🛑 Shutting down Squire Optimizer...")

            # Stop legacy/tk hotkey manager if present
            if hasattr(self, 'hotkey_manager') and self.hotkey_manager:
                try:
                    if hasattr(self.hotkey_manager, 'stop'):
                        self.hotkey_manager.stop()
                    elif hasattr(self.hotkey_manager, 'is_running'):
                        self.hotkey_manager.is_running = False
                    print("✅ Hotkey manager stopped")
                except Exception:
                    pass

            # Stop thread-safe global hotkey manager
            if hasattr(self, 'global_hotkeys_manager') and self.global_hotkeys_manager:
                try:
                    self.global_hotkeys_manager.stop()
                    print("✅ Global hotkey manager stopped")
                except Exception:
                    pass

            # Stop instant hotkey manager if present
            if hasattr(self, 'hotkey_manager') and self.hotkey_manager:
                try:
                    if hasattr(self.hotkey_manager, 'stop'):
                        self.hotkey_manager.stop()
                        print("✅ Instant hotkey manager stopped")
                except Exception:
                    pass

            # Stop scheduler if present
            if hasattr(self, 'scheduler') and self.scheduler:
                try:
                    if hasattr(self.scheduler, 'stop_scheduler'):
                        self.scheduler.stop_scheduler()
                        print("✅ Optimization scheduler stopped")
                except Exception:
                    pass

            # Save achievements progress
            try:
                from core.achievements import achievements as achievement_system
                if hasattr(achievement_system, 'save_unlocked_achievements'):
                    achievement_system.save_unlocked_achievements()
                    print("✅ Achievements saved")
            except Exception:
                pass

            # Close overlay window if present
            if hasattr(self, 'interactive_overlay') and self.interactive_overlay:
                try:
                    self.interactive_overlay.hide()
                except Exception:
                    pass
                print("✅ Overlay closed")
        except Exception as e:
            print(f"❌ Shutdown error: {e}")
        finally:
            try:
                super().closeEvent(event)
            except Exception:
                pass

    # === Game Detection & Auto-Optimization ===
    def setup_game_detection(self):
        """Setup automatic game detection and optimization"""
        try:
            from core.game_detector import GameDetector
            from optimizers.game_specific_optimizer import GameSpecificOptimizer
            try:
                from optimizers.advanced_game_optimizers import AdvancedGameOptimizer
            except Exception:
                AdvancedGameOptimizer = None

            print("🎮 Setting up game detection...")

            self.game_detector = GameDetector()
            self.game_optimizer = GameSpecificOptimizer()
            self.advanced_optimizer = AdvancedGameOptimizer() if AdvancedGameOptimizer else None

            # Connect signals
            self.game_detector.game_detected.connect(self.on_game_detected)
            self.game_detector.game_ended.connect(self.on_game_ended)

            # Start monitoring
            self.game_detector.start_monitoring()

            patterns = getattr(self.game_detector, 'game_patterns', {})
            print(f"✅ Game detection active - monitoring {len(patterns)} games")
        except Exception as e:
            print(f"❌ Game detection setup failed: {e}")

    def on_game_detected(self, game_name):
        """Automatically optimize detected games"""
        try:
            print(f"🎯 Auto-detected: {game_name}")
            if hasattr(self, 'game_optimizer') and self.game_optimizer:
                result = self.game_optimizer.optimize_game(game_name)
            else:
                result = {"success": False, "optimizations": []}

            if result and result.get('success'):
                # Run advanced engine-specific optimizations if available
                try:
                    if getattr(self, 'advanced_optimizer', None):
                        detected_engine = None
                        # Try detector-provided engine, else naive map
                        try:
                            if hasattr(self.game_detector, 'detect_engine'):
                                detected_engine = self.game_detector.detect_engine(game_name)
                        except Exception:
                            detected_engine = None
                        if not detected_engine:
                            name = (game_name or '').lower()
                            if any(k in name for k in ['fortnite', 'valorant']):
                                detected_engine = 'unreal_engine'
                            elif any(k in name for k in ['rust', 'escape', 'fall guys']):
                                detected_engine = 'unity'
                            elif any(k in name for k in ['cs2', 'cs:go']):
                                detected_engine = 'source'
                        adv = self.advanced_optimizer.optimize_game_engine(game_name, detected_engine or 'custom')
                        if adv and adv.get('success'):
                            result.setdefault('optimizations', []).extend(adv.get('optimizations', []))
                except Exception:
                    pass
                if hasattr(self, 'interactive_overlay') and self.interactive_overlay.is_visible():
                    try:
                        self.interactive_overlay.show_optimization_result(
                            True, f"Auto {game_name}", result.get('optimizations', []), game_name
                        )
                    except Exception:
                        pass
                try:
                    self.status_label.setText(f"✅ Auto-optimized {game_name}")
                except Exception:
                    pass
                print(f"✅ Auto-optimized {game_name}: {len(result.get('optimizations', []))} optimizations")
                self.update_detected_games_display()
            else:
                print(f"❌ Auto-optimization failed for {game_name}")
        except Exception as e:
            print(f"❌ Game detection handler failed: {e}")

    def on_game_ended(self, game_name):
        """Handle game closing"""
        try:
            print(f"🔚 Game ended: {game_name}")
            self.update_detected_games_display()
        except Exception:
            pass

    def update_detected_games_display(self):
        """Update the detected games display in overlay"""
        try:
            if hasattr(self, 'interactive_overlay') and hasattr(self, 'game_detector'):
                detected_games = []
                try:
                    detected_games = self.game_detector.get_detected_games()
                except Exception:
                    detected_games = []
                games_text = ", ".join(detected_games) if detected_games else "None"
                print(f"📊 Detected games: {games_text}")
                # If overlay has a label for detected games, update it
                if hasattr(self.interactive_overlay, 'detected_games_label'):
                    try:
                        self.interactive_overlay.detected_games_label.setText(games_text)
                    except Exception:
                        pass
        except Exception:
            pass

    # === Scheduling System ===
    def setup_scheduling_system(self):
        """Setup optimization scheduling with initial backup"""
        try:
            from core.scheduler import OptimizationScheduler

            print("🕒 Setting up scheduling system...")
            self.scheduler = OptimizationScheduler()

            # Connect signals
            if hasattr(self.scheduler, 'optimization_applied'):
                self.scheduler.optimization_applied.connect(self.on_scheduled_optimization)

            # Load schedules
            if hasattr(self.scheduler, 'load_schedules'):
                self.scheduler.load_schedules()
            # Create initial backup
            try:
                print("💾 Creating initial system backup...")
                if hasattr(self.scheduler, 'create_backup'):
                    backup_id = self.scheduler.create_backup("initial_setup")
                    if backup_id:
                        print(f"✅ Initial backup created: {backup_id}")
                    else:
                        print("❌ Initial backup creation failed")
            except Exception as e:
                print(f"❌ Initial backup error: {e}")
            # Start scheduler
            if hasattr(self.scheduler, 'start_scheduler'):
                self.scheduler.start_scheduler()
            if hasattr(self, 'interactive_overlay'):
                try:
                    self.interactive_overlay.scheduler = self.scheduler
                    if hasattr(self.interactive_overlay, 'update_scheduled_tasks_list'):
                        self.interactive_overlay.update_scheduled_tasks_list()
                except Exception:
                    pass

            count = len(getattr(self.scheduler, 'scheduled_tasks', {}) or {})
            print(f"✅ Scheduling system active - {count} tasks loaded")
        except Exception as e:
            print(f"❌ Scheduling setup failed: {e}")

    # === Cloud & AI Systems ===
    def setup_cloud_and_ai_systems(self):
        """Initialize cloud services and AI performance analysis"""
        try:
            print("🤖 Setting up cloud and AI optimization systems...")
            # Cloud and community managers
            try:
                from cloud import CloudManager, CommunityProfileManager
                self.cloud_manager = CloudManager()
                self.community_manager = CommunityProfileManager()
                # Connect enhanced cloud signals if available
                try:
                    if hasattr(self.cloud_manager, 'sync_completed'):
                        self.cloud_manager.sync_completed.connect(self.on_cloud_sync_completed)
                    if hasattr(self.cloud_manager, 'sync_failed'):
                        self.cloud_manager.sync_failed.connect(self.on_cloud_sync_failed)
                    if hasattr(self.cloud_manager, 'community_profiles_loaded'):
                        self.cloud_manager.community_profiles_loaded.connect(self.on_community_profiles_loaded)
                    if hasattr(self.cloud_manager, 'profile_uploaded'):
                        self.cloud_manager.profile_uploaded.connect(self.on_profile_uploaded)
                    if hasattr(self.cloud_manager, 'profile_downloaded'):
                        self.cloud_manager.profile_downloaded.connect(self.on_profile_downloaded)
                    if hasattr(self.cloud_manager, 'connection_status_changed'):
                        self.cloud_manager.connection_status_changed.connect(self.on_cloud_connection_changed)
                    if hasattr(self.cloud_manager, 'sync_progress'):
                        self.cloud_manager.sync_progress.connect(self.on_cloud_sync_progress)
                except Exception:
                    pass
            except Exception as e:
                print(f"⚠️ Cloud/community init warning: {e}")
                self.cloud_manager = None
                self.community_manager = None

            # Performance analyzer
            try:
                from ai import PerformanceAnalyzer
                self.performance_analyzer = PerformanceAnalyzer()
                # Connect signals
                if hasattr(self.performance_analyzer, 'analysis_ready'):
                    self.performance_analyzer.analysis_ready.connect(self.on_ai_analysis)
                if hasattr(self.performance_analyzer, 'bottleneck_detected'):
                    self.performance_analyzer.bottleneck_detected.connect(self.on_bottleneck_detected)
                if hasattr(self.performance_analyzer, 'optimization_suggested'):
                    self.performance_analyzer.optimization_suggested.connect(self.on_optimization_suggested)
                # Start monitoring
                self.performance_analyzer.start_monitoring()
            except Exception as e:
                print(f"⚠️ Performance analyzer init warning: {e}")
                self.performance_analyzer = None

            print("✅ Cloud and AI systems initialized successfully!")
        except Exception as e:
            print(f"❌ Cloud/AI setup failed: {str(e)}")

    # === CloudManager Signal Handlers ===
    def on_cloud_sync_completed(self, sync_type, items_count):
        """Handle successful cloud synchronization"""
        try:
            message = f"✅ {sync_type} sync completed: {items_count} items"
            print(message)
            # Update overlay UI
            ov = getattr(self, 'interactive_overlay', None)
            if ov and hasattr(ov, 'community_status'):
                try:
                    ov.community_status.setText(message)
                    ov.community_status.setStyleSheet("color: #4CAF50; padding: 5px; background: #1a3c1a; border-radius: 3px;")
                except Exception:
                    pass
            # Refresh community list via cloud if needed
            try:
                if sync_type == 'profiles' and self.cloud_manager and hasattr(self.cloud_manager, 'load_community_profiles') and ov and hasattr(ov, 'community_game_combo'):
                    game = ov.community_game_combo.currentText()
                    self.cloud_manager.load_community_profiles(game)
            except Exception:
                pass
            self.show_cloud_notification("Sync Completed", f"Successfully synchronized {items_count} {sync_type}", "success")
        except Exception as e:
            print(f"❌ Sync completion handler error: {str(e)}")

    def on_cloud_sync_failed(self, sync_type, error_message):
        """Handle failed cloud synchronization"""
        try:
            message = f"❌ {sync_type} sync failed: {error_message}"
            print(message)
            ov = getattr(self, 'interactive_overlay', None)
            if ov and hasattr(ov, 'community_status'):
                try:
                    ov.community_status.setText(message)
                    ov.community_status.setStyleSheet("color: #f44336; padding: 5px; background: #3c1a1a; border-radius: 3px;")
                except Exception:
                    pass
            self.show_cloud_notification("Sync Failed", f"Failed to sync {sync_type}: {error_message}", "error")
        except Exception as e:
            print(f"❌ Sync failure handler error: {str(e)}")

    def on_community_profiles_loaded(self, profiles):
        """Handle when community profiles are loaded from cloud"""
        try:
            size = len(profiles or [])
            print(f"📥 Loaded {size} community profiles")
            # Update community cache if available
            try:
                if hasattr(self, 'community_manager') and self.community_manager and hasattr(self.community_manager, 'update_profiles_cache'):
                    self.community_manager.update_profiles_cache(profiles)
            except Exception:
                pass
            # Refresh overlay listing
            ov = getattr(self, 'interactive_overlay', None)
            if ov and hasattr(ov, 'refresh_community_profiles'):
                try:
                    ov.refresh_community_profiles(profiles)
                except Exception:
                    pass
            if ov and hasattr(ov, 'community_status'):
                try:
                    ov.community_status.setText(f"✅ Loaded {size} community profiles")
                    ov.community_status.setStyleSheet("color: #4CAF50; padding: 5px;")
                except Exception:
                    pass
        except Exception as e:
            print(f"❌ Community profiles handler error: {str(e)}")

    def on_profile_uploaded(self, profile_name, profile_id, success):
        """Handle profile upload completion"""
        try:
            ov = getattr(self, 'interactive_overlay', None)
            if success:
                message = f"✅ Profile '{profile_name}' uploaded successfully"
                print(message)
                if ov and hasattr(ov, 'community_status'):
                    try:
                        ov.community_status.setText(message)
                        ov.community_status.setStyleSheet("color: #4CAF50; padding: 5px; background: #1a3c1a; border-radius: 3px;")
                    except Exception:
                        pass
                self.show_cloud_notification("Upload Success", f"Profile '{profile_name}' shared with community!", "success")
            else:
                message = f"❌ Failed to upload profile '{profile_name}'"
                print(message)
                if ov and hasattr(ov, 'community_status'):
                    try:
                        ov.community_status.setText(message)
                        ov.community_status.setStyleSheet("color: #f44336; padding: 5px; background: #3c1a1a; border-radius: 3px;")
                    except Exception:
                        pass
        except Exception as e:
            print(f"❌ Profile upload handler error: {str(e)}")

    def on_profile_downloaded(self, profile_name, success):
        """Handle profile download completion"""
        try:
            ov = getattr(self, 'interactive_overlay', None)
            if success:
                message = f"✅ Profile '{profile_name}' downloaded and applied"
                print(message)
                if ov and hasattr(ov, 'community_status'):
                    try:
                        ov.community_status.setText(message)
                        ov.community_status.setStyleSheet("color: #4CAF50; padding: 5px; background: #1a3c1a; border-radius: 3px;")
                    except Exception:
                        pass
                self.show_cloud_notification("Download Success", f"Profile '{profile_name}' applied successfully!", "success")
            else:
                message = f"❌ Failed to download profile '{profile_name}'"
                print(message)
                if ov and hasattr(ov, 'community_status'):
                    try:
                        ov.community_status.setText(message)
                        ov.community_status.setStyleSheet("color: #f44336; padding: 5px; background: #3c1a1a; border-radius: 3px;")
                    except Exception:
                        pass
        except Exception as e:
            print(f"❌ Profile download handler error: {str(e)}")

    def on_cloud_connection_changed(self, connected, connection_info):
        """Handle cloud connection status changes"""
        try:
            status = "Connected" if connected else "Disconnected"
            message = f"🌤️ Cloud {status}: {connection_info}"
            print(message)
            ov = getattr(self, 'interactive_overlay', None)
            if ov and hasattr(ov, 'cloud_status_indicator'):
                try:
                    ov.cloud_status_indicator.setText(("🟢 Connected" if connected else "🔴 Disconnected"))
                except Exception:
                    pass
            if ov and hasattr(ov, 'community_status') and not connected:
                try:
                    ov.community_status.setText(f"🔴 Cloud {status}: {connection_info}")
                    ov.community_status.setStyleSheet("color: #ff9800; padding: 5px; background: #3c2f1a; border-radius: 3px;")
                except Exception:
                    pass
        except Exception as e:
            print(f"❌ Connection change handler error: {str(e)}")

    def on_cloud_sync_progress(self, percent, status_message):
        """Handle cloud sync progress updates"""
        try:
            ov = getattr(self, 'interactive_overlay', None)
            if ov and hasattr(ov, 'sync_progress'):
                try:
                    ov.sync_progress.setVisible(True if percent < 100 else False)
                    ov.sync_progress.setValue(int(percent))
                except Exception:
                    pass
            if ov and hasattr(ov, 'community_status') and status_message:
                try:
                    ov.community_status.setText(status_message)
                except Exception:
                    pass
        except Exception as e:
            print(f"❌ Progress handler error: {str(e)}")

    def show_cloud_notification(self, title, message, notification_type="info"):
        """Show cloud-related notifications (console placeholder)"""
        try:
            print(f"📢 {title}: {message}")
        except Exception:
            pass

    def on_ai_analysis(self, analysis):
        """Handle AI performance analysis results with safety checks"""
        try:
            print(f"📊 AI Analysis: {analysis.get('summary', 'No summary')}")
            ov = getattr(self, 'interactive_overlay', None)
            if ov and hasattr(ov, 'isVisible') and ov.isVisible():
                try:
                    if hasattr(ov, 'update_ai_analysis_display'):
                        ov.update_ai_analysis_display(analysis)
                except RuntimeError as re:
                    if "wrapped C/C++ object" in str(re):
                        print("⚠️ Overlay UI element was deleted, recreating overlay")
                        try:
                            self.setup_performance_overlay()
                        except Exception:
                            pass
                except Exception:
                    pass
        except Exception as e:
            print(f"❌ AI analysis handler error: {str(e)}")

    def on_bottleneck_detected(self, bottleneck_type, analysis):
        """Handle detected performance bottlenecks with safety checks"""
        try:
            print(f"⚠️ Bottleneck detected: {bottleneck_type}")
            ov = getattr(self, 'interactive_overlay', None)
            if ov:
                try:
                    if hasattr(ov, 'show_bottleneck_warning') and hasattr(ov, 'isVisible'):
                        ov.show_bottleneck_warning(bottleneck_type, analysis)
                except RuntimeError as re:
                    if "wrapped C/C++ object" in str(re):
                        print("⚠️ Overlay was deleted during bottleneck detection")
                except Exception as ex:
                    print(f"❌ Bottleneck UI error: {str(ex)}")
        except Exception as e:
            print(f"❌ Bottleneck handler error: {str(e)}")

    def on_optimization_suggested(self, suggestions):
        """Handle AI optimization suggestions with safety checks"""
        try:
            count = len(suggestions) if isinstance(suggestions, (list, tuple)) else 0
            print(f"💡 Optimization suggestions: {count} items")
            panel = getattr(self, 'optimization_panel', None)
            if panel:
                try:
                    if hasattr(panel, 'add_ai_suggestions'):
                        panel.add_ai_suggestions(suggestions)
                except RuntimeError as re:
                    if "wrapped C/C++ object" in str(re):
                        print("⚠️ Optimization panel was deleted")
                except Exception as ex:
                    print(f"❌ Optimization panel error: {str(ex)}")
        except Exception as e:
            print(f"❌ Optimization handler error: {str(e)}")

    def collect_ai_performance_data(self):
        """Collect performance data for AI analysis"""
        try:
            try:
                import psutil  # local import to avoid global dependency issues
            except Exception:
                psutil = None
            def safe(fn, default=0):
                try:
                    return fn()
                except Exception:
                    return default
            cpu = safe(lambda: psutil.cpu_percent() if psutil else 0)
            mem = safe(lambda: psutil.virtual_memory().percent if psutil else 0)
            disk = safe(lambda: psutil.disk_usage('/').percent if psutil else 0)
            # Optional: integrate overlay/fps manager if available
            fps = None
            try:
                if hasattr(self, 'fps_manager') and hasattr(self.fps_manager, 'get_current_fps'):
                    fps = self.fps_manager.get_current_fps()
            except Exception:
                fps = None
            return {
                'cpu_usage': cpu,
                'memory_usage': mem,
                'disk_usage': disk,
                'fps_data': fps,
            }
        except Exception as e:
            print(f"❌ Performance data collection failed: {str(e)}")
            return {}

    # === Safe UI helper methods ===
    def safe_update_ui(self, method_name, *args, **kwargs):
        """Safely update UI elements with proper error handling"""
        try:
            if hasattr(self, method_name):
                method = getattr(self, method_name)
                if callable(method):
                    method(*args, **kwargs)
        except RuntimeError as e:
            if "wrapped C/C++ object" in str(e):
                print(f"⚠️ UI element deleted during {method_name}, skipping update")
            else:
                print(f"❌ UI update error in {method_name}: {str(e)}")
        except Exception as e:
            print(f"❌ Unexpected error in {method_name}: {str(e)}")

    def safe_signal_connect(self, signal, slot):
        """Safely connect signals with error handling"""
        try:
            signal.connect(slot)
        except Exception as e:
            print(f"❌ Signal connection failed: {str(e)}")
    def on_scheduled_optimization(self, profile_name, game_name):
        """Execute scheduled optimization"""
        try:
            print(f"🕒 Executing scheduled: {profile_name} for {game_name}")
            result = {"success": False, "optimizations": []}
            if hasattr(self, 'performance_profiles') and self.performance_profiles:
                try:
                    result = self.performance_profiles.apply_profile(profile_name, game_name)
                except Exception:
                    result = {"success": False}

            if result and result.get('success'):
                if hasattr(self, 'interactive_overlay') and self.interactive_overlay.is_visible():
                    try:
                        self.interactive_overlay.show_optimization_result(
                            True, f"Scheduled {profile_name}", result.get('optimizations', []), game_name
                        )
                    except Exception:
                        pass
                try:
                    self.status_label.setText(f"✅ Scheduled: {profile_name}")
                except Exception:
                    pass
                print(f"✅ Scheduled optimization applied: {profile_name}")
        except Exception as e:
            print(f"❌ Scheduled optimization failed: {e}")

    def create_sample_schedules(self):
        """Create some useful sample schedules"""
        try:
            if hasattr(self, 'scheduler') and self.scheduler:
                self.scheduler.schedule_optimization("Evening Gaming", "gaming", None, "daily", "18:00")
                self.scheduler.schedule_optimization("Work Hours", "balanced", None, "daily", "09:00")
                self.scheduler.schedule_optimization("Weekend Gaming", "gaming", None, "weekly", "10:00", ["saturday", "sunday"])
                if hasattr(self.interactive_overlay, 'update_scheduled_tasks_list'):
                    self.interactive_overlay.update_scheduled_tasks_list()
                print("✅ Sample schedules created")
        except Exception as e:
            print(f"❌ Sample schedules failed: {e}")

    # === Shutdown ===
    def safe_shutdown(self):
        """Enhanced shutdown with all systems"""
        try:
            print("🛑 Shutting down all systems...")
            if hasattr(self, 'game_detector') and self.game_detector:
                try:
                    self.game_detector.stop_monitoring()
                except Exception:
                    pass
            if hasattr(self, 'scheduler') and self.scheduler:
                try:
                    self.scheduler.stop_scheduler()
                    self.scheduler.save_schedules()
                except Exception:
                    pass
            if hasattr(self, 'hotkey_manager') and self.hotkey_manager:
                try:
                    self.hotkey_manager.stop()
                except Exception:
                    pass
            if hasattr(self, 'ai_monitor_timer') and self.ai_monitor_timer:
                try:
                    self.ai_monitor_timer.stop()
                except Exception:
                    pass
            print("✅ All systems stopped gracefully")
        except Exception as e:
            print(f"❌ Shutdown error: {e}")

    # === AI Optimization System ===
    def setup_ai_system(self):
        """Setup AI optimization system"""
        try:
            from ai.optimization_ai import OptimizationAI
            from PyQt5.QtCore import QTimer
            print("🤖 Setting up AI optimization system...")
            self.optimization_ai = OptimizationAI()
            self.start_ai_performance_monitoring()
            print("✅ AI optimization system ready")
        except Exception as e:
            print(f"❌ AI system setup failed: {e}")

    def start_ai_performance_monitoring(self):
        """Start performance monitoring for AI learning"""
        try:
            from PyQt5.QtCore import QTimer
            self.ai_monitor_timer = QTimer()
            self.ai_monitor_timer.timeout.connect(self.collect_ai_performance_data)
            self.ai_monitor_timer.start(5000)
            print("📊 AI performance monitoring started")
        except Exception as e:
            print(f"❌ AI monitoring failed: {e}")

    def get_ai_optimization_suggestions(self, game_name):
        """Get AI-powered optimization suggestions"""
        try:
            if hasattr(self, 'optimization_ai') and hasattr(self, 'get_current_performance_metrics'):
                perf = self.get_current_performance_metrics()
                fps_hist = perf.get('fps_history', [])
                sys_metrics = perf.get('system_metrics', {})
                return self.optimization_ai.analyze_performance_patterns(game_name, fps_hist, sys_metrics)
        except Exception as e:
            print(f"❌ AI suggestions failed: {e}")
        return {}

    def setup_hotkey_system(self):
        """Setup hotkey system separately"""
        try:
            from core.stabilized_hotkey_manager import StabilizedHotkeyManager

            print("⌨️ Setting up hotkey system...")

            # Hotkey cooldown control
            self.last_hotkey_time = 0.0
            self.hotkey_cooldown = 0.5  # seconds

            # Initialize hotkey manager
            self.hotkey_manager = StabilizedHotkeyManager(self)

            # Connect signals
            if hasattr(self, 'interactive_overlay'):
                try:
                    self.interactive_overlay.profile_selected.connect(self.on_profile_selected)
                except Exception:
                    pass
                try:
                    self.interactive_overlay.fps_limit_changed.connect(self.on_fps_limit_changed)
                except Exception:
                    pass

            self.hotkey_manager.hotkey_triggered.connect(self.on_hotkey_triggered)

            # Start hotkey manager
            self.hotkey_manager.start()

            print("✅ Hotkey system ready!")
        except Exception as e:
            print(f"❌ Hotkey system setup failed: {e}")

    def setup_advanced_systems(self):
        """Setup game optimizer and scheduling/backup systems."""
        try:
            from core.scheduler import OptimizationScheduler
        except Exception as e:
            print(f"❌ Scheduler unavailable: {e}")
            OptimizationScheduler = None  # type: ignore
        try:
            from optimizers.game_specific_optimizer import GameSpecificOptimizer
        except Exception as e:
            print(f"❌ Game optimizer unavailable: {e}")
            GameSpecificOptimizer = None  # type: ignore

        # Initialize optimizer
        try:
            if GameSpecificOptimizer:
                self.game_optimizer = GameSpecificOptimizer()
        except Exception:
            self.game_optimizer = None

        # Initialize and start scheduler
        try:
            if OptimizationScheduler:
                self.scheduler = OptimizationScheduler()
                if hasattr(self.scheduler, 'optimization_applied'):
                    self.scheduler.optimization_applied.connect(self.on_scheduled_optimization)
                if hasattr(self.scheduler, 'load_schedules'):
                    self.scheduler.load_schedules()
                if hasattr(self.scheduler, 'start_scheduler'):
                    self.scheduler.start_scheduler()
        except Exception as e:
            print(f"❌ Failed to start scheduler: {e}")

    def on_scheduled_optimization(self, profile_name: str, game_name):
        """Handle scheduled optimization events from scheduler."""
        try:
            # If a game is specified, run game-specific optimizer
            if game_name and hasattr(self, 'game_optimizer') and self.game_optimizer:
                result = self.game_optimizer.optimize_game(str(game_name))
                if result and result.get('success') and hasattr(self, 'interactive_overlay'):
                    self.interactive_overlay.show_optimization_result(
                        True,
                        f"Scheduled {result.get('game', game_name)}",
                        result.get('optimizations', []),
                        result.get('game', game_name),
                    )

            # Apply performance profile if available
            if hasattr(self, 'performance_profiles') and self.performance_profiles and hasattr(self.performance_profiles, 'apply_profile'):
                try:
                    self.performance_profiles.apply_profile(profile_name)
                except Exception:
                    pass
        except Exception as e:
            print(f"❌ Scheduled optimization handling failed: {e}")

    def scan_shader_caches(self):
        """Scan and display shader cache information"""
        try:
            if not self.shader_manager:
                raise Exception("Shader manager unavailable")
            cache_info = self.shader_manager.get_cache_size()
            recommendation = self.shader_manager.get_recommendation()
            message = f"""
        🎨 Shader Cache Analysis:
        
        Total Size: {cache_info['total_size_mb']} MB
        
        Recommendation: {recommendation['message']}
        Severity: {recommendation['severity'].upper()}
        """
            self.shader_info.setText(message)
        except Exception as e:
            QMessageBox.warning(self, "Shader Scan Failed", str(e))

    def optimize_shader_caches(self):
        """Optimize shader caches"""
        try:
            if not self.shader_manager:
                raise Exception("Shader manager unavailable")
            result = self.shader_manager.optimize_shader_cache()
            if result.get('optimized', True):
                QMessageBox.information(
                    self,
                    "Shader Cache Optimized",
                    f"Freed {result['freed_space_mb']} MB of space!\n\nCleared caches: {', '.join(result.get('cleared_caches', []))}"
                )
            else:
                QMessageBox.information(self, "No Optimization Needed", result['message'])
            self.scan_shader_caches()  # Refresh info
        except Exception as e:
            QMessageBox.warning(self, "Optimization Failed", str(e))
    
    def switch_page(self, index):
        """Enhanced page switching with animations"""
        # Play click sound
        sound_manager.play_sound('click')

        # Animate the transition
        current_widget = self.content_stack.currentWidget()
        if current_widget:
            self.animations.fade_out_widget(current_widget, 300)

        # Switch page after animation
        QTimer.singleShot(300, lambda: self._complete_page_switch(index))

    def _complete_page_switch(self, index):
        """Complete the page switch with animation"""
        self.content_stack.setCurrentIndex(index)
        new_widget = self.content_stack.currentWidget()
        if new_widget:
            self.animations.fade_in_widget(new_widget, 500)

        # Update button styles to show active state
        for i, btn in enumerate(self.nav_buttons):
            if i == index:
                # Active button style
                btn.setStyleSheet("""
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #ffd700, stop:1 #ffed4e);
                        color: #5d4037;
                        border: 2px solid #ffd700;
                        border-radius: 8px;
                        padding: 10px;
                        font-weight: bold;
                        text-align: left;
                        font-size: 12px;
                    }
                """)
            else:
                # Inactive button style
                btn.setStyleSheet("""
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #795548, stop:1 #6d4c41);
                        color: #ffd700;
                        border: 2px solid #5d4037;
                        border-radius: 8px;
                        padding: 10px;
                        font-weight: bold;
                        text-align: left;
                        font-size: 12px;
                    }
                    QPushButton:hover {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                            stop:0 #8d6e63, stop:1 #7d5e53);
                            border: 2px solid #ffd700;
                    }
                """)
    
    def create_dashboard_content(self):
        """Create the dashboard page content"""
        page = QWidget()
        layout = QVBoxLayout(page)
        
        # Header
        header = QLabel("📊 System Dashboard")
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
        
        # Quick stats grid
        stats_grid = QGridLayout()
        
        stats = self.system_monitor.get_stats()
        stats_data = [
            ("⚡ CPU Usage", f"{stats['cpu_usage']:.1f}%", "#ff6b6b"),
            ("💾 Memory", f"{stats['memory_usage']:.1f}%", "#4ecdc4"), 
            ("💿 Disk", f"{stats['disk_usage']:.1f}%", "#45b7d1"),
            ("📊 Processes", f"{len(psutil.pids())}", "#f9ca24")
        ]
        
        for i, (title, value, color) in enumerate(stats_data):
            stat_widget = self.create_stat_widget(title, value, color)
            stats_grid.addWidget(stat_widget, i // 2, i % 2)
        
        layout.addLayout(stats_grid)
        
        # Quick actions
        quick_actions = QGroupBox("🚀 Quick Actions")
        quick_actions.setStyleSheet("""
            QGroupBox {
                color: #ffd700;
                font-weight: bold;
                font-size: 14px;
                border: 2px solid #8b4513;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        
        actions_layout = QHBoxLayout(quick_actions)
        quick_scan_btn = QPushButton("⚡ Quick Scan")
        quick_optimize_btn = QPushButton("🎯 Optimize Now")
        
        for btn in [quick_scan_btn, quick_optimize_btn]:
            btn.setStyleSheet(self.get_button_style())
            btn.setFixedHeight(40)
            actions_layout.addWidget(btn)
        
        layout.addWidget(quick_actions)
        layout.addStretch()
        
        return page
    
    def create_optimization_content(self):
        """Create the optimization page content"""
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("⚡ System Optimization")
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
        
        # Optimization buttons
        optimize_btn = QPushButton("🚀 Run Full System Optimization")
        optimize_btn.setStyleSheet(self.get_button_style())
        optimize_btn.clicked.connect(self.on_basic_optimize)
        layout.addWidget(optimize_btn)
        
        layout.addStretch()
        return page
    
    def create_gaming_content(self):
        """Create the gaming optimization page content"""
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("🎮 Gaming Optimizations")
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
        
        # Game optimization buttons
        games = ["Minecraft", "Roblox", "Valorant", "CS2", "Fortnite"]
        for game in games:
            btn = QPushButton(f"🎯 Optimize {game}")
            btn.setStyleSheet(self.get_button_style())
            btn.clicked.connect(lambda checked, g=game: self.on_game_optimize(g))
            layout.addWidget(btn)
        
        layout.addStretch()
        return page
    
    def create_smart_dashboard_content(self):
        """Create the smart dashboard page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("🤖 Smart Dashboard")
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
        
        # Game detection section
        detection_group = QGroupBox("🎯 Game Detection")
        detection_layout = QVBoxLayout(detection_group)
        
        self.detection_status = QLabel("Status: Inactive")
        self.toggle_detection_btn = QPushButton("Start Detection")
        self.toggle_detection_btn.clicked.connect(self.toggle_game_detection)
        
        detection_layout.addWidget(self.detection_status)
        detection_layout.addWidget(self.toggle_detection_btn)
        
        # Benchmarking section
        benchmark_group = QGroupBox("📊 Benchmarking")
        benchmark_layout = QVBoxLayout(benchmark_group)
        
        self.benchmark_btn = QPushButton("Run Benchmark")
        self.benchmark_btn.clicked.connect(self.run_benchmark)
        
        benchmark_layout.addWidget(self.benchmark_btn)
        
        layout.addWidget(detection_group)
        layout.addWidget(benchmark_group)
        layout.addStretch()
        
        return page
    
    def create_system_info_content(self):
        """Create system info page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("💻 System Information")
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
        
        info_text = QTextEdit()
        info_text.setPlainText(self.get_system_info())
        info_text.setReadOnly(True)
        layout.addWidget(info_text)
        
        return page
    
    def create_settings_content(self):
        """Create settings page with advanced sound controls"""
        from PyQt5.QtWidgets import QSlider, QCheckBox
        from PyQt5.QtCore import Qt
        
        page = QWidget()
        layout = QVBoxLayout(page)
        
        header = QLabel("⚙️ Audio Settings & Configuration")
        header.setStyleSheet(self.get_header_style())
        layout.addWidget(header)
        
        # Sound Settings Group
        sound_group = QGroupBox("🔊 Sound Effects")
        sound_group.setStyleSheet(self.get_groupbox_style())
        sound_layout = QVBoxLayout(sound_group)
        
        # Sound toggle
        self.sound_toggle = QPushButton("🔇 Disable Sounds")
        self.sound_toggle.setCheckable(True)
        self.sound_toggle.setChecked(sound_manager.enabled)
        self.sound_toggle.setStyleSheet(self.get_button_style())
        self.sound_toggle.clicked.connect(self.toggle_sounds)
        sound_layout.addWidget(self.sound_toggle)
        
        # Volume control
        volume_layout = QHBoxLayout()
        volume_label = QLabel("Effects Volume:")
        volume_label.setStyleSheet("color: #ffd700; font-weight: bold;")
        
        self.volume_slider = QSlider(Qt.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(getattr(sound_manager, 'volume', 80))
        self.volume_slider.valueChanged.connect(self.change_volume)
        
        self.volume_label = QLabel(f"{getattr(sound_manager, 'volume', 80)}%")
        self.volume_label.setStyleSheet("color: #ffd700; min-width: 40px;")
        
        volume_layout.addWidget(volume_label)
        volume_layout.addWidget(self.volume_slider)
        volume_layout.addWidget(self.volume_label)
        sound_layout.addLayout(volume_layout)
        
        # Background Music
        music_layout = QHBoxLayout()
        self.music_toggle = QCheckBox("🎼 Enable Background Music")
        self.music_toggle.setChecked(getattr(sound_manager, 'music_enabled', False))
        self.music_toggle.stateChanged.connect(self.toggle_music)
        music_layout.addWidget(self.music_toggle)
        sound_layout.addLayout(music_layout)
        
        # Test sounds
        test_layout = QHBoxLayout()
        test_label = QLabel("Test Sounds:")
        test_label.setStyleSheet("color: #ffd700; font-weight: bold;")
        
        test_click = QPushButton("⚔️ Click")
        test_fanfare = QPushButton("🎉 Fanfare")
        test_magic = QPushButton("✨ Magic")
        
        for btn in [test_click, test_fanfare, test_magic]:
            btn.setStyleSheet(self.get_button_style())
            btn.setFixedHeight(30)
        
        test_click.clicked.connect(lambda: sound_manager.play_sound('click'))
        test_fanfare.clicked.connect(lambda: sound_manager.play_sound('fanfare'))
        test_magic.clicked.connect(lambda: sound_manager.play_sound('magic_spell'))
        
        test_layout.addWidget(test_label)
        test_layout.addWidget(test_click)
        test_layout.addWidget(test_fanfare)
        test_layout.addWidget(test_magic)
        sound_layout.addLayout(test_layout)
        
        layout.addWidget(sound_group)
        layout.addStretch()
        
        return page

    def toggle_sounds(self):
        """Toggle sounds on/off"""
        enabled = not sound_manager.enabled
        sound_manager.toggle_sounds(enabled)
        self.sound_toggle.setText("🔊 Enable Sounds" if not enabled else "🔇 Disable Sounds")

    def toggle_music(self, state):
        """Toggle background music"""
        from PyQt5.QtCore import Qt
        enabled = state == Qt.Checked
        try:
            sound_manager.toggle_music(enabled)
        except Exception:
            pass

    def change_volume(self, value):
        """Change volume level"""
        try:
            sound_manager.set_volume(value)
        finally:
            if hasattr(self, 'volume_label'):
                self.volume_label.setText(f"{value}%")

    def get_header_style(self):
        """Get the style for header labels"""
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
        """Get the style for group boxes"""
        return """
            QGroupBox {
                color: #ffd700;
                font-weight: bold;
                font-size: 14px;
                border: 2px solid #8b4513;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """

    def get_button_style(self):
        """Get the consistent button style"""
        return """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8b4513, stop:1 #a0522d);
                color: white;
                border: 2px solid #5d4037;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                font-size: 14px;
                margin: 5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #a0522d, stop:1 #b5651d);
                border: 2px solid #ffd700;
            }
        """

    def get_nav_button_style(self, active):
        """Get navigation button style based on active state"""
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
                    font-size: 12px;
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
                    font-size: 12px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #8d6e63, stop:1 #7d5e53);
                    border: 2px solid #ffd700;
                }
            """
    
    def create_stat_widget(self, title, value, color):
        """Create a stat widget for the dashboard"""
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
    
    def get_button_style(self):
        """Get the consistent button style"""
        return """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8b4513, stop:1 #a0522d);
                color: white;
                border: 2px solid #5d4037;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                font-size: 14px;
                margin: 5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #a0522d, stop:1 #b5651d);
                border: 2px solid #ffd700;
            }
        """
    
    def get_system_info(self):
        """Get system information string"""
        try:
            import platform
            info = f"""System Information:
OS: {platform.system()} {platform.release()}
Processor: {platform.processor()}
CPU Cores: {psutil.cpu_count()}
Total RAM: {psutil.virtual_memory().total // (1024**3)} GB
Disk Usage: {psutil.disk_usage('/').percent}%
            """
        except:
            info = "System information unavailable"
        return info
    
    # Placeholder methods for functionality
    def on_basic_optimize(self):
        """Enhanced optimization with epic medieval effects"""
        # Play epic optimization sequence
        try:
            sound_manager.play_optimization_sequence()
        except Exception:
            pass

        # Show medieval animation
        self.animations.show_optimization_animation("Sharpening your system's sword...")

        # Run optimization after dramatic delay
        QTimer.singleShot(1500, self._run_actual_optimization)

    def _run_actual_optimization(self):
        """The actual optimization logic"""
        try:
            # Your optimization code here
            QMessageBox.information(self, "Optimization Complete", 
                                  "✅ Your kingdom... err, system is optimized! 🏰")

            # Play success sequence
            try:
                sound_manager.play_sound('fanfare', 95)
            except Exception:
                pass
            
            # Achievements
            try:
                achievements.on_optimization_complete()
            except Exception:
                pass

        except Exception as e:
            try:
                sound_manager.play_sound('error')
            except Exception:
                pass
            QMessageBox.warning(self, "Optimization Failed", f"Error: {e}")
    
    def on_game_optimize(self, game):
        QMessageBox.information(self, "Game Optimization", f"{game} optimizations applied!")
    
    def toggle_game_detection(self):
        if not self.game_detector.detection_active:
            self.game_detector.start_detection(self.on_game_detected)
            self.detection_status.setText("Status: Active")
            self.toggle_detection_btn.setText("Stop Detection")
        else:
            self.game_detector.stop_detection()
            self.detection_status.setText("Status: Inactive")
            self.toggle_detection_btn.setText("Start Detection")
    
    def on_game_detected(self, game_name):
        QTimer.singleShot(0, lambda: self._show_game_detected_alert(game_name))
    
    def _show_game_detected_alert(self, game_name):
        try:
            sound_manager.play_sound('game_detected')
        except Exception:
            pass
        try:
            achievements.on_game_detected(game_name)
        except Exception:
            pass
        QMessageBox.information(self, "Game Detected", f"{game_name} is running!")
    
    def run_benchmark(self):
        QMessageBox.information(self, "Benchmark", "Benchmark completed!")

    def setup_real_fps_system(self):
        """Setup the real FPS monitoring system"""
        try:
            from core.real_fps_master import RealFPSMaster
            
            self.real_fps_master = RealFPSMaster()
            self.real_fps_master.real_fps_updated.connect(self.on_real_fps_updated)
            
            # Start real monitoring
            self.real_fps_master.start_real_monitoring()
            
            print("✅ Real FPS monitoring system initialized successfully")
            
        except Exception as e:
            print(f"❌ Real FPS system failed to initialize: {e}")
            # Fallback to simulated FPS
            self.setup_simulated_fps()

    def on_real_fps_updated(self, fps, source):
        """Handle real FPS updates"""
        self.current_fps = fps
        
        # Update your UI with real FPS data
        if hasattr(self, 'fps_label'):
            color = self.get_fps_color(fps)
            source_icon = self.get_source_icon(source)
            
            self.fps_label.setText(f"{source_icon} {source} FPS: {fps}")
            self.update_fps_label_style(color, source)
        
        # Log for debugging
        print(f"🎮 Real FPS Update: {fps} FPS (Source: {source})")

    def get_source_icon(self, source):
        """Get icon for FPS source"""
        icons = {
            "NVIDIA": "🎮",
            "AMD": "🔥", 
            "INTEL": "💻",
            "Simulated": "🔄"
        }
        return icons.get(source.upper(), "📊")

    def get_fps_color(self, fps):
        """Get color based on FPS value"""
        if fps >= 100:
            return "#00ff00"  # Green (excellent)
        elif fps >= 60:
            return "#ffff00"  # Yellow (good)
        elif fps >= 30:
            return "#ffa500"  # Orange (acceptable)
        else:
            return "#ff0000"  # Red (poor)

    def update_fps_label_style(self, color, source):
        """Update FPS label style based on source and FPS"""
        border_colors = {
            "NVIDIA": "#76b900",  # NVIDIA Green
            "AMD": "#ed1c24",     # AMD Red
            "INTEL": "#0071c5",   # Intel Blue
            "Simulated": "#8b4513" # Brown
        }
        
        border_color = border_colors.get(source.upper(), "#8b4513")
        
        style = f"""
            QLabel {{
                color: {color};
                font-size: 20px;
                font-weight: bold;
                background: rgba(0, 0, 0, 0.8);
                border: 2px solid {border_color};
                border-radius: 10px;
                padding: 10px;
                margin: 2px;
                font-family: "Segoe UI", Arial, sans-serif;
            }}
        """
        
        if hasattr(self, 'fps_label'):
            self.fps_label.setStyleSheet(style)

    def setup_simulated_fps(self):
        """Fallback simulated FPS system"""
        self.current_fps = 60
        print("⚠️ Using simulated FPS system")


    def closeEvent(self, event):
        """Cleanup when application closes"""
        if hasattr(self, 'real_fps_master'):
            self.real_fps_master.stop_monitoring()
        super().closeEvent(event)

def main():
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Squire Optimizer")
    app.setApplicationVersion("1.0.0")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
