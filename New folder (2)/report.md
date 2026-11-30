# Project Report: Productivity Management System

## 1. Introduction
The Productivity Management System is a Python desktop application that helps a user record tasks, organize them by category and priority, set deadlines, monitor progress and review a productivity summary.

## 2. Problem Statement
Keeping track of assignments, personal work and project deadlines in separate places can make it difficult to know what is pending or late. The application provides one simple interface and a local data file for managing these tasks.

## 3. Objectives
- Create, update, search and delete task records.
- Store task information persistently in a CSV file.
- Track categories, priority, deadline and completion status.
- Display summary counters and identify overdue tasks.
- Analyze task status and priority using charts.
- Export a CSV report and validate user input.

## 4. Technologies Used
Python, Tkinter, CSV, Pandas and Matplotlib.

## 5. Data Fields
Task ID, title, category, priority, deadline, status and created date.

## 6. Methodology
The Tkinter interface accepts task details. The program validates the title and date, assigns an ID and stores the record in `tasks.csv`. When the app starts, it loads saved records. Dashboard counters are calculated from the task list. Search and filters narrow the displayed rows. Pandas is used for analysis and Matplotlib generates status, priority and completed-category charts.

## 7. Main Features
1. Task creation and editing.
2. Task deletion with confirmation.
3. Status update and completion action.
4. Search and status/overdue filters.
5. Deadline awareness and overdue highlighting.
6. Dashboard summary.
7. Charts and CSV export.

## 8. Testing Plan
- Add a task with valid information.
- Attempt to add a blank task name.
- Enter an invalid date format or impossible date.
- Update and complete a selected task.
- Try update/delete without selecting a row.
- Search for a task and filter by status.
- Verify overdue tasks are highlighted.
- Close and reopen the program to verify saved data.
- Generate charts and export a CSV report.

## 9. Limitations
The application is local and intended for one user. It does not currently provide cloud synchronization, login accounts, calendar integration or automatic notifications.

## 10. Future Scope
Possible extensions include reminder notifications, weekly productivity trends, user accounts, PDF report generation, calendar integration and cloud backup.

## 11. Conclusion
The project integrates Python programming fundamentals, GUI development, file handling, validation, exception handling and introductory data analysis in one usable application. It demonstrates how a small desktop tool can help organize work and track progress.
