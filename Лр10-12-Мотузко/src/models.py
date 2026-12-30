"""Модуль моделей даних для програми тестування знань."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict


@dataclass
class Question:
    """Клас, що інкапсулює одне тестове питання."""
    category: str
    text: str
    options: List[str]
    correct_index: int
    explanation: str = ""

    def is_correct(self, selected_index: int) -> bool:
        """Перевіряє правильність обраної відповіді."""
        return selected_index == self.correct_index


@dataclass
class TestSessionResult:
    """Клас для збереження результатів однієї спроби тестування."""
    student_name: str
    total_questions: int
    correct_answers: int
    score_pct: float
    passed: bool
    category_stats: Dict[str, Dict[str, int]] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def to_flat_dict(self) -> Dict[str, object]:
        """Повертає плоский словник для експорту в CSV/JSON."""
        return {
            "timestamp": self.timestamp,
            "student_name": self.student_name,
            "total_questions": self.total_questions,
            "correct_answers": self.correct_answers,
            "score_pct": round(self.score_pct, 2),
            "passed": "Так" if self.passed else "Ні",
        }
