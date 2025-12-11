"""
Timer module for managing countdown functionality.
Handles the logic for starting, pausing, and resetting the timer.
"""

from datetime import timedelta


class Timer:
    """Manages the countdown timer logic."""

    # Constants for session durations (in seconds)
    POMODORO_WORK = 25 * 60  # 25 minutes
    POMODORO_BREAK = 5 * 60  # 5 minutes

    def __init__(self):
        """Initialize the Timer."""
        self.total_seconds = 0
        self.remaining_seconds = 0
        self.is_running = False
        self.mode = "pomodoro"  # "pomodoro" or "custom"
        self.session_start_seconds = 0  # Track when current session started

    def set_mode(self, mode, custom_minutes=None):
        """
        Set timer mode and duration.
        
        Args:
            mode (str): Either "pomodoro" or "custom".
            custom_minutes (int): Duration in minutes for custom mode.
        """
        self.mode = mode
        
        if mode == "pomodoro":
            self.total_seconds = self.POMODORO_WORK
        elif mode == "custom" and custom_minutes:
            self.total_seconds = custom_minutes * 60
        
        self.remaining_seconds = self.total_seconds
        self.session_start_seconds = self.total_seconds

    def start(self):
        """Start the timer."""
        self.is_running = True

    def pause(self):
        """Pause the timer."""
        self.is_running = False

    def reset(self):
        """Reset the timer to initial value."""
        self.remaining_seconds = self.total_seconds
        self.is_running = False

    def tick(self):
        """
        Decrease timer by one second.
        
        Returns:
            bool: True if timer reached zero, False otherwise.
        """
        if self.is_running and self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            
            if self.remaining_seconds == 0:
                self.is_running = False
                return True  # Timer finished
        
        return False

    def get_time_string(self):
        """
        Get formatted time string (minutes only).
        
        Returns:
            str: Formatted time string showing minutes.
        """
        minutes = (self.remaining_seconds + 59) // 60  # Round up
        return f"{minutes}"

    def get_completed_minutes(self):
        """
        Get the number of minutes completed in current session.
        
        Returns:
            int: Completed minutes.
        """
        completed_seconds = self.session_start_seconds - self.remaining_seconds
        return completed_seconds // 60

    def is_finished(self):
        """
        Check if timer has finished.
        
        Returns:
            bool: True if timer is at zero.
        """
        return self.remaining_seconds == 0 and not self.is_running
