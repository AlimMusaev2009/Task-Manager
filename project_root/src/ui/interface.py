import tkinter as tk
from tkinter import messagebox
from src.manager import TaskManager
from .components.AppButton import AppButton
from .components.AppLabel import AppLabel

class Interface:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("500x600")
        self.root.title("Task Manager v0.2.0")
        self.root.configure(bg="black")
        self.manager = TaskManager()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_menu(self):
        self.clear_window()
        AppLabel(self.root, "Главное меню", "title")

        btn_show = AppButton(self.root, "primary", "Показать задачи", self.show_tasks)
        btn_show.pack(pady=10)

        btn_add = AppButton(self.root, "secondary", "Добавить задачу", self.show_add_form)
        btn_add.pack(pady=10)

        btn_exit = AppButton(self.root, "exit", "Выход", self.root.quit)
        btn_exit.pack(pady=10)

    def show_tasks(self):
        self.clear_window()
        AppLabel(self.root, "Список задач:", "title")

        tasks = self.manager.get_all_tasks()

        if not tasks:
            AppLabel(self.root, "Задач пока нет.", "subtitle")
        else:
            for task in tasks:
                status_icon = "[✓]" if task.status == "done" else "[ ]"
                text = f"{status_icon} {task.title} | {task.description}"
                AppLabel(self.root, text)

        btn_back = AppButton(self.root, "exit", "Назад", self.show_menu)
        btn_back.pack(pady=10)

    def show_add_form(self):
        self.clear_window()
        AppLabel(self.root, "Новая задача", "title")

        AppLabel(self.root, "Название задачи:")
        self.entry_title = tk.Entry(self.root, width=40)
        self.entry_title.pack(pady=5)

        AppLabel(self.root, "Описание задачи:")
        self.entry_desc = tk.Entry(self.root, width=40)
        self.entry_desc.pack(pady=5)

        btn_save = AppButton(self.root, "primary", "Сохранить", self.add_task_action)
        btn_save.pack(pady=20)

        btn_back = AppButton(self.root, "exit", "Назад", self.show_menu)
        btn_back.pack(pady=5)

    def add_task_action(self):
        title = self.entry_title.get().strip()
        desc = self.entry_desc.get().strip()

        if not title:
            messagebox.showwarning("Ошибка", "Название не может быть пустым!")
            return

        self.manager.create_task(title, desc)
        self.show_tasks()
