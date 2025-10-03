import customtkinter as ctk
import time
import threading
from datetime import datetime
from typing import Callable, List, Optional, Dict


class InteractiveOverlay(ctk.CTkToplevel):
    def __init__(self, parent: Optional[ctk.CTk] = None):
        super().__init__(parent)
        self.parent = parent

        # Window configuration for persistence
        self.title("Squire Optimizer - Control Panel")
        self.geometry("400x700")
        self.resizable(False, False)

        # CRITICAL: Configure for proper window management
        try:
            self.attributes('-topmost', True)
        except Exception:
            pass
        try:
            self.overrideredirect(False)
        except Exception:
            pass
        try:
            if parent is not None:
                self.transient(parent)
        except Exception:
            pass

        # State tracking
        self._is_visible = False
        self._initialized = False
        self.performance_profiles = None
        self.recent_optimizations: List[Dict] = []

        # Callbacks
        self.profile_selected_callback: Optional[Callable[[str], None]] = None
        self.fps_limit_changed_callback: Optional[Callable[[int], None]] = None

        # Setup UI immediately
        self.setup_ui()
        self._initialized = True

        # Start hidden but properly initialized
        self.withdraw()

        # Handle window close properly
        self.protocol("WM_DELETE_WINDOW", self.hide_overlay)

        print("✅ Overlay initialized (ready to show)")

    def setup_ui(self):
        """Setup the overlay UI - called only once"""
        # Header
        header = ctk.CTkFrame(self)
        header.pack(fill="x", padx=20, pady=20)

        title = ctk.CTkLabel(header, text="🎮 Squire Optimizer", font=ctk.CTkFont(size=20, weight="bold"))
        title.pack(pady=10)

        # Status indicator
        self.status_label = ctk.CTkLabel(header, text="🟢 Ready", text_color="lightgreen")
        self.status_label.pack()

        # Notification area
        self.notification_frame = ctk.CTkFrame(self, height=80)
        self.notification_frame.pack(fill="x", padx=20, pady=10)
        self.notification_frame.pack_propagate(False)

        self.notification_label = ctk.CTkLabel(self.notification_frame, text="", wraplength=360, justify="center")
        self.notification_label.pack(expand=True)

        # Performance Profiles Section
        profiles_frame = ctk.CTkFrame(self)
        profiles_frame.pack(fill="x", padx=20, pady=10)

        profiles_label = ctk.CTkLabel(profiles_frame, text="Performance Profiles", font=ctk.CTkFont(weight="bold"))
        profiles_label.pack(anchor="w", padx=10, pady=5)

        # Profile buttons
        self.profile_buttons = {}
        profiles = [
            ("⚡ High Performance", "high_performance"),
            ("🎮 Gaming Mode", "gaming"),
            ("⚖️ Balanced", "balanced"),
            ("🔋 Battery Saver", "battery_saver"),
        ]

        for display_name, profile_name in profiles:
            btn = ctk.CTkButton(profiles_frame, text=display_name, command=lambda p=profile_name: self.on_profile_selected(p))
            btn.pack(fill="x", padx=10, pady=2)
            self.profile_buttons[profile_name] = btn

        # Recent Optimizations Panel
        recent_frame = ctk.CTkFrame(self)
        recent_frame.pack(fill="x", padx=20, pady=10)

        recent_label = ctk.CTkLabel(recent_frame, text="Recent Optimizations", font=ctk.CTkFont(weight="bold"))
        recent_label.pack(anchor="w", padx=10, pady=5)

        self.recent_list = ctk.CTkScrollableFrame(recent_frame, height=120)
        self.recent_list.pack(fill="x", padx=10, pady=5)
        self.update_recent_list()

        # Close button
        close_btn = ctk.CTkButton(self, text="Close", command=self.hide_overlay, fg_color="transparent", border_width=2)
        close_btn.pack(pady=20)

        # Force UI update
        try:
            self.update_idletasks()
        except Exception:
            pass

    def show_overlay(self) -> bool:
        """Show the overlay window with proper focus management"""
        try:
            if not self._initialized:
                print("❌ Overlay not properly initialized")
                return False

            # CRITICAL: Ensure window is properly mapped
            self.deiconify()
            try:
                self.lift()
                self.focus_force()
                self.attributes('-topmost', True)
            except Exception:
                pass

            # Update geometry to ensure proper display
            try:
                self.update_idletasks()
                self.update()
            except Exception:
                pass

            self._is_visible = True
            print("🔓 Overlay shown and focused")
            return True

        except Exception as e:
            print(f"❌ Show overlay failed: {e}")
            self._is_visible = False
            return False

    def hide_overlay(self) -> bool:
        """Hide the overlay window"""
        try:
            if self.winfo_exists():
                self.withdraw()
            self._is_visible = False
            print("🔒 Overlay hidden")
            return True
        except Exception as e:
            print(f"❌ Hide overlay failed: {e}")
            return False

    def toggle_overlay(self) -> bool:
        """Toggle overlay visibility with proper state management"""
        try:
            current_state = self.is_visible()
            if current_state:
                return self.hide_overlay()
            else:
                return self.show_overlay()
        except Exception as e:
            print(f"❌ Toggle overlay failed: {e}")
            return False

    def is_visible(self) -> bool:
        """Check if overlay is currently visible"""
        try:
            return self._is_visible and self.winfo_exists() and self.winfo_viewable()
        except Exception:
            return False

    # Callbacks wiring
    def connect_profile_selected(self, callback: Callable[[str], None]):
        self.profile_selected_callback = callback

    def connect_fps_limit_changed(self, callback: Callable[[int], None]):
        self.fps_limit_changed_callback = callback

    def on_profile_selected(self, profile_name: str):
        self.status_label.configure(text="🔄 Applying...", text_color="yellow")
        if self.profile_selected_callback:
            try:
                self.profile_selected_callback(profile_name)
            except Exception as e:
                print(f"❌ profile_selected callback error: {e}")

    def on_fps_limit_changed(self, fps_limit: int):
        if self.fps_limit_changed_callback:
            try:
                self.fps_limit_changed_callback(fps_limit)
            except Exception as e:
                print(f"❌ fps_limit_changed callback error: {e}")

    # Recent list
    def add_recent_optimization(self, profile_name: str, optimizations: List[str], game_name: Optional[str] = None):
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
        for widget in self.recent_list.winfo_children():
            widget.destroy()
        if not self.recent_optimizations:
            empty_label = ctk.CTkLabel(self.recent_list, text="No recent optimizations", text_color="gray", font=ctk.CTkFont(size=12))
            empty_label.pack(pady=20)
            return
        for optimization in self.recent_optimizations:
            item_frame = ctk.CTkFrame(self.recent_list, height=40)
            item_frame.pack(fill="x", pady=2)
            item_frame.pack_propagate(False)
            time_str = optimization["timestamp"].strftime("%H:%M")
            profile_display = self.get_profile_display_name(optimization["profile"])
            main_text = f"{time_str} • {profile_display}"
            if optimization.get("game"):
                main_text += f" • {optimization['game']}"
            main_label = ctk.CTkLabel(item_frame, text=main_text, font=ctk.CTkFont(size=11, weight="bold"))
            main_label.pack(anchor="w", padx=10, pady=(5, 0))
            details_text = f"{optimization['optimization_count']} optimizations applied"
            details_label = ctk.CTkLabel(item_frame, text=details_text, font=ctk.CTkFont(size=10), text_color="lightblue")
            details_label.pack(anchor="w", padx=10, pady=(0, 5))

    @staticmethod
    def get_profile_display_name(profile_name: str) -> str:
        profile_display_map = {
            "high_performance": "⚡ High Perf",
            "gaming": "🎮 Gaming",
            "balanced": "⚖️ Balanced",
            "battery_saver": "🔋 Battery",
        }
        return profile_display_map.get(profile_name, profile_name)

    # Notifications
    def show_optimization_result(self, success: bool, profile_name: str, optimizations: Optional[List[str]] = None, game_name: Optional[str] = None):
        if success:
            count = len(optimizations) if optimizations else 0
            self.notification_label.configure(text=f"✅ {profile_name} profile applied!\n{count} optimizations", text_color="lightgreen")
            if optimizations:
                self.add_recent_optimization(profile_name, optimizations, game_name)
        else:
            self.notification_label.configure(text=f"❌ Failed to apply {profile_name}", text_color="red")
        def clear_notification():
            time.sleep(3)
            try:
                self.notification_label.configure(text="")
            except Exception:
                pass
        threading.Thread(target=clear_notification, daemon=True).start()
