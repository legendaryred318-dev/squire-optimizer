import sys
import os
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QLabel, QPushButton, QTextEdit, 
                             QProgressBar, QGroupBox, QGridLayout, QMessageBox,
                             QComboBox, QCheckBox, QApplication)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont

# Safe import handling
try:
    # Add the src directory to Python path
    src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, src_dir)
    
    from core.system_monitor import SystemMonitor
    from core.optimizations import SystemOptimizations
    print("✅ Core modules imported successfully")
except ImportError as e:
    print(f"❌ Core import error: {e}")
    # Create dummy classes for fallback
    class SystemMonitor:
        def get_system_info(self): 
            return {
                'cpu': {'cpu_usage': 0},
                'memory': {'percentage': 0},
                'system': {'os': 'Windows', 'hostname': 'Unknown'}
            }
    class SystemOptimizations:
        def clean_temp_files(self): 
            return {'status': 'error', 'message': 'Module not loaded'}
        def optimize_network(self): 
            return {'status': 'error', 'message': 'Module not loaded'}
        def set_high_performance_power_plan(self): 
            return {'status': 'error', 'message': 'Module not loaded'}
        def gaming_optimizations(self):
            return {'status': 'error', 'message': 'Module not loaded'}
        def optimize_specific_game(self, game_name):
            return {'status': 'error', 'message': 'Module not loaded'}

