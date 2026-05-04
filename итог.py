import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox

DATA_FILE = "trainings.json"

class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.root.geometry("700x500")
        self.trainings = []

        # Поля ввода
        tk.Label(root, text="Дата (ГГГГ-ММ-ДД):").pack(pady=2)
        self.date_entry = tk.Entry(root, width=30)
        self.date_entry.pack()

        tk.Label(root, text="Тип тренировки:").pack(pady=2)
        self.type_entry = tk.Entry(root, width=30)
        self.type_entry.pack()

        tk.Label(root, text="Длительность (мин):").pack(pady=2)
        self.duration_entry = tk.Entry(root, width=30)
        self.duration_entry.pack()

        tk.Button(root, text="Добавить тренировку", command=self.add_training).pack(pady=10)

        # Фильтры
        filter_frame = tk.Frame(root)
        filter_frame.pack(pady=5)

        tk.Label(filter_frame, text="Фильтр по типу:").grid(row=0, column=0, padx=5)
        self.filter_type_var = tk.StringVar()
        self.filter_type_entry = tk.Entry(filter_frame, textvariable=self.filter_type_var, width=15)
        self.filter_type_entry.grid(row=0, column=1, padx=5)

        tk.Label(filter_frame, text="Фильтр по дате:").grid(row=0, column=2, padx=5)
        self.filter_date_var = tk.StringVar()
        self.filter_date_entry = tk.Entry(filter_frame, textvariable=self.filter_date_var, width=15)
        self.filter_date_entry.grid(row=0, column=3, padx=5)

        tk.Button(filter_frame, text="Применить фильтр", command=self.refresh_table).grid(row=0, column=4, padx=10)
        tk.Button(filter_frame, text="Сбросить фильтр", command=self.reset_filter).grid(row=0, column=5)

        # Таблица
        self.tree = ttk.Treeview(root, columns=("date", "type", "duration"), show="headings")
        self.tree.heading("date", text="Дата")
        self.tree.heading("type", text="Тип")
        self.tree.heading("duration", text="Длительность (мин)")
        self.tree.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        self.load_data()
        self.refresh_table()

    def validate_date(self, date_str):
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def add_training(self):
        date = self.date_entry.get().strip()
        training_type = self.type_entry.get().strip()
        duration_str = self.duration_entry.get().strip()

        if not date or not training_type or not duration_str:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return

        if not self.validate_date(date):
            messagebox.showerror("Ошибка", "Неверный формат даты. Используйте ГГГГ-ММ-ДД")
            return

        try:
            duration = float(duration_str)
            if duration <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Длительность должна быть положительным числом")
            return

        self.trainings.append({"date": date, "type": training_type, "duration": duration})
        self.save_data()
        self.refresh_table()
        self.date_entry.delete(0, tk.END)
        self.type_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        filter_type = self.filter_type_var.get().strip().lower()
        filter_date = self.filter_date_var.get().strip()

        for t in self.trainings:
            if filter_type and filter_type not in t["type"].lower():
                continue
            if filter_date and filter_date != t["date"]:
                continue
            self.tree.insert("", tk.END, values=(t["date"], t["type"], t["duration"]))

    def reset_filter(self):
        self.filter_type_var.set("")
        self.filter_date_var.set("")
        self.refresh_table()

    def save_data(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.trainings, f, indent=4, ensure_ascii=False)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                self.trainings = json.load(f)

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlanner(root)
    root.mainloop()