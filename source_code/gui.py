import tkinter as tk
from tkinter import ttk, messagebox
import core
def refresh():
    for item in table.get_children():
        table.delete(item)
    for s in core.get_sessions():
        table.insert("", "end", values=(
            s["id"], s["subject"], s["topic"],
            s["hours"], s["status"]
        ))
    summary.config(text=
        f"Total: {core.total_hours()} hours | "
        f"Completed: {core.completed_hours()} hours | "
        f"Remaining: {core.remaining_hours()} hours"
    )
def add():
    message = core.add_session(
        subject.get(), topic.get(), hours.get(), status.get()
    )
    messagebox.showinfo("Study Planner", message)
    refresh()
def select(event):
    selected = table.selection()
    if selected:
        values = table.item(selected[0], "values")
        subject.delete(0, tk.END)
        subject.insert(0, values[1])
        topic.delete(0, tk.END)
        topic.insert(0, values[2])
        hours.delete(0, tk.END)
        hours.insert(0, values[3])
        status.set(values[4])
def update():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a session first.")
        return
    sid = int(table.item(selected[0], "values")[0])
    message = core.edit_session(
        sid, subject.get(), topic.get(), hours.get(), status.get()
    )
    messagebox.showinfo("Study Planner", message)
    refresh()
def delete():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a session first.")
        return
    sid = int(table.item(selected[0], "values")[0])
    if messagebox.askyesno("Confirm", "Delete this session?"):
        messagebox.showinfo("Study Planner", core.delete_session(sid))
        refresh()
def search():
    results = core.search_sessions(search_box.get())
    for item in table.get_children():
        table.delete(item)
    for s in results:
        table.insert("", "end", values=(
            s["id"], s["subject"], s["topic"],
            s["hours"], s["status"]
        ))
def sort():
    results = core.sort_sessions(sort_box.get())
    for item in table.get_children():
        table.delete(item)
    for s in results:
        table.insert("", "end", values=(
            s["id"], s["subject"], s["topic"],
            s["hours"], s["status"]
        ))
def clear():
    subject.delete(0, tk.END)
    topic.delete(0, tk.END)
    hours.delete(0, tk.END)
    status.set("Pending")
root = tk.Tk()
root.title("Student Study & Revision Planner")
root.geometry("850x600")
tk.Label(
    root, text="Student Study & Revision Planner",
    font=("Arial", 20, "bold")
).pack(pady=15)
form = tk.Frame(root)
form.pack(pady=10)
tk.Label(form, text="Subject").grid(row=0, column=0, padx=5)
subject = tk.Entry(form)
subject.grid(row=0, column=1, padx=5)
tk.Label(form, text="Topic").grid(row=0, column=2, padx=5)
topic = tk.Entry(form)
topic.grid(row=0, column=3, padx=5)
tk.Label(form, text="Hours").grid(row=1, column=0, padx=5, pady=10)
hours = tk.Entry(form)
hours.grid(row=1, column=1, padx=5)
tk.Label(form, text="Status").grid(row=1, column=2, padx=5)
status = ttk.Combobox(
    form, values=["Pending", "Completed"], state="readonly"
)
status.grid(row=1, column=3, padx=5)
status.set("Pending")
buttons = tk.Frame(root)
buttons.pack(pady=10)
tk.Button(buttons, text="Add", command=add).pack(side="left", padx=5)
tk.Button(buttons, text="Update", command=update).pack(side="left", padx=5)
tk.Button(buttons, text="Delete", command=delete).pack(side="left", padx=5)
tk.Button(buttons, text="Clear", command=clear).pack(side="left", padx=5)
search_frame = tk.Frame(root)
search_frame.pack(pady=10)
search_box = tk.Entry(search_frame)
search_box.pack(side="left", padx=5)
tk.Button(search_frame, text="Search", command=search).pack(side="left")
tk.Button(search_frame, text="Show All", command=refresh).pack(side="left", padx=5)
sort_box = ttk.Combobox(
    search_frame,
    values=["subject", "hours", "status"],
    state="readonly",
    width=12
)
sort_box.pack(side="left", padx=10)
sort_box.set("subject")
tk.Button(search_frame, text="Sort", command=sort).pack(side="left")
table = ttk.Treeview(
    root,
    columns=("ID", "Subject", "Topic", "Hours", "Status"),
    show="headings"
)
for col in ("ID", "Subject", "Topic", "Hours", "Status"):
    table.heading(col, text=col)
    table.column(col, width=140)
table.pack(fill="both", expand=True, padx=15, pady=10)
table.bind("<<TreeviewSelect>>", select)
summary = tk.Label(root, font=("Arial", 11, "bold"))
summary.pack(pady=10)
tk.Button(root, text="Save Data", command=core.save_data).pack(pady=5)
refresh()
root.mainloop()
