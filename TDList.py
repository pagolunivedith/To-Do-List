import tkinter as tk
from tkinter import messagebox


# Add task
def add_task():
    task = task_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    task_listbox.insert(tk.END, task)
    task_entry.delete(0, tk.END)


# Delete selected task
def delete_task():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a task to delete."
        )
        return

    task_listbox.delete(selected[0])


# Clear all tasks
def clear_tasks():
    if task_listbox.size() == 0:
        return

    confirm = messagebox.askyesno(
        "Clear Tasks",
        "Are you sure you want to delete all tasks?"
    )

    if confirm:
        task_listbox.delete(0, tk.END)


# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("To-Do List")
root.geometry("500x550")
root.resizable(False, False)
root.configure(bg="#f2f5f9")


# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="📝 My To-Do List",
    font=("Arial", 26, "bold"),
    bg="#f2f5f9",
    fg="#1f2937"
)

title.pack(pady=(30, 5))


subtitle = tk.Label(
    root,
    text="Organize your tasks",
    font=("Arial", 11),
    bg="#f2f5f9",
    fg="#6b7280"
)

subtitle.pack(pady=(0, 25))


# ---------------- INPUT ----------------

input_frame = tk.Frame(
    root,
    bg="#f2f5f9"
)

input_frame.pack()


task_entry = tk.Entry(
    input_frame,
    font=("Arial", 14),
    width=28,
    relief="solid",
    bd=1
)

task_entry.pack(side=tk.LEFT, ipady=8)


add_button = tk.Button(
    input_frame,
    text="Add",
    command=add_task,
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    padx=15,
    pady=8,
    relief="flat",
    cursor="hand2"
)

add_button.pack(side=tk.LEFT, padx=8)


# ---------------- TASK LIST ----------------

list_frame = tk.Frame(
    root,
    bg="white",
    bd=1,
    relief="solid"
)

list_frame.pack(
    padx=40,
    pady=25,
    fill="both",
    expand=True
)


task_listbox = tk.Listbox(
    list_frame,
    font=("Arial", 14),
    selectmode=tk.SINGLE,
    bd=0,
    highlightthickness=0,
    activestyle="none"
)

task_listbox.pack(
    side=tk.LEFT,
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


# Scrollbar
scrollbar = tk.Scrollbar(
    list_frame,
    command=task_listbox.yview
)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

task_listbox.config(
    yscrollcommand=scrollbar.set
)


# ---------------- BUTTONS ----------------

button_frame = tk.Frame(
    root,
    bg="#f2f5f9"
)

button_frame.pack(pady=10)


delete_button = tk.Button(
    button_frame,
    text="Delete",
    command=delete_task,
    font=("Arial", 11, "bold"),
    bg="#ef4444",
    fg="white",
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)

delete_button.pack(side=tk.LEFT, padx=5)


clear_button = tk.Button(
    button_frame,
    text="Clear All",
    command=clear_tasks,
    font=("Arial", 11, "bold"),
    bg="#6b7280",
    fg="white",
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)

clear_button.pack(side=tk.LEFT, padx=5)


exit_button = tk.Button(
    button_frame,
    text="Exit",
    command=root.destroy,
    font=("Arial", 11, "bold"),
    bg="#111827",
    fg="white",
    padx=20,
    pady=8,
    relief="flat",
    cursor="hand2"
)

exit_button.pack(side=tk.LEFT, padx=5)


# ---------------- START APPLICATION ----------------

root.mainloop()