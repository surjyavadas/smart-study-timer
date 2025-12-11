# Smart Study Timer

A productivity desktop application designed to help students track focus time with ease. Build better study habits with Pomodoro timers, custom sessions, daily logs, and visual progress tracking.

## Features

- **Pomodoro Timer**: Pre-configured 25-minute focused work sessions with 5-minute breaks
- **Custom Timer Mode**: Set your own session duration in minutes
- **Daily Study Log**: Automatically tracks total study minutes per day
- **Weekly Statistics**: Visual bar chart showing study hours over the last 7 days
- **Local Data Storage**: All study logs saved securely in JSON format on your machine
- **Clean GUI**: Simple and intuitive Tkinter interface
- **Real-time Display**: Countdown timer with MM:SS format
- **Session Summary**: View today's total study time at a glance

## Screenshots

*[Screenshots to be added]*

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. Clone or download the project folder:
```bash
cd smart-study-timer
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

## How to Use

1. **Select Timer Mode**:
   - Choose "Pomodoro (25 min)" for a standard focused session
   - Or select "Custom" and enter your desired minutes

2. **Start Your Session**:
   - Click the "Start" button to begin the countdown
   - The timer will display remaining time in MM:SS format

3. **Pause or Reset**:
   - Click "Pause" to temporarily stop the timer
   - Click "Reset" to restart from the beginning

4. **View Your Progress**:
   - Check "Today's Progress" to see total study minutes
   - Click "View Weekly Stats" to see a graph of your last 7 days

5. **Study Sessions**:
   - Completed sessions are automatically saved to your local database
   - Sessions are recorded by date and time

## Project Structure

```
smart-study-timer/
├── main.py                 # Entry point for the application
├── ui.py                   # Main window and GUI components
├── timer.py                # Timer logic and countdown functionality
├── storage.py              # Data persistence and file management
├── stats.py                # Weekly statistics visualization
├── requirements.txt        # Python package dependencies
├── README.md               # This file
├── data/
│   └── study_log.json      # Auto-generated study session logs
└── assets/
    └── icon.png            # Application icon (placeholder)
```

## Data Storage

Study logs are stored in `data/study_log.json` with the following format:

```json
{
  "2025-12-11": 45,
  "2025-12-12": 80,
  "2025-12-13": 120
}
```

Each date maps to total minutes studied that day.

## Technical Details

### Dependencies
- **tkinter**: GUI framework (built-in with Python)
- **matplotlib**: Chart generation for statistics
- **json**: Data serialization

### Architecture
- **Timer Class**: Manages countdown logic and state
- **Storage Class**: Handles file I/O and data persistence
- **MainWindow Class**: Controls GUI and user interactions
- **StatsWindow Class**: Generates and displays weekly charts

## Future Improvements

- [ ] Notification sounds/system alerts when timer completes
- [ ] Settings window for customizing Pomodoro durations
- [ ] Monthly and yearly statistics reports
- [ ] Export study logs to CSV
- [ ] Dark mode theme
- [ ] Task list integration
- [ ] Cross-platform tray icon support
- [ ] Cloud backup of study logs
- [ ] Study goals and streak tracking
- [ ] Session notes/comments feature

## License

This project is open source and available for personal use.

## Support

For issues or feature requests, please create an issue in the project repository.

---

**Happy studying!** 📚⏱️