class MainWindow(QMainWindow):
    def __init__(self, system_monitor: SystemMonitor):
        super().__init__()
        self.system_monitor = system_monitor
        self.optimizer = SystemOptimizations()
        
        self.setup_ui()
        self.setup_timers()
        self.connect_signals()
        
    def setup_ui(self):
        """Setup the main window UI"""
        self.setWindowTitle("⚔️ Squire Optimizer - Medieval Power. Modern Performance. ⚔️")
        self.setGeometry(100, 100, 1000, 700)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Header - Enhanced for medieval theme
        header = QLabel("⚔️ Squire Optimizer - Medieval Power. Modern Performance. ⚔️")
        header_font = QFont("Georgia", 16, QFont.Bold)
        header.setFont(header_font)
        header.setAlignment(Qt.AlignCenter)
        header.setProperty("class", "header")  # This will use our CSS class
        main_layout.addWidget(header)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 2px solid #8B4513;
                background-color: #34495e;
            }
            QTabBar::tab {
                background-color: #2c3e50;
                color: white;
                padding: 10px;
                margin: 2px;
                border-radius: 5px;
            }
            QTabBar::tab:selected {
                background-color: #8B4513;
            }
        """)
        main_layout.addWidget(self.tab_widget)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_optimization_tab()
        self.create_gaming_tab()
        self.create_system_tab()
        self.create_smart_dashboard_tab()
        
        # Status bar
        self.statusBar().showMessage("🛡️ Ready - Squire Optimizer Active")

    def create_smart_dashboard_tab(self):
        """Create smart dashboard with auto-detection and benchmarking"""
        smart_tab = QWidget()
        layout = QVBoxLayout(smart_tab)
        
        # Auto-Detection Section
        detection_group = QGroupBox("🎯 Smart Game Detection")
        detection_layout = QVBoxLayout(detection_group)
        
        self.detection_status = QLabel("🟡 Game detection: Inactive")
        self.detection_status.setStyleSheet("font-weight: bold; font-size: 12px;")
        
        self.running_games_label = QLabel("No games detected")
        self.running_games_label.setStyleSheet("color: #666; font-size: 11px;")
        
        self.toggle_detection_btn = QPushButton("🟢 Start Auto-Detection")
        self.toggle_detection_btn.clicked.connect(self.toggle_game_detection)
        
        detection_layout.addWidget(self.detection_status)
        detection_layout.addWidget(self.running_games_label)
        detection_layout.addWidget(self.toggle_detection_btn)
        
        # Benchmarking Section
        benchmark_group = QGroupBox("📊 Performance Benchmarking")
        benchmark_layout = QVBoxLayout(benchmark_group)
        
        self.benchmark_status = QLabel("Ready for benchmarking")
        
        self.quick_scan_btn = QPushButton("⚡ Quick System Scan")
        self.quick_scan_btn.clicked.connect(self.quick_system_scan)
        
        self.start_benchmark_btn = QPushButton("🚀 Start Optimization Benchmark")
        self.start_benchmark_btn.clicked.connect(self.start_optimization_benchmark)
        
        self.benchmark_results = QTextEdit()
        self.benchmark_results.setMaximumHeight(120)
        self.benchmark_results.setReadOnly(True)
        
        benchmark_layout.addWidget(self.benchmark_status)
        benchmark_layout.addWidget(self.quick_scan_btn)
        benchmark_layout.addWidget(self.start_benchmark_btn)
        benchmark_layout.addWidget(QLabel("Latest Results:"))
        benchmark_layout.addWidget(self.benchmark_results)
        
        # Add to main layout
        layout.addWidget(detection_group)
        layout.addWidget(benchmark_group)
        layout.addStretch()
        
        # Add this as a new tab
        self.tab_widget.addTab(smart_tab, "🤖 Smart Dashboard")
        
        # Initialize game detector
        self.setup_game_detector()

    def setup_game_detector(self):
        """Initialize the game detection system"""
        try:
            from core.game_detector import GameDetector
            self.game_detector = GameDetector()
            print("✅ Game detector initialized")
        except Exception as e:
            print(f"❌ Game detector setup failed: {e}")
            self.game_detector = None

    def toggle_game_detection(self):
        """Toggle game auto-detection on/off"""
        try:
            if not hasattr(self, 'game_detector') or not self.game_detector:
                QMessageBox.warning(self, "Feature Unavailable", "Game detection system not available.")
                return
            
            if not self.game_detector.detection_active:
                # Start detection
                self.game_detector.start_detection(self.on_game_detected)
                self.detection_status.setText("🟢 Game detection: Active")
                self.toggle_detection_btn.setText("🔴 Stop Auto-Detection")
                self.update_running_games_display()
            else:
                # Stop detection
                self.game_detector.stop_detection()
                self.detection_status.setText("🟡 Game detection: Inactive")
                self.toggle_detection_btn.setText("🟢 Start Auto-Detection")
                self.running_games_label.setText("No games detected")
                
        except Exception as e:
            QMessageBox.critical(self, "Detection Error", f"Could not toggle detection: {e}")

    def on_game_detected(self, game_name: str):
        """Called when a new game is detected - THREAD-SAFE VERSION"""
        try:
            # Use Qt's signal system to safely update UI from main thread
            from PyQt5.QtCore import QTimer
            QTimer.singleShot(0, lambda: self._show_game_detected_alert(game_name))
            
        except Exception as e:
            print(f"Game detection handler error: {e}")

    def _show_game_detected_alert(self, game_name: str):
        """Show game detection alert in main thread"""
        try:
            reply = QMessageBox.question(
                self,
                "Game Detected! 🎮",
                f"{game_name} is running!\n\nWould you like to apply optimizations automatically?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.Yes
            )
            
            if reply == QMessageBox.Yes:
                self.apply_game_optimizations(game_name)
                
            # Update display
            self.update_running_games_display()
            
        except Exception as e:
            print(f"Game alert error: {e}")

    def apply_game_optimizations(self, game_name: str):
        """Apply optimizations for specific game"""
        try:
            # Map game names to optimization functions
            optimization_map = {
                'Minecraft': self.on_minecraft_optimize,
                'Roblox': self.on_roblox_optimize,
                'Valorant': self.on_valorant_optimize,
                'CS2': self.on_cs2_optimize,
                'Fortnite': self.on_fortnite_optimize
            }
            
            if game_name in optimization_map:
                optimization_map[game_name]()
                QMessageBox.information(self, "Optimizations Applied", 
                                      f"✅ {game_name} optimizations applied!")
            else:
                self.on_basic_optimize()
                QMessageBox.information(self, "General Optimizations Applied", 
                                      f"✅ General gaming optimizations applied for {game_name}!")
                
        except Exception as e:
            QMessageBox.warning(self, "Optimization Failed", f"Could not apply optimizations: {e}")

    def on_minecraft_optimize(self):
        """Minecraft-specific optimizations"""
        try:
            # Set Minecraft optimizations
            self.game_combo.setCurrentText("Minecraft")
            result = self.optimizer.optimize_specific_game("Minecraft")
            if result['status'] == 'success':
                print(f"Minecraft optimization: {result['message']}")
        except Exception as e:
            print(f"Minecraft optimization error: {e}")

    def on_roblox_optimize(self):
        """Roblox-specific optimizations"""
        try:
            self.game_combo.setCurrentText("Roblox")
            result = self.optimizer.optimize_specific_game("Roblox")
            if result['status'] == 'success':
                print(f"Roblox optimization: {result['message']}")
        except Exception as e:
            print(f"Roblox optimization error: {e}")

    def on_valorant_optimize(self):
        """Valorant-specific optimizations"""
        try:
            self.game_combo.setCurrentText("Valorant")
            result = self.optimizer.optimize_specific_game("Valorant")
            if result['status'] == 'success':
                print(f"Valorant optimization: {result['message']}")
        except Exception as e:
            print(f"Valorant optimization error: {e}")

    def on_cs2_optimize(self):
        """CS2-specific optimizations"""
        try:
            self.game_combo.setCurrentText("CS2")
            result = self.optimizer.optimize_specific_game("CS2")
            if result['status'] == 'success':
                print(f"CS2 optimization: {result['message']}")
        except Exception as e:
            print(f"CS2 optimization error: {e}")

    def on_fortnite_optimize(self):
        """Fortnite-specific optimizations"""
        try:
            self.game_combo.setCurrentText("Fortnite")
            result = self.optimizer.optimize_specific_game("Fortnite")
            if result['status'] == 'success':
                print(f"Fortnite optimization: {result['message']}")
        except Exception as e:
            print(f"Fortnite optimization error: {e}")

    def update_running_games_display(self):
        """Update the running games display"""
        try:
            if hasattr(self, 'game_detector') and self.game_detector:
                games = self.game_detector.get_running_games()
                if games:
                    self.running_games_label.setText(f"Running: {', '.join(games)}")
                else:
                    self.running_games_label.setText("No games detected")
        except Exception:
            self.running_games_label.setText("Detection unavailable")

    def quick_system_scan(self):
        """Perform a quick system performance scan"""
        try:
            from core.benchmark import PerformanceBenchmark
            if not hasattr(self, 'benchmark'):
                self.benchmark = PerformanceBenchmark()
            
            results = self.benchmark.quick_system_scan()
            
            message = (
                f"📊 Quick System Scan Results:\n\n"
                f"• CPU Usage: {results['cpu_usage']}%\n"
                f"• Memory Usage: {results['memory_usage']}%\n"
                f"• Running Processes: {results['running_processes']}\n"
                f"• System Health: {results['system_health']}\n"
                f"• Timestamp: {results['timestamp']}"
            )
            
            self.benchmark_results.setPlainText(message)
            QMessageBox.information(self, "Scan Complete", "Quick system scan completed!")
            
        except Exception as e:
            QMessageBox.warning(self, "Scan Failed", f"Could not complete scan: {e}")

    def start_optimization_benchmark(self):
        """Start before/after optimization benchmark"""
        try:
            from core.benchmark import PerformanceBenchmark
            if not hasattr(self, 'benchmark'):
                self.benchmark = PerformanceBenchmark()
            
            benchmark = self.benchmark.start_benchmark("System Optimization")
            
            # Perform optimizations
            self.on_basic_optimize()
            
            # End benchmark
            results = self.benchmark.end_benchmark(benchmark['id'])
            
            if results and 'improvements' in results:
                message = (
                    f"🚀 Optimization Benchmark Results:\n\n"
                    f"• CPU Improvement: {results['improvements']['cpu_improvement']:+.1f}%\n"
                    f"• Memory Improvement: {results['improvements']['memory_improvement']:+.1f}%\n"
                    f"• Overall Score: {results['improvements']['overall_score']}/100\n"
                    f"• Duration: {results['start_time']} to {results['end_time']}"
                )
                
                self.benchmark_results.setPlainText(message)
                QMessageBox.information(self, "Benchmark Complete", "Optimization benchmark completed!")
            
        except Exception as e:
            QMessageBox.warning(self, "Benchmark Failed", f"Could not complete benchmark: {e}")
        
    def create_dashboard_tab(self):
        """Create the dashboard tab with live monitoring"""
        dashboard_tab = QWidget()
        layout = QVBoxLayout(dashboard_tab)
        
        # Add the live monitoring dashboard
        try:
            from gui.live_monitor import LiveSystemMonitor
            self.live_monitor = LiveSystemMonitor()
            layout.addWidget(self.live_monitor)
            print("✅ Live monitor integrated successfully")
        except Exception as e:
            error_label = QLabel(f"❌ Live monitoring unavailable: {e}")
            error_label.setStyleSheet("color: red; font-weight: bold;")
            layout.addWidget(error_label)
            print(f"❌ Live monitor failed: {e}")
        
        # Quick actions group
        actions_group = QGroupBox("⚡ Quick Actions")
        actions_layout = QHBoxLayout(actions_group)
        
        # Action buttons
        self.clean_btn = QPushButton("🧹 Clean Temp Files")
        self.optimize_btn = QPushButton("⚡ Optimize System")
        self.game_btn = QPushButton("🎮 Gaming Mode")
        self.services_btn = QPushButton("🔧 Disable Services")
        
        # Apply medieval styling to buttons
        for btn in [self.clean_btn, self.optimize_btn, self.game_btn, self.services_btn]:
            btn.setProperty("special", "gaming")
        
        actions_layout.addWidget(self.clean_btn)
        actions_layout.addWidget(self.optimize_btn)
        actions_layout.addWidget(self.game_btn)
        actions_layout.addWidget(self.services_btn)
        
        layout.addWidget(actions_group)
        
        # System info display (simplified since we have live monitor)
        info_group = QGroupBox("📋 System Summary")
        info_layout = QVBoxLayout(info_group)
        self.system_info_text = QTextEdit()
        self.system_info_text.setReadOnly(True)
        self.system_info_text.setMaximumHeight(150)
        info_layout.addWidget(self.system_info_text)
        
        layout.addWidget(info_group)
        
        self.tab_widget.addTab(dashboard_tab, "📊 Dashboard")
        
        # Update system info
        self.update_system_summary()
        
    def create_optimization_tab(self):
        """Create optimization tab with all features"""
        optimization_tab = QWidget()
        layout = QVBoxLayout(optimization_tab)
        
        # Info label
        info_label = QLabel("🔧 Safe system optimizations that actually work!")
        info_label.setStyleSheet("font-weight: bold; color: #2c3e50; padding: 10px;")
        layout.addWidget(info_label)
        
        # Optimization buttons
        self.clean_btn = QPushButton("🧹 Clean Temporary Files")
        self.clean_btn.setStyleSheet("""
            QPushButton {
                background-color: #8B4513;
                color: white;
                border: 2px solid #654321;
                border-radius: 5px;
                padding: 10px;
                font-weight: bold;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: #A0522D;
            }
        """)
        
        self.network_btn = QPushButton("🌐 Optimize Network Settings")
        self.network_btn.setStyleSheet("""
            QPushButton {
                background-color: #8B4513;
                color: white;
                border: 2px solid #654321;
                border-radius: 5px;
                padding: 10px;
                font-weight: bold;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: #A0522D;
            }
        """)
        
        self.power_btn = QPushButton("⚡ Set High Performance Power Plan")
        self.power_btn.setStyleSheet("""
            QPushButton {
                background-color: #8B4513;
                color: white;
                border: 2px solid #654321;
                border-radius: 5px;
                padding: 10px;
                font-weight: bold;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: #A0522D;
            }
        """)
        
        # Separator
        separator = QLabel("—" * 50)
        separator.setAlignment(Qt.AlignCenter)
        separator.setStyleSheet("color: #8B4513; font-size: 16px; padding: 10px;")
        
        # Master optimize button with medieval styling
        self.master_btn = QPushButton("⚔️ ROYAL OPTIMIZATION DECREE ⚔️")
        self.master_btn.setProperty("special", "gaming")  # Apply gaming style
        
        # Add all widgets
        layout.addWidget(self.clean_btn)
        layout.addWidget(self.network_btn)
        layout.addWidget(self.power_btn)
        layout.addWidget(separator)
        layout.addWidget(self.master_btn)
        layout.addStretch()
        
        self.tab_widget.addTab(optimization_tab, "⚡ Optimizations")
        
    def create_gaming_tab(self):
        """Create enhanced gaming tab with Minecraft & Roblox support"""
        gaming_tab = QWidget()
        layout = QVBoxLayout(gaming_tab)
        
        # Game Selection Group
        game_group = QGroupBox("🎯 Select Game for Optimization")
        game_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #8B4513;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #34495e;
                color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        game_layout = QVBoxLayout(game_group)
        
        self.game_combo = QComboBox()
        games = self.optimizer.game_optimizer.get_supported_games()
        self.game_combo.addItems(games)
        self.game_combo.setStyleSheet("""
            QComboBox {
                background-color: #2c3e50;
                color: white;
                border: 2px solid #8B4513;
                border-radius: 5px;
                padding: 8px;
                min-width: 200px;
                font-size: 12px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                image: none;
                border: none;
            }
        """)
        game_layout.addWidget(self.game_combo)
        
        # Optimization Info
        info_label = QLabel("Optimize your system for specific games")
        info_label.setStyleSheet("color: #bdc3c7; font-style: italic; padding: 5px;")
        game_layout.addWidget(info_label)
        
        # Tips Display
        self.tips_text = QTextEdit()
        self.tips_text.setMaximumHeight(120)
        self.tips_text.setReadOnly(True)
        self.tips_text.setStyleSheet("""
            QTextEdit {
                background-color: #2c3e50;
                color: white;
                border: 2px solid #8B4513;
                border-radius: 5px;
                padding: 10px;
                font-size: 11px;
            }
        """)
        game_layout.addWidget(QLabel("💡 Game Tips:"))
        game_layout.addWidget(self.tips_text)
        
        # Optimize Button
        self.optimize_game_btn = QPushButton("🚀 Optimize for Selected Game")
        self.optimize_game_btn.setProperty("special", "gaming")  # Special gaming style
        
        # Add all to main layout
        layout.addWidget(game_group)
        layout.addWidget(self.optimize_game_btn)
        
        # Game-Specific Sections
        minecraft_group = QGroupBox("🧊 Minecraft Optimizations")
        minecraft_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #8B4513;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #34495e;
                color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        minecraft_layout = QVBoxLayout(minecraft_group)
        
        self.mc_btn = QPushButton("🧊 Optimize for Minecraft")
        self.mc_btn.setProperty("special", "gaming")  # This applies the special gaming style
        minecraft_layout.addWidget(self.mc_btn)
        
        roblox_group = QGroupBox("🎪 Roblox Optimizations")
        roblox_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #8B4513;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #34495e;
                color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        roblox_layout = QVBoxLayout(roblox_group)
        
        self.rb_btn = QPushButton("🎪 Optimize for Roblox")
        self.rb_btn.setProperty("special", "gaming")  # This applies the special gaming style
        roblox_layout.addWidget(self.rb_btn)
        
        layout.addWidget(minecraft_group)
        layout.addWidget(roblox_group)
        layout.addStretch()
        
        self.tab_widget.addTab(gaming_tab, "🎮 Gaming")
        
        # Initial tips
        self.update_game_tips(self.game_combo.currentText())
        
    def create_system_tab(self):
        """Create system info tab"""
        system_tab = QWidget()
        layout = QVBoxLayout(system_tab)
        
        # System information
        info_group = QGroupBox("🖥️ System Information")
        info_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #8B4513;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #34495e;
                color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        info_layout = QVBoxLayout(info_group)
        
        self.system_info_text = QTextEdit()
        self.system_info_text.setReadOnly(True)
        self.system_info_text.setStyleSheet("""
            QTextEdit {
                background-color: #2c3e50;
                color: white;
                border: 2px solid #8B4513;
                border-radius: 5px;
                padding: 10px;
                font-family: 'Courier New', monospace;
            }
        """)
        info_layout.addWidget(self.system_info_text)
        
        layout.addWidget(info_group)
        layout.addStretch()
        
        self.tab_widget.addTab(system_tab, "🖥️ System Info")
        
    def setup_timers(self):
        """Setup timers for real-time updates"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_system_stats)
        self.update_timer.start(2000)  # Update every 2 seconds
        
        # Update system info
        self.update_system_info()
        
    def connect_signals(self):
        """Connect button signals"""
        try:
            self.clean_btn.clicked.connect(self.on_clean_temp_files)
            self.optimize_btn.clicked.connect(self.on_basic_optimize)
            self.services_btn.clicked.connect(self.on_disable_services)
            self.network_btn.clicked.connect(self.on_optimize_network)
            self.power_btn.clicked.connect(self.on_set_power_plan)
            self.master_btn.clicked.connect(self.on_basic_optimize)
            self.optimize_game_btn.clicked.connect(self.on_optimize_game)
            self.game_btn.clicked.connect(self.on_gaming_mode)
            self.mc_btn.clicked.connect(lambda: self.game_combo.setCurrentText("Minecraft"))
            self.rb_btn.clicked.connect(lambda: self.game_combo.setCurrentText("Roblox"))
            self.game_combo.currentTextChanged.connect(self.update_game_tips)
            print("✅ All button signals connected successfully")
        except Exception as e:
            print(f"❌ Signal connection error: {e}")
        
    def update_system_stats(self):
        """Update basic system statistics (complement to live monitor)"""
        try:
            # This is now just a backup for the summary panel
            # The live monitor handles real-time updates
            self.update_system_summary()
            
        except Exception as e:
            self.statusBar().showMessage(f"Summary update error: {e}")

    def update_system_summary(self):
        """Update the system summary text"""
        try:
            system_info = self.system_monitor.get_system_info()
            
            if not system_info:
                self.system_info_text.setPlainText("System information unavailable.")
                return
                
            cpu = system_info.get('cpu', {})
            memory = system_info.get('memory', {})
            system = system_info.get('system', {})
            
            summary = f"""
🏰 <b>Squire Optimizer System Summary</b> 🏰

<b>System Information:</b>
• OS: {system.get('os', 'Unknown')} {system.get('os_version', '')}
• Architecture: {system.get('architecture', 'Unknown')}
• Hostname: {system.get('hostname', 'Unknown')}
• Boot Time: {system.get('boot_time', 'Unknown')}

<b>Hardware Overview:</b>
• CPU: {cpu.get('physical_cores', '?')} cores, {cpu.get('total_cores', '?')} threads
• Memory: {memory.get('total', 0) // (1024**3)} GB total
• Current CPU: {cpu.get('cpu_usage', 0)}% usage
• Current Memory: {memory.get('percentage', 0)}% used

<b>Status:</b> System monitoring active. All optimizations available.
"""
            self.system_info_text.setHtml(summary)
            
        except Exception as e:
            self.system_info_text.setPlainText(f"Error generating system summary: {e}")
            
    def update_system_info(self):
        """Update system information display"""
        try:
            system_info = self.system_monitor.get_system_info()
            if system_info:
                info_text = f"""
🛡️ SYSTEM INFORMATION
{'='*50}

OS: {system_info.get('system', {}).get('os', 'Unknown')}
Version: {system_info.get('system', {}).get('os_version', 'Unknown')}
Hostname: {system_info.get('system', {}).get('hostname', 'Unknown')}

CPU: {system_info.get('cpu', {}).get('total_cores', 'Unknown')} cores
Current Usage: {system_info.get('cpu', {}).get('cpu_usage', 0):.1f}%

Memory: {system_info.get('memory', {}).get('percentage', 0):.1f}% used
Available: {system_info.get('memory', {}).get('available', 0) / (1024**3):.1f} GB

Boot Time: {system_info.get('system', {}).get('boot_time', 'Unknown')}
Last Updated: {system_info.get('timestamp', 'Unknown')}
                """
                self.system_info_text.setText(info_text.strip())
        except Exception as e:
            self.system_info_text.setText(f"Error loading system info: {e}")
            
    def update_game_tips(self, game_name):
        """Update tips when game selection changes"""
        try:
            tips = self.optimizer.game_optimizer.get_game_tips(game_name)
            tips_text = f"<b>{game_name} Optimization Tips:</b><br>"
            tips_text += "<br>".join(f"• {tip}" for tip in tips)
            self.tips_text.setHtml(tips_text)
        except Exception as e:
            self.tips_text.setPlainText(f"Tips not available: {e}")

    def on_optimize_game(self):
        """Handle game optimization with backup safety"""
        try:
            selected_game = self.game_combo.currentText()

            reply = QMessageBox.question(
                self,
                "Advanced Optimization",
                f"Apply advanced optimizations for {selected_game}?\n\n"
                "✅ Real registry tweaks\n"
                "✅ Process priority optimization\n"
                "✅ Automatic backup created\n"
                "✅ Game-specific enhancements\n\n"
                "This will create a backup before making changes.",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.Yes,
            )

            if reply == QMessageBox.Yes:
                result = self.optimizer.advanced_optimize_game(selected_game)
            else:
                result = self.optimizer.optimize_game(selected_game)
            
            if result['status'] == 'success':
                # Build success message
                message = f"🎮 {result['game']} Optimization Complete!<br><br>"
                message += "<b>Applied Optimizations:</b><br>"
                message += "<br>".join(f"✅ {opt}" for opt in result['optimizations'])
                
                if result.get('backup_created'):
                    message += f"<br><br>📂 <b>Safety Backup:</b> {result.get('backup_name', '')}"

                if 'recommendations' in result:
                    message += "<br><br><b>Recommendations:</b><br>"
                    message += "<br>".join(f"💡 {rec}" for rec in result['recommendations'])
                
                # Create custom message box
                msg = QMessageBox()
                msg.setWindowTitle("Game Optimization Complete")
                msg.setTextFormat(Qt.RichText)
                msg.setText(message)
                msg.exec_()
                
            else:
                QMessageBox.warning(self, "Optimization Failed", result['message'])
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Game optimization error: {e}")

    def on_gaming_mode(self):
        """Handle gaming mode button click - apply quick gaming optimizations"""
        try:
            # Apply quick gaming optimizations
            results = []
            
            # Set power plan
            power_result = self.optimizer.set_high_performance_power_plan()
            if power_result['status'] == 'success':
                results.append("✅ High performance power plan activated")
            
            # Basic network optimization
            network_result = self.optimizer.optimize_network()
            if network_result['status'] == 'success':
                results.append("✅ Network gaming optimizations applied")
            
            # Clean temp files
            clean_result = self.optimizer.clean_temp_files()
            if clean_result['status'] == 'success':
                results.append(f"✅ Cleaned {clean_result['cleaned_files']} temp files")
            
            # Switch to gaming tab
            self.tab_widget.setCurrentIndex(2)
            
            # Show results
            message = "🎮 Gaming Mode Activated!\n\n"
            message += "Applied optimizations:\n"
            message += "\n".join(results)
            message += "\n\n💡 For game-specific optimizations, select your game in the Gaming tab!"
            
            QMessageBox.information(self, "Gaming Mode Activated", message)
            
        except Exception as e:
            QMessageBox.warning(self, "Gaming Mode Error", f"Could not activate gaming mode: {e}")

    def on_disable_services(self):
        """Handle disable services button click"""
        try:
            # For now, show a message about this feature
            QMessageBox.information(
                self,
                "Service Optimization",
                "🔧 Service optimization will be available in the next update!\n\n"
                "This feature will safely disable unnecessary background services\n"
                "to free up system resources for gaming and performance.\n\n"
                "Coming soon in the next version!"
            )
        except Exception as e:
            QMessageBox.warning(self, "Feature Info", f"Could not show info: {e}")
        
    def on_clean_temp_files(self):
        """Handle clean temp files button click"""
        try:
            result = self.optimizer.clean_temp_files()
            if result['status'] == 'success':
                message = f"✅ Successfully cleaned {result['cleaned_files']} files!\n"
                message += f"📦 Freed up {result['cleaned_size_mb']} MB of space"
                QMessageBox.information(self, "Cleanup Complete", message)
            else:
                QMessageBox.warning(self, "Cleanup Failed", result['message'])
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Cleanup error: {e}")
        
    def on_basic_optimize(self):
        """Handle basic optimize button click - does all optimizations"""
        try:
            # Run all basic optimizations
            clean_result = self.optimizer.clean_temp_files()
            network_result = self.optimizer.optimize_network()
            power_result = self.optimizer.set_high_performance_power_plan()
            
            # Build results message
            message = "⚡ System Optimization Complete!\n\n"
            
            if clean_result['status'] == 'success':
                message += f"✅ Cleaned {clean_result['cleaned_files']} files\n"
            else:
                message += f"⚠️ Cleanup: {clean_result['message']}\n"
                
            if network_result['status'] == 'success':
                message += f"✅ Network optimized ({len(network_result['results'])} changes)\n"
            else:
                message += f"⚠️ Network: {network_result['message']}\n"
                
            if power_result['status'] == 'success':
                message += f"✅ Power plan optimized\n"
            else:
                message += f"⚠️ Power: {power_result['message']}\n"
                
            QMessageBox.information(self, "Optimization Complete", message)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Optimization error: {e}")
            
    def on_disable_services(self):
        """Handle disable services button click"""
        try:
            result = self.optimizer.disable_unnecessary_services()
            if result['status'] == 'success':
                message = "Services optimized:\n" + "\n".join([f"• {service}" for service in result['results']])
                QMessageBox.information(self, "🔧 Services Optimized", message)
            else:
                QMessageBox.warning(self, "⚠️ Admin Required", result['message'])
        except Exception as e:
            QMessageBox.warning(self, "❌ Error", f"Service optimization failed: {e}")
            
    def on_optimize_network(self):
        """Handle optimize network button click"""
        try:
            result = self.optimizer.optimize_network()
            if result['status'] == 'success':
                message = "🌐 Network Optimization Complete!\n\n"
                message += "• " + "\n• ".join(result['results'])
                QMessageBox.information(self, "Network Optimized", message)
            else:
                QMessageBox.warning(self, "Network Error", result['message'])
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Network optimization error: {e}")
            
    def on_set_power_plan(self):
        """Handle set power plan button click"""
        try:
            result = self.optimizer.set_high_performance_power_plan()
            QMessageBox.information(self, "Power Plan", result['message'])
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Power plan error: {e}")
            

# Safe execution
if __name__ == "__main__":
    # Test the window independently
    app = QApplication(sys.argv)
    monitor = SystemMonitor()
    window = MainWindow(monitor)
    window.show()
    sys.exit(app.exec_())