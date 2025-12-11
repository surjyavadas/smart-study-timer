"""
Storage module for managing study log data.
Handles reading and writing study session data to JSON file.
"""

import json
import os
from datetime import datetime
from pathlib import Path


class Storage:
    """Manages persistent storage of study session logs."""

    def __init__(self, file_path="data/study_log.json"):
        """
        Initialize Storage with file path.
        
        Args:
            file_path (str): Path to the JSON file storing study logs.
        """
        self.file_path = Path(file_path)
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        """Create the data file and directory if they don't exist."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self._save_data({})

    def _load_data(self):
        """
        Load study log data from JSON file.
        
        Returns:
            dict: Dictionary with dates as keys and study minutes as values.
        """
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def _save_data(self, data):
        """
        Save study log data to JSON file.
        
        Args:
            data (dict): Dictionary to save to file.
        """
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=2)

    def add_session(self, minutes):
        """
        Add a study session to today's total.
        
        Args:
            minutes (int): Duration of the session in minutes.
        """
        today = datetime.now().strftime("%Y-%m-%d")
        data = self._load_data()
        
        if today in data:
            data[today] += minutes
        else:
            data[today] = minutes
        
        self._save_data(data)

    def get_today_total(self):
        """
        Get total study minutes for today.
        
        Returns:
            int: Total minutes studied today.
        """
        today = datetime.now().strftime("%Y-%m-%d")
        data = self._load_data()
        return data.get(today, 0)

    def get_last_7_days(self):
        """
        Get study data for the last 7 days.
        
        Returns:
            dict: Dictionary with dates as keys and minutes as values.
        """
        from datetime import timedelta
        
        data = self._load_data()
        result = {}
        
        for i in range(7):
            date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
            result[date] = data.get(date, 0)
        
        return dict(reversed(list(result.items())))

    def get_all_data(self):
        """
        Get all stored study data.
        
        Returns:
            dict: Complete study log.
        """
        return self._load_data()
