# Productivity Management System

A desktop task manager built for a Python 1st-semester capstone. It combines a simple graphical interface, local CSV storage, task tracking and productivity charts.

## Features
- Add, edit, delete and mark tasks completed
- Task categories, priority levels, deadlines and status
- Search by task name, category, priority or status
- Filter by status and show overdue tasks
- Dashboard: total, completed, pending, in-progress, overdue and completion rate
- Deadline-aware task list (overdue tasks are highlighted)
- Persistent storage in `tasks.csv`
- Productivity analysis charts (status, priority and completed tasks by category)
- Export task records to a CSV report using a Save dialog
- Input validation and confirmation before deletion
- Keyboard shortcuts: **Ctrl+N** clears the form; **Ctrl+F** focuses search

## Requirements
- Python 3.9 or newer
- Tkinter (normally bundled with Python on Windows)
- pandas
- matplotlib

## Run on Windows (beginner steps)
1. Download and install Python from https://www.python.org/downloads/ . During installation, tick **Add Python to PATH**.
2. Extract this ZIP file.
3. Open the extracted `Productivity_Management_System` folder.
4. Click the address bar in File Explorer, type `cmd`, and press Enter.
5. In Command Prompt, install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Start the program:
   ```bash
   python main.py
   ```

If `python` is not recognized, try `py` in place of `python` in both commands.

## How to use
- Enter a task name, category, priority, deadline (`YYYY-MM-DD`) and status, then click **Add Task**.
- Click a row to load its information into the form; use **Update Selected**, **Mark Completed**, or **Delete Selected**.
- Use the search field and status filter to narrow the table. **Show All** clears both.
- Click **Productivity Analysis & Charts** to view a summary and save a chart image in the `charts` folder.
- Click **Export Task Report (CSV)** to choose where to save a copy of your task data.

## Data and folders
- `tasks.csv`: records used by the app; keep a backup if the tasks are important.
- `charts/productivity_charts.png`: generated after chart analysis.
- The app stores data alongside the Python file, so it can be run from any current directory.

## Technologies demonstrated
Python functions, lists and dictionaries, file handling, CSV, Tkinter GUI, validation, exception handling, Pandas data analysis and Matplotlib visualization.

## Project report
See `report.md` for the short project report, problem statement, objectives, methodology, testing and future scope.
