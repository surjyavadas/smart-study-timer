"""
Stats module for generating and displaying weekly statistics.
Creates a matplotlib chart embedded in a Tkinter window.
"""

import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from storage import Storage


class StatsWindow:
    """Window for displaying weekly study statistics."""

    def __init__(self, parent):
        """
        Initialize the Stats Window.
        
        Args:
            parent: Parent Tkinter window.
        """
        self.parent = parent
        self.storage = Storage()
        self.window = None

    def open(self):
        """Open the weekly stats window."""
        if self.window is not None and tk.Toplevel.winfo_exists(self.window):
            self.window.lift()
            return

        self.window = tk.Toplevel(self.parent)
        self.window.title("Weekly Statistics")
        self.window.geometry("700x500")
        self.window.resizable(True, True)

        # Create main frame
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="Study Hours - Last 7 Days",
            font=("Helvetica", 14, "bold")
        )
        title_label.pack(pady=10)

        # Create matplotlib figure
        self._create_chart(main_frame)

    def _create_chart(self, parent_frame):
        """
        Create and embed matplotlib chart in Tkinter window.
        
        Args:
            parent_frame: Tkinter frame to embed the chart in.
        """
        # Get data from storage
        data = self.storage.get_last_7_days()
        dates = list(data.keys())
        minutes = list(data.values())
        hours = [m / 60 for m in minutes]  # Convert to hours

        # Create figure
        fig = Figure(figsize=(7, 4), dpi=100)
        ax = fig.add_subplot(111)

        # Create bar chart
        bars = ax.bar(range(len(dates)), hours, color="#3498db", edgecolor="#2c3e50")

        # Add value labels on bars
        for i, (bar, value) in enumerate(zip(bars, hours)):
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{value:.1f}h",
                ha="center",
                va="bottom",
                fontsize=9
            )

        # Configure axes
        ax.set_xlabel("Date", fontsize=10)
        ax.set_ylabel("Study Hours", fontsize=10)
        ax.set_xticks(range(len(dates)))
        ax.set_xticklabels(dates, rotation=45, ha="right")
        ax.set_ylim(0, max(hours) * 1.2 if hours else 1)
        ax.grid(axis="y", alpha=0.3)

        # Tight layout
        fig.tight_layout()

        # Embed in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=parent_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Add summary statistics
        total_hours = sum(hours)
        avg_hours = total_hours / 7 if 7 > 0 else 0

        stats_frame = ttk.Frame(parent_frame)
        stats_frame.pack(fill=tk.X, pady=10)

        stats_text = f"Total: {total_hours:.1f}h | Average: {avg_hours:.1f}h/day"
        stats_label = ttk.Label(
            stats_frame,
            text=stats_text,
            font=("Helvetica", 10)
        )
        stats_label.pack()
