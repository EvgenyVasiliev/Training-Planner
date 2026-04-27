import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

# Основная логика приложения
class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.trainings = []
        self.load_data()  # Загрузка данных из JSON

        # Создание интерфейса
        self.create_widgets()

    def create_widgets(self):
        # Поля ввода
        tk.Label(root, text="Дата:").grid(row=0, column=0, padx=5, pady=5)
        self.date_entry = tk.Entry(root)
        self.date_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Тип тренировки:").grid(row=1, column=0, padx=5, pady=5)
        self.type_entry = tk.Entry(root)
        self.type_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Длительность (мин):").grid(row=2, column=0, padx=5, pady=5)
        self.duration_entry = tk.Entry(root)
        self.duration_entry.grid(row=2, column=1, padx=5, pady=5)

        # Кнопка добавления тренировки
        tk.Button(root, text="Добавить тренировку", command=self.add_training).grid(row=3, column=0, columnspan=2, pady=10)

        # Таблица для отображения тренировок
        self.tree = ttk.Treeview(root, columns=("Дата", "Тип", "Длительность"), show="headings")
        self.tree.heading("Дата", text="Дата")
        self.tree.heading("Тип", text="Тип тренировки")
        self.tree.heading("Длительность", text="Длительность (мин)")
        self.tree.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

        # Фильтры
        tk.Label(root, text="Фильтр по типу:").grid(row=5, column=0, padx=5, pady=5)
        self.filter_type = tk.Entry(root)
        self.filter_type.grid(row=5, column=1, padx=5, pady=5)
        tk.Button(root, text="Применить фильтр", command=self.filter_trainings).grid(row=6, column=0, padx=5, pady=5)

        tk.Label(root, text="Фильтр по дате:").grid(row=5, column=2, padx=5, pady=5)
        self.filter_date = tk.Entry(root)
        self.filter_date.grid(row=5, column=3, padx=5, pady=5)
        tk.Button(root, text="Применить фильтр", command=self.filter_trainings).grid(row=6, column=2, padx=5, pady=5)

    def add_training(self):
        date = self.date_entry.get()
        type = self.type_entry.get()
        duration = self.duration_entry.get()

        # Проверка корректности ввода
        if not date or not type or not duration:
            messagebox.showerror("Ошибка", "Все поля обязательны для заполнения!")
            return
        if not duration.isdigit() or int(duration) <= 0:
            messagebox.showerror("Ошибка", "Длительность должна быть положительным числом!")
            return

        training = {"date": date, "type": type, "duration": int(duration)}
        self.trainings.append(training)
        self.update_table()
        self.save_data()  # Сохранение данных в JSON

    def update_table(self):
        self.tree.delete(*self.tree.get_children())
        for training in self.trainings:
            self.tree.insert("", "end", values=(training["date"], training["type"], training["duration"]))

    def filter_trainings(self):
        filter_type = self.filter_type.get().lower()
        filter_date = self.filter_date.get()

        filtered = []
        for training in self.trainings:
            if (not filter_type or filter_type in training["type"].lower()) and \
               (not filter_date or filter_date == training["date"]):
                filtered.append(training)

        self.tree.delete(*self.tree.get_children())
        for training in filtered:
            self.tree.insert("", "end", values=(training["date"], training["type"], training["duration"]))

    def save_data(self):
        with open("trainings.json", "w") as f:
            json.dump(self.trainings, f)

    def load_data(self):
        try:
            with open("trainings.json", "r") as f:
                self.trainings = json.load(f)
        except FileNotFoundError:
            self.trainings = []

# Запуск приложения
root = tk.Tk()
app = TrainingPlanner(root)
root.mainloop()