import tkinter as tk
from tkinter import messagebox
# TO-DO APP CLASS
class TodoApp:
    def __init__(self, root):
        # Main Window
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("500x500")
        self.root.configure(bg="#f0f4f7")
        # File Name
        self.file_name = "tasks.txt"

        # TITLE
        title = tk.Label(
            root,
            text="To-Do List",
            font=("Helvetica", 22, "bold"),
            bg="#f0f4f7",
            fg="#2c3e50"
        )

        title.pack(pady=15)

        # INPUT FRAME
        input_frame = tk.Frame(root, bg="#f0f4f7")
        input_frame.pack(pady=10)

        # Entry Box
        self.task_entry = tk.Entry(
            input_frame,
            width=30,
            font=("Helvetica", 17)
        )

        self.task_entry.pack(side="left", padx=10)

        # TASK LIST
        list_frame = tk.Frame(root)
        list_frame.pack(pady=20)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.task_listbox = tk.Listbox(
            list_frame,
            width=45,
            height=12,
            font=("Helvetica", 14),
            selectbackground="#3498db",
            activestyle="none",
            yscrollcommand=scrollbar.set

        )

        self.task_listbox.pack(side="left")

        scrollbar.config(command=self.task_listbox.yview)

        # BUTTON FRAME
        button_frame = tk.Frame(root, bg="#f0f4f7")
        button_frame.pack(pady=10)

        # ADD BUTTON
        add_button = tk.Button(
            button_frame,
            text="Add Task",
            bg="#27ae60",
            fg="white",
            font=("Helvetica", 11, "bold"),
            width=12,
            command=self.add_task
        )

        add_button.grid(row=0, column=0, padx=5, pady=5)

        # DELETE BUTTON
        delete_button = tk.Button(
            button_frame,
            text="Delete Task",
            bg="#e74c3c",
            fg="white",
            font=("Helvetica", 11, "bold"),
            width=12,
            command=self.delete_task
        )

        delete_button.grid(row=0, column=1, padx=5, pady=5)

        # COMPLETE BUTTON
        complete_button = tk.Button(
            button_frame,
            text="✔ Complete",
            bg="#8e44ad",
            fg="white",
            font=("Helvetica", 11, "bold"),
            width=12,
            command=self.complete_task
        )

        complete_button.grid(row=1, column=0, padx=5, pady=5)


        # SAVE BUTTON
        save_button = tk.Button(
            button_frame,
            text="Save Tasks",
            bg="#2980b9",
            fg="white",
            font=("Helvetica", 11, "bold"),
            width=12,
            command=self.save_tasks
        )

        save_button.grid(row=1, column=1, padx=5, pady=5)

        # STATUS LABEL
        self.status_label = tk.Label(
            root,
            text="Welcome 👋",
            bg="#f0f4f7",
            fg="#555",
            font=("Helvetica", 11)
        )

        self.status_label.pack(pady=10)

        self.load_tasks()
    
    # ADD TASK FUNCTION
    
    def add_task(self):

        task = self.task_entry.get()

        if task != "":

            self.task_listbox.insert(tk.END, task)

            self.task_entry.delete(0, tk.END)

            self.status_label.config(
                text="Task Added ✅"
            )

        else:
            messagebox.showwarning(
                "Warning",
                "Please enter a task"
            )

    # DELETE TASK FUNCTION
    def delete_task(self):

        selected_task = self.task_listbox.curselection()

        if selected_task:

            self.task_listbox.delete(selected_task)

            self.status_label.config(
                text="Task Deleted ❌"
            )

        else:
            messagebox.showwarning(
                "Warning",
                "Please select a task"
            )

    # COMPLETE TASK FUNCTION
    def complete_task(self):

        selected_task = self.task_listbox.curselection()

        if selected_task:

            task = self.task_listbox.get(selected_task)

            # Already completed check
            if not task.startswith("✔ "):

                self.task_listbox.delete(selected_task)

                self.task_listbox.insert(
                    selected_task,
                    "✔ " + task
                )

                self.status_label.config(
                    text="Task Completed ✅"
                )

        else:
            messagebox.showwarning(
                "Warning",
                "Please select a task"
            )

    # SAVE TASKS FUNCTION
    def save_tasks(self):

        tasks = self.task_listbox.get(0, tk.END)

        with open(self.file_name, "w") as file:
# 
            for task in tasks:
                file.write(task + "\n")

        self.status_label.config(
            text="Tasks Saved 💾"
        )

    # LOAD TASKS FUNCTION
    def load_tasks(self):

        try:

            with open(self.file_name, "r") as file:

                tasks = file.readlines()

                for task in tasks:

                    self.task_listbox.insert(
                        tk.END,
                        task.strip()
                    )

        except FileNotFoundError:
            pass


# RUN APP
root = tk.Tk()

app = TodoApp(root)

root.mainloop()