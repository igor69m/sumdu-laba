"""Графічний інтерфейс користувача на базі бібліотеки tkinter."""
import tkinter as tk
from tkinter import messagebox
from typing import Dict, List

from .models import Question, TestSessionResult
from .storage import DataManager


class QuizApp:
    """Головний клас настільного застосунку для тестування знань."""

    def __init__(self, root: tk.Tk, manager: DataManager, config: Dict[str, object]) -> None:
        self.root = root
        self.manager = manager
        self.config = config
        self.root.title(str(config.get("app_title", "Тестування знань")))
        self.root.geometry("680x460")
        self.root.resizable(False, False)

        self.questions: List[Question] = []
        self.current_idx = 0
        self.correct_count = 0
        self.category_stats: Dict[str, Dict[str, int]] = {}
        self.selected_var = tk.IntVar(value=-1)
        self.student_name = ""

        try:
            self.questions = self.manager.load_questions()
        except (FileNotFoundError, ValueError) as exc:
            messagebox.showerror("Помилка даних", str(exc))
            self.root.destroy()
            return

        self._build_start_screen()

    def _clear_window(self) -> None:
        for widget in self.root.winfo_children():
            widget.destroy()

    def _build_start_screen(self) -> None:
        self._clear_window()
        tk.Label(self.root, text="Інтерактивне тестування знань з Python",
                 font=("Segoe UI", 16, "bold")).pack(pady=(50, 12))
        tk.Label(self.root, text="Введіть ваше прізвище та ім'я:",
                 font=("Segoe UI", 11)).pack(pady=4)

        self.name_entry = tk.Entry(self.root, font=("Segoe UI", 12), width=32)
        self.name_entry.pack(pady=8)
        self.name_entry.insert(0, "Мотузко Ігор")

        tk.Button(self.root, text="Почати тест", font=("Segoe UI", 12, "bold"),
                  bg="#2563EB", fg="white", width=18, command=self._start_quiz).pack(pady=18)
        tk.Label(self.root,
                 text=f"Кількість питань: {len(self.questions)} | Поріг складання: {self.config['pass_threshold_pct']}%",
                 font=("Segoe UI", 10), fg="#475569").pack(pady=4)

    def _start_quiz(self) -> None:
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Увага", "Будь ласка, введіть ім'я студента.")
            return
        self.student_name = name
        self.current_idx = 0
        self.correct_count = 0
        self.category_stats = {}
        self._show_question()

    def _show_question(self) -> None:
        self._clear_window()
        q = self.questions[self.current_idx]
        self.selected_var.set(-1)

        tk.Label(self.root,
                 text=f"Питання {self.current_idx + 1} з {len(self.questions)}  |  Категорія: {q.category}",
                 font=("Segoe UI", 10, "bold"), fg="#475569").pack(anchor="w", padx=28, pady=(24, 6))

        tk.Label(self.root, text=q.text, font=("Segoe UI", 13, "bold"),
                 wraplength=620, justify="left").pack(anchor="w", padx=28, pady=(6, 16))

        for idx, opt in enumerate(q.options):
            tk.Radiobutton(self.root, text=opt, variable=self.selected_var, value=idx,
                           font=("Segoe UI", 11), anchor="w").pack(fill="x", padx=40, pady=4)

        tk.Button(self.root, text="Відповісти", font=("Segoe UI", 11, "bold"),
                  bg="#2563EB", fg="white", width=16, command=self._submit_answer).pack(pady=24)

    def _submit_answer(self) -> None:
        choice = self.selected_var.get()
        if choice == -1:
            messagebox.showwarning("Увага", "Оберіть один із варіантів відповіді.")
            return

        q = self.questions[self.current_idx]
        stats = self.category_stats.setdefault(q.category, {"correct": 0, "total": 0})
        stats["total"] += 1
        if q.is_correct(choice):
            self.correct_count += 1
            stats["correct"] += 1

        self.current_idx += 1
        if self.current_idx < len(self.questions):
            self._show_question()
        else:
            self._finish_quiz()

    def _finish_quiz(self) -> None:
        total = len(self.questions)
        pct = (self.correct_count / total * 100.0) if total else 0.0
        passed = pct >= float(self.config.get("pass_threshold_pct", 60.0))

        result = TestSessionResult(
            student_name=self.student_name,
            total_questions=total,
            correct_answers=self.correct_count,
            score_pct=pct,
            passed=passed,
            category_stats=self.category_stats,
        )

        report_path = None
        try:
            self.manager.save_result(result)
            report_path = self.manager.generate_charts_and_html_report(result)
        except Exception as exc:
            messagebox.showerror("Помилка збереження", f"Не вдалося зберегти звіт: {exc}")

        self._clear_window()
        status_text = "ТЕСТ СКЛАДЕНО" if passed else "ТЕСТ НЕ СКЛАДЕНО"
        color = "#10B981" if passed else "#EF4444"
        tk.Label(self.root, text=status_text, font=("Segoe UI", 18, "bold"), fg=color).pack(pady=(55, 10))
        tk.Label(self.root, text=f"Студент: {self.student_name}", font=("Segoe UI", 12)).pack(pady=4)
        tk.Label(self.root, text=f"Результат: {self.correct_count} / {total} ({pct:.1f}%)",
                 font=("Segoe UI", 14, "bold")).pack(pady=8)
        if report_path:
            tk.Label(self.root, text=f"Звіт збережено: {report_path.name}",
                     font=("Segoe UI", 10), fg="#475569").pack(pady=6)

        tk.Button(self.root, text="Пройти ще раз", font=("Segoe UI", 11),
                  command=self._build_start_screen).pack(pady=14)
