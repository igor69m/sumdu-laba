"""Модуль завантаження питань, збереження статистики та генерації звітів."""
import csv
import json
from pathlib import Path
from typing import List, Dict
import pandas as pd
import matplotlib.pyplot as plt

from .models import Question, TestSessionResult


class DataManager:
    """Клас для роботи з файлами JSON/CSV, візуалізацією та HTML-звітом."""

    def __init__(self, base_dir: Path, config: Dict[str, object]) -> None:
        self.base_dir = base_dir
        self.config = config
        self.questions_path = base_dir / str(config["questions_file"])
        self.csv_path = base_dir / str(config["results_csv"])
        self.json_path = base_dir / str(config["results_json"])
        self.report_html_path = base_dir / str(config["report_html"])
        self.chart_dir = base_dir / str(config["chart_dir"])
        self.chart_dir.mkdir(parents=True, exist_ok=True)

    def load_questions(self) -> List[Question]:
        """Завантажує питання з JSON-файлу з перевіркою структури."""
        if not self.questions_path.exists():
            raise FileNotFoundError(f"Файл питань не знайдено: {self.questions_path}")

        with open(self.questions_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)

        if not isinstance(raw_data, list) or not raw_data:
            raise ValueError("Файл питань порожній або має некоректний формат.")

        questions: List[Question] = []
        for idx, item in enumerate(raw_data, start=1):
            try:
                q = Question(
                    category=str(item["category"]),
                    text=str(item["question"]),
                    options=[str(o) for o in item["options"]],
                    correct_index=int(item["correct"]),
                    explanation=str(item.get("explanation", "")),
                )
                if len(q.options) < 2 or not (0 <= q.correct_index < len(q.options)):
                    raise ValueError(f"Некоректні варіанти у питанні №{idx}")
                questions.append(q)
            except KeyError as exc:
                raise ValueError(f"У питанні №{idx} відсутнє поле: {exc}") from exc
        return questions

    def save_result(self, result: TestSessionResult) -> None:
        """Зберігає результат тестування одночасно у CSV та JSON."""
        flat = result.to_flat_dict()

        # 1. Збереження у CSV
        file_exists = self.csv_path.exists()
        with open(self.csv_path, "a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(flat.keys()))
            if not file_exists:
                writer.writeheader()
            writer.writerow(flat)

        # 2. Збереження у JSON
        history: List[Dict[str, object]] = []
        if self.json_path.exists():
            try:
                with open(self.json_path, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except json.JSONDecodeError:
                history = []
        history.append(flat)
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)

    def generate_charts_and_html_report(self, result: TestSessionResult) -> Path:
        """Будує 2 графіки matplotlib та формує підсумковий HTML-звіт."""
        # Графік 1: Відсоток правильних відповідей за категоріями
        cats = list(result.category_stats.keys())
        pcts = [
            (v["correct"] / v["total"] * 100.0) if v["total"] else 0.0
            for v in result.category_stats.values()
        ]
        chart1 = self.chart_dir / "category_scores.png"
        plt.figure(figsize=(7.5, 4.0))
        plt.bar(cats, pcts, color="#2563EB")
        plt.ylim(0, 110)
        plt.title(f"Результати за категоріями — {result.student_name}")
        plt.xlabel("Категорія")
        plt.ylabel("Успішність, %")
        plt.xticks(rotation=15, ha="right")
        plt.grid(True, axis="y", linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig(chart1, dpi=150)
        plt.close()

        # Графік 2: Співвідношення правильних та неправильних відповідей
        wrong = result.total_questions - result.correct_answers
        chart2 = self.chart_dir / "overall_pie.png"
        plt.figure(figsize=(5.5, 4.0))
        plt.pie(
            [result.correct_answers, wrong],
            labels=["Правильно", "Помилки"],
            autopct="%1.1f%%",
            colors=["#10B981", "#EF4444"],
            startangle=90,
        )
        plt.title("Загальна структура відповідей")
        plt.tight_layout()
        plt.savefig(chart2, dpi=150)
        plt.close()

        # Таблиця історії з pandas
        history_html = ""
        if self.csv_path.exists():
            df = pd.read_csv(self.csv_path)
            history_html = df.to_html(index=False, border=0, classes="tbl")

        html = f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<title>Звіт тестування — {result.student_name}</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 28px; color: #1e293b; }}
  h1 {{ color: #0f172a; }}
  .kpi {{ display: flex; gap: 16px; margin: 16px 0; }}
  .card {{ background: #f1f5f9; padding: 12px 18px; border-radius: 8px; }}
  .tbl {{ border-collapse: collapse; width: 100%; margin-top: 12px; }}
  .tbl th, .tbl td {{ border: 1px solid #cbd5e1; padding: 8px; text-align: left; }}
  .tbl th {{ background: #1e293b; color: white; }}
</style>
</head>
<body>
  <h1>Підсумковий звіт тестування знань</h1>
  <p><b>Студент:</b> {result.student_name} | <b>Дата:</b> {result.timestamp}</p>
  <div class="kpi">
    <div class="card"><b>Правильних відповідей:</b> {result.correct_answers} / {result.total_questions}</div>
    <div class="card"><b>Результат:</b> {result.score_pct:.1f}%</div>
    <div class="card"><b>Статус:</b> {"Складено" if result.passed else "Не складено"}</div>
  </div>
  <h2>Графічна аналітика</h2>
  <img src="category_scores.png" width="520" alt="Category chart">
  <img src="overall_pie.png" width="380" alt="Overall chart">
  <h2>Історія спроб (з CSV)</h2>
  {history_html}
</body>
</html>"""
        self.report_html_path.write_text(html, encoding="utf-8")
        return self.report_html_path
