"""
UI module for the main application window.
Handles all GUI components and user interactions.
"""

import tkinter as tk
from tkinter import ttk
from timer import Timer
from storage import Storage
from stats import StatsWindow


class MainWindow:
    """Main application window with timer and controls."""

    def __init__(self, root):
        """
        Initialize the Main Window.
        
        Args:
            root: Root Tkinter window.
        """
        self.root = root
        self.root.title("Smart Study Timer")
        self.root.geometry("500x520")
        self.root.resizable(False, False)
        
        # Set modern theme colors
        self.bg_color = "#0F1419"
        self.fg_color = "#FFFFFF"
        self.accent_color = "#00D4FF"
        self.success_color = "#00FF6B"
        self.warning_color = "#FFB700"
        
        # Set window background
        self.root.configure(bg=self.bg_color)

        # Initialize components
        self.timer = Timer()
        self.storage = Storage()
        self.stats_window = StatsWindow(root)

        # Set up UI
        self._create_widgets()
        self._start_timer_tick()

    def _create_widgets(self):
        """Create and arrange all UI widgets."""
        # Main frame with dark background
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Title
        title_label = tk.Label(
            main_frame,
            text="⏱ Smart Study Timer",
            font=("Arial", 20, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=15)

        # Timer display - showing minutes only
        self.timer_label = tk.Label(
            main_frame,
            text="25",
            font=("Arial", 120, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        self.timer_label.pack(pady=10)
        
        # Minutes label
        minutes_label = tk.Label(
            main_frame,
            text="minutes",
            font=("Arial", 16),
            bg=self.bg_color,
            fg=self.fg_color
        )
        minutes_label.pack()

        # Mode selection frame
        mode_frame = tk.Frame(main_frame, bg="#1A1F27", relief=tk.FLAT, bd=1)
        mode_frame.pack(fill=tk.X, pady=15)
        
        mode_label = tk.Label(
            mode_frame,
            text="Timer Mode",
            font=("Arial", 11, "bold"),
            bg="#1A1F27",
            fg=self.accent_color
        )
        mode_label.pack(anchor=tk.W, padx=10, pady=(8, 5))

        self.mode_var = tk.StringVar(value="pomodoro")

        pomodoro_radio = tk.Radiobutton(
            mode_frame,
            text="Pomodoro (25 min)",
            variable=self.mode_var,
            value="pomodoro",
            command=self._on_mode_change,
            bg="#1A1F27",
            fg=self.fg_color,
            selectcolor="#00D4FF",
            activebackground="#1A1F27",
            activeforeground=self.accent_color
        )
        pomodoro_radio.pack(anchor=tk.W, padx=20, pady=2)

        custom_frame = tk.Frame(mode_frame, bg="#1A1F27")
        custom_frame.pack(anchor=tk.W, padx=20, pady=5)

        custom_radio = tk.Radiobutton(
            custom_frame,
            text="Custom (minutes):",
            variable=self.mode_var,
            value="custom",
            command=self._on_mode_change,
            bg="#1A1F27",
            fg=self.fg_color,
            selectcolor="#00D4FF",
            activebackground="#1A1F27",
            activeforeground=self.accent_color
        )
        custom_radio.pack(side=tk.LEFT, padx=0, pady=5)

        self.custom_minutes_var = tk.StringVar(value="25")
        self.custom_entry = tk.Entry(
            custom_frame,
            textvariable=self.custom_minutes_var,
            width=8,
            font=("Arial", 11),
            bg="#252D3A",
            fg=self.accent_color,
            insertbackground=self.accent_color,
            relief=tk.FLAT,
            bd=2
        )
        self.custom_entry.pack(side=tk.LEFT, padx=8)

        # Control buttons frame - larger and more visible
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=25)

        self.start_btn = tk.Button(
            button_frame,
            text="▶ START",
            command=self._on_start_click,
            font=("Arial", 13, "bold"),
            bg=self.success_color,
            fg="#000000",
            relief=tk.FLAT,
            bd=0,
            padx=30,
            pady=15,
            cursor="hand2",
            activebackground="#00DD5F",
            activeforeground="#000000"
        )
        self.start_btn.pack(side=tk.LEFT, padx=8, fill=tk.BOTH, expand=True)

        self.pause_btn = tk.Button(
            button_frame,
            text="⏸ PAUSE",
            command=self._on_pause_click,
            font=("Arial", 13, "bold"),
            bg=self.warning_color,
            fg="#000000",
            relief=tk.FLAT,
            bd=0,
            padx=25,
            pady=15,
            cursor="hand2",
            state=tk.DISABLED,
            activebackground="#FFC107",
            activeforeground="#000000"
        )
        self.pause_btn.pack(side=tk.LEFT, padx=8, fill=tk.BOTH, expand=True)

        self.reset_btn = tk.Button(
            button_frame,
            text="⟲ RESET",
            command=self._on_reset_click,
            font=("Arial", 13, "bold"),
            bg="#FF4757",
            fg=self.fg_color,
            relief=tk.FLAT,
            bd=0,
            padx=25,
            pady=15,
            cursor="hand2",
            activebackground="#FF5A6E",
            activeforeground=self.fg_color
        )
        self.reset_btn.pack(side=tk.LEFT, padx=8, fill=tk.BOTH, expand=True)

        # Daily stats frame
        stats_frame = tk.Frame(main_frame, bg="#1A1F27", relief=tk.FLAT, bd=1)
        stats_frame.pack(fill=tk.X, pady=10)

        stats_label_text = tk.Label(
            stats_frame,
            text="Today's Progress",
            font=("Arial", 11, "bold"),
            bg="#1A1F27",
            fg=self.accent_color
        )
        stats_label_text.pack(anchor=tk.W, padx=10, pady=(8, 5))

        self.today_total_label = tk.Label(
            stats_frame,
            text="0 minutes",
            font=("Arial", 18, "bold"),
            bg="#1A1F27",
            fg=self.success_color,
            padx=10,
            pady=8
        )
        self.today_total_label.pack(anchor=tk.W)

        # View stats button
        self.view_stats_btn = tk.Button(
            main_frame,
            text="📊 View Weekly Stats",
            command=self._on_view_stats_click,
            font=("Arial", 10, "bold"),
            bg=self.accent_color,
            fg="#000000",
            relief=tk.FLAT,
            bd=0,
            pady=10,
            cursor="hand2"
        )
        self.view_stats_btn.pack(fill=tk.X, pady=10)

        # Status label
        self.status_label = tk.Label(
            main_frame,
            text="Ready to start!",
            font=("Arial", 9),
            bg=self.bg_color,
            fg="#7F8C8D"
        )
        self.status_label.pack(pady=5)

    def _on_mode_change(self):
        """Handle timer mode change."""
        mode = self.mode_var.get()
        
        if mode == "pomodoro":
            self.timer.set_mode("pomodoro")
        else:
            try:
                minutes = int(self.custom_minutes_var.get())
                if minutes > 0:
                    self.timer.set_mode("custom", minutes)
                else:
                    self.custom_minutes_var.set("25")
                    self.timer.set_mode("custom", 25)
            except ValueError:
                self.custom_minutes_var.set("25")
                self.timer.set_mode("custom", 25)
        
        self._update_timer_display()
        self.status_label.config(text="Mode changed. Ready to start!")

    def _on_start_click(self):
        """Handle start button click."""
        self.timer.start()
        self.start_btn.config(state=tk.DISABLED)
        self.pause_btn.config(state=tk.NORMAL)
        self.status_label.config(text="Timer running...")

    def _on_pause_click(self):
        """Handle pause button click."""
        self.timer.pause()
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Timer paused.")

    def _on_reset_click(self):
        """Handle reset button click."""
        self.timer.reset()
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)
        self._update_timer_display()
        self.status_label.config(text="Timer reset.")

    def _on_view_stats_click(self):
        """Handle view stats button click."""
        self.stats_window.open()

    def _start_timer_tick(self):
        """Schedule timer tick updates."""
        finished = self.timer.tick()
        
        if finished:
            # Timer completed, save session and show notification
            completed_minutes = self.timer.get_completed_minutes()
            if completed_minutes > 0:
                self.storage.add_session(completed_minutes)
                self.status_label.config(
                    text=f"Session complete! {completed_minutes} min(s) saved.",
                    foreground="#27ae60"
                )
            
            self.start_btn.config(state=tk.NORMAL)
            self.pause_btn.config(state=tk.DISABLED)
        
        self._update_timer_display()
        
        # Schedule next tick (every 100ms for smooth updates)
        self.root.after(100, self._start_timer_tick)

    def _update_timer_display(self):
        """Update timer display and daily total."""
        time_string = self.timer.get_time_string()
        self.timer_label.config(text=time_string)
        
        today_total = self.storage.get_today_total()
        self.today_total_label.config(text=f"{today_total} minutes")


def run_app():
    """Run the Smart Study Timer application."""
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()
