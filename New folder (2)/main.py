"""Productivity Management System | Python 1st Semester Capstone
Run from this folder: python main.py
"""
import csv
import os
from datetime import date, datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "tasks.csv")
FIELDS = ["task_id", "title", "category", "priority", "deadline", "status", "created_date"]
CATEGORIES = ["Study", "Personal", "Work", "Project", "Health", "Other"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]


def ensure_data_file():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def load_tasks():
    ensure_data_file()
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_tasks(tasks):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tasks)


def next_task_id(tasks):
    ids = []
    for task in tasks:
        try:
            ids.append(int(task.get("task_id", 0)))
        except (ValueError, TypeError):
            pass
    return str(max(ids, default=0) + 1)


def parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def is_overdue(task):
    try:
        return task.get("status") != "Completed" and parse_date(task.get("deadline", "")) < date.today()
    except ValueError:
        return False


class ProductivityApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Productivity Management System")
        self.root.geometry("1180x760")
        self.root.minsize(960, 650)
        self.root.configure(bg="#f3f5f9")
        self.tasks = load_tasks()
        self.selected_id = None
        self.setup_style()
        self.build_ui()
        self.refresh_table()
        self.update_dashboard()
        self.root.bind("<Control-n>", lambda _e: self.clear_form())
        self.root.bind("<Control-f>", lambda _e: self.search_entry.focus_set())

    def setup_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Treeview", rowheight=30, font=("Segoe UI", 10), background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.configure("TButton", font=("Segoe UI", 10), padding=7)
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TCombobox", padding=4)

    def build_ui(self):
        header = tk.Frame(self.root, bg="#182b52", height=82)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="PRODUCTIVITY MANAGEMENT SYSTEM", bg="#182b52", fg="white",
                 font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=22, pady=(13, 0))
        tk.Label(header, text="Plan tasks  •  Set priorities  •  Track progress  •  Analyze productivity",
                 bg="#182b52", fg="#d7e3ff", font=("Segoe UI", 10)).pack(anchor="w", padx=24)

        dashboard = tk.Frame(self.root, bg="#f3f5f9")
        dashboard.pack(fill="x", padx=18, pady=13)
        self.stat_labels = {}
        stats = [("total", "TOTAL TASKS"), ("done", "COMPLETED"), ("pending", "PENDING"),
                 ("progress", "IN PROGRESS"), ("overdue", "OVERDUE"), ("rate", "COMPLETION RATE")]
        for key, label in stats:
            card = tk.Frame(dashboard, bg="white", bd=1, relief="solid")
            card.pack(side="left", fill="x", expand=True, padx=4)
            tk.Label(card, text=label, bg="white", fg="#667085", font=("Segoe UI", 8, "bold")).pack(pady=(9, 2))
            value = tk.Label(card, text="0", bg="white", fg="#233c70", font=("Segoe UI", 18, "bold"))
            value.pack(pady=(0, 9))
            self.stat_labels[key] = value

        body = tk.Frame(self.root, bg="#f3f5f9")
        body.pack(fill="both", expand=True, padx=18, pady=(0, 10))
        form = tk.LabelFrame(body, text="Task Details", bg="white", padx=12, pady=10,
                             font=("Segoe UI", 10, "bold"))
        form.pack(side="left", fill="y", padx=(0, 12))
        self.title_var = tk.StringVar()
        self.category_var = tk.StringVar(value="Study")
        self.priority_var = tk.StringVar(value="Medium")
        self.deadline_var = tk.StringVar(value=date.today().isoformat())
        self.status_var = tk.StringVar(value="Pending")
        self.add_field(form, "Task name", ttk.Entry(form, textvariable=self.title_var, width=27))
        self.add_field(form, "Category", ttk.Combobox(form, textvariable=self.category_var, values=CATEGORIES, state="readonly", width=24))
        self.add_field(form, "Priority", ttk.Combobox(form, textvariable=self.priority_var, values=PRIORITIES, state="readonly", width=24))
        self.add_field(form, "Deadline (YYYY-MM-DD)", ttk.Entry(form, textvariable=self.deadline_var, width=27))
        self.add_field(form, "Status", ttk.Combobox(form, textvariable=self.status_var, values=STATUSES, state="readonly", width=24))
        ttk.Button(form, text="＋ Add Task", command=self.add_task).pack(fill="x", pady=(10, 3))
        ttk.Button(form, text="Update Selected", command=self.update_task).pack(fill="x", pady=3)
        ttk.Button(form, text="✓ Mark Completed", command=self.mark_completed).pack(fill="x", pady=3)
        ttk.Button(form, text="Delete Selected", command=self.delete_task).pack(fill="x", pady=3)
        ttk.Button(form, text="Clear Form  (Ctrl+N)", command=self.clear_form).pack(fill="x", pady=3)

        right = tk.Frame(body, bg="#f3f5f9")
        right.pack(side="left", fill="both", expand=True)
        search_bar = tk.Frame(right, bg="#f3f5f9")
        search_bar.pack(fill="x", pady=(0, 7))
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_bar, textvariable=self.search_var)
        self.search_entry.pack(side="left", fill="x", expand=True)
        self.search_entry.bind("<Return>", lambda _e: self.search_tasks())
        ttk.Button(search_bar, text="Search", command=self.search_tasks).pack(side="left", padx=5)
        ttk.Button(search_bar, text="Show All", command=self.show_all).pack(side="left")
        self.filter_var = tk.StringVar(value="All Tasks")
        ttk.Combobox(search_bar, textvariable=self.filter_var,
                     values=["All Tasks", "Pending", "In Progress", "Completed", "Overdue"],
                     state="readonly", width=13).pack(side="left", padx=(7, 0))
        self.filter_var.trace_add("write", lambda *_: self.apply_filters())

        columns = ("ID", "Task", "Category", "Priority", "Deadline", "Status", "Due")
        self.tree = ttk.Treeview(right, columns=columns, show="headings", selectmode="browse")
        widths = [48, 220, 90, 75, 100, 100, 80]
        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor="center")
        self.tree.column("Task", anchor="w")
        self.tree.pack(fill="both", expand=True)
        self.tree.tag_configure("overdue", foreground="#b42318")
        self.tree.tag_configure("completed", foreground="#157347")
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        footer = tk.Frame(self.root, bg="#f3f5f9")
        footer.pack(fill="x", padx=18, pady=(0, 14))
        ttk.Button(footer, text="Productivity Analysis & Charts", command=self.show_analysis).pack(side="left")
        ttk.Button(footer, text="Export Task Report (CSV)", command=self.export_report).pack(side="left", padx=8)
        tk.Label(footer, text="Local storage: tasks.csv  |  Ctrl+F to search", bg="#f3f5f9", fg="#667085").pack(side="right")

    def add_field(self, parent, label, widget):
        tk.Label(parent, text=label, bg="white", fg="#344054", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(6, 2))
        widget.pack(fill="x")

    def validate_form(self):
        title = self.title_var.get().strip()
        deadline = self.deadline_var.get().strip()
        if not title:
            messagebox.showerror("Validation Error", "Task name cannot be empty.")
            return None
        try:
            parse_date(deadline)
        except ValueError:
            messagebox.showerror("Validation Error", "Enter a valid date in YYYY-MM-DD format.")
            return None
        if self.category_var.get() not in CATEGORIES or self.priority_var.get() not in PRIORITIES or self.status_var.get() not in STATUSES:
            messagebox.showerror("Validation Error", "Choose valid category, priority and status values.")
            return None
        return {"title": title, "category": self.category_var.get(), "priority": self.priority_var.get(),
                "deadline": deadline, "status": self.status_var.get()}

    def add_task(self):
        data = self.validate_form()
        if not data:
            return
        data.update(task_id=next_task_id(self.tasks), created_date=date.today().isoformat())
        self.tasks.append(data)
        self.persist_refresh()
        self.clear_form()
        messagebox.showinfo("Saved", "Task added successfully.")

    def update_task(self):
        if not self.selected_id:
            messagebox.showwarning("Select Task", "Select a task from the table first.")
            return
        data = self.validate_form()
        if not data:
            return
        for task in self.tasks:
            if task["task_id"] == self.selected_id:
                task.update(data)
                break
        self.persist_refresh()
        self.clear_form()
        messagebox.showinfo("Updated", "Task updated successfully.")

    def mark_completed(self):
        if not self.selected_id:
            messagebox.showwarning("Select Task", "Select a task first.")
            return
        for task in self.tasks:
            if task["task_id"] == self.selected_id:
                task["status"] = "Completed"
                break
        self.persist_refresh()
        self.clear_form()

    def delete_task(self):
        if not self.selected_id:
            messagebox.showwarning("Select Task", "Select a task first.")
            return
        if not messagebox.askyesno("Confirm Delete", "Delete the selected task permanently?"):
            return
        self.tasks = [task for task in self.tasks if task["task_id"] != self.selected_id]
        self.persist_refresh()
        self.clear_form()

    def persist_refresh(self):
        try:
            save_tasks(self.tasks)
        except OSError as exc:
            messagebox.showerror("File Error", f"Could not save tasks:\n{exc}")
        self.apply_filters()
        self.update_dashboard()

    def clear_form(self):
        self.selected_id = None
        self.title_var.set("")
        self.category_var.set("Study")
        self.priority_var.set("Medium")
        self.deadline_var.set(date.today().isoformat())
        self.status_var.set("Pending")
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def refresh_table(self, rows=None):
        rows = self.tasks if rows is None else rows
        for item in self.tree.get_children():
            self.tree.delete(item)
        rows = sorted(rows, key=lambda t: (t.get("status") == "Completed", t.get("deadline", "")))
        for task in rows:
            due = "OVERDUE" if is_overdue(task) else ("Done" if task.get("status") == "Completed" else "On time")
            tag = "overdue" if is_overdue(task) else ("completed" if task.get("status") == "Completed" else "")
            self.tree.insert("", "end", values=(task.get("task_id"), task.get("title"), task.get("category"),
                            task.get("priority"), task.get("deadline"), task.get("status"), due), tags=(tag,))

    def apply_filters(self):
        query = self.search_var.get().strip().lower()
        chosen = self.filter_var.get()
        rows = self.tasks
        if chosen == "Overdue":
            rows = [t for t in rows if is_overdue(t)]
        elif chosen != "All Tasks":
            rows = [t for t in rows if t.get("status") == chosen]
        if query:
            rows = [t for t in rows if query in t.get("title", "").lower()
                    or query in t.get("category", "").lower()
                    or query in t.get("priority", "").lower()
                    or query in t.get("status", "").lower()]
        self.refresh_table(rows)

    def search_tasks(self):
        self.apply_filters()

    def show_all(self):
        self.search_var.set("")
        self.filter_var.set("All Tasks")
        self.apply_filters()

    def on_select(self, _event=None):
        selection = self.tree.selection()
        if not selection:
            return
        values = self.tree.item(selection[0], "values")
        self.selected_id = str(values[0])
        task = next((t for t in self.tasks if str(t.get("task_id")) == self.selected_id), None)
        if task:
            self.title_var.set(task.get("title", ""))
            self.category_var.set(task.get("category", "Study"))
            self.priority_var.set(task.get("priority", "Medium"))
            self.deadline_var.set(task.get("deadline", date.today().isoformat()))
            self.status_var.set(task.get("status", "Pending"))

    def update_dashboard(self):
        total = len(self.tasks)
        done = sum(t.get("status") == "Completed" for t in self.tasks)
        pending = sum(t.get("status") == "Pending" for t in self.tasks)
        progress = sum(t.get("status") == "In Progress" for t in self.tasks)
        overdue = sum(is_overdue(t) for t in self.tasks)
        rate = done / total * 100 if total else 0
        values = {"total": total, "done": done, "pending": pending, "progress": progress,
                  "overdue": overdue, "rate": f"{rate:.0f}%"}
        for key, value in values.items():
            self.stat_labels[key].config(text=str(value))

    def show_analysis(self):
        if not self.tasks:
            messagebox.showinfo("No Data", "Add tasks before generating analysis.")
            return
        try:
            import pandas as pd
            import matplotlib.pyplot as plt
        except ImportError:
            messagebox.showerror("Missing Libraries", "Install project libraries first:\npython -m pip install -r requirements.txt")
            return
        df = pd.DataFrame(self.tasks)
        status_counts = df["status"].value_counts()
        priority_counts = df["priority"].value_counts().reindex(PRIORITIES, fill_value=0)
        completed_by_category = df[df["status"] == "Completed"].groupby("category").size().sort_values(ascending=False)
        completed = int((df["status"] == "Completed").sum())
        overdue_count = sum(is_overdue(t) for t in self.tasks)
        summary = (f"Total tasks: {len(df)}\nCompleted: {completed}\nPending: {int((df['status']=='Pending').sum())}\n"
                   f"In progress: {int((df['status']=='In Progress').sum())}\nOverdue: {overdue_count}\n"
                   f"Completion rate: {completed / len(df) * 100:.1f}%\n"
                   f"Top completed category: {completed_by_category.index[0] if len(completed_by_category) else 'N/A'}")
        messagebox.showinfo("Productivity Summary", summary)
        charts_dir = os.path.join(BASE_DIR, "charts")
        os.makedirs(charts_dir, exist_ok=True)
        fig, axes = plt.subplots(1, 3, figsize=(13, 4.5))
        axes[0].pie(status_counts.values, labels=status_counts.index, autopct="%1.1f%%", startangle=90)
        axes[0].set_title("Tasks by Status")
        priority_counts.plot(kind="bar", ax=axes[1])
        axes[1].set_title("Tasks by Priority")
        axes[1].set_xlabel("Priority")
        axes[1].set_ylabel("Number of tasks")
        axes[1].tick_params(axis="x", rotation=0)
        if len(completed_by_category):
            completed_by_category.plot(kind="bar", ax=axes[2])
            axes[2].set_title("Completed by Category")
            axes[2].set_xlabel("Category")
            axes[2].set_ylabel("Number of tasks")
            axes[2].tick_params(axis="x", rotation=30)
        else:
            axes[2].text(0.5, 0.5, "No completed tasks yet", ha="center", va="center")
            axes[2].set_axis_off()
        plt.tight_layout()
        chart_path = os.path.join(charts_dir, "productivity_charts.png")
        fig.savefig(chart_path, dpi=160, bbox_inches="tight")
        plt.show()
        messagebox.showinfo("Chart Saved", f"Chart image saved here:\n{chart_path}")

    def export_report(self):
        if not self.tasks:
            messagebox.showinfo("No Data", "There are no tasks to export.")
            return
        path = filedialog.asksaveasfilename(title="Save Task Report", defaultextension=".csv",
                    initialfile="task_summary.csv", filetypes=[("CSV files", "*.csv")])
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(self.tasks)
            messagebox.showinfo("Export Complete", f"Task report exported successfully:\n{path}")
        except OSError as exc:
            messagebox.showerror("Export Error", f"Could not export report:\n{exc}")


if __name__ == "__main__":
    root = tk.Tk()
    ProductivityApp(root)
    root.mainloop()
