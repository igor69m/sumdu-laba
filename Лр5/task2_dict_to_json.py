import json
from pathlib import Path
from typing import Any


def build_robotics_club_dict() -> dict[str, dict[str, Any]]:
    return {
        "u01": {"surname": "Коваленко", "name": "Олег", "address": "вул. Соборна, 12", "school": 5, "grade": 10},
        "u02": {"surname": "Мельник", "name": "Анна", "address": "вул. Харківська, 4", "school": 5, "grade": 11},
        "u03": {"surname": "Бондар", "name": "Іван", "address": "пр. Шевченка, 19", "school": 5, "grade": 8},
        "u04": {"surname": "Ткаченко", "name": "Марія", "address": "вул. Героїв, 7", "school": 12, "grade": 10},
        "u05": {"surname": "Шевченко", "name": "Дмитро", "address": "вул. Лісна, 3", "school": 5, "grade": 11},
        "u06": {"surname": "Кравченко", "name": "Софія", "address": "вул. Садова, 25", "school": 8, "grade": 9},
        "u07": {"surname": "Поліщук", "name": "Артем", "address": "вул. Миру, 11", "school": 12, "grade": 11},
        "u08": {"surname": "Савченко", "name": "Дарина", "address": "вул. Центральна, 2", "school": 5, "grade": 7},
        "u09": {"surname": "Бойко", "name": "Максим", "address": "вул. Зарічна, 16", "school": 8, "grade": 10},
        "u10": {"surname": "Лисенко", "name": "Ірина", "address": "вул. Паркова, 9", "school": 12, "grade": 6},
    }


def save_json(path: Path, data: Any) -> bool:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        return True
    except OSError as exc:
        print(f"Помилка запису JSON '{path}': {exc}")
        return False


def filter_by_school(club: dict[str, dict[str, Any]], school_num: int) -> dict[str, dict[str, Any]]:
    return {sid: info for sid, info in club.items() if info.get("school") == school_num}


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "out"
    all_json = out_dir / "robotics_club_v11.json"
    filtered_json = out_dir / "robotics_school_result.json"

    club = build_robotics_club_dict()
    if not save_json(all_json, club):
        return

    print("=== ЗМІСТ JSON (усі учні) ===")
    print(all_json.read_text(encoding="utf-8"))

    raw_school = input("Введіть номер школи для пошуку (напр. 5, 8, 12): ").strip()
    try:
        school_num = int(raw_school)
    except ValueError:
        print("Помилка: номер школи має бути цілим числом.")
        return

    found = filter_by_school(club, school_num)
    if save_json(filtered_json, found):
        print(f"Знайдено записів: {len(found)}. Збережено у: {filtered_json}")
        print(filtered_json.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()