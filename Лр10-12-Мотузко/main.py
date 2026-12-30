"""Точка входу до застосунку тестування знань (Варіант 11)."""
import json
import tkinter as tk
from pathlib import Path

from src.storage import DataManager
from src.gui import QuizApp


def load_config(config_path: Path) -> dict:
    """Зчитує конфігураційний файл config.json."""
    if not config_path.exists():
        raise FileNotFoundError(f"Конфігураційний файл не знайдено: {config_path}")
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    try:
        config = load_config(base_dir / "config.json")
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        print(f"Помилка ініціалізації: {exc}")
        return

    manager = DataManager(base_dir, config)
    root = tk.Tk()
    QuizApp(root, manager, config)
    root.mainloop()


if __name__ == "__main__":
    main()
