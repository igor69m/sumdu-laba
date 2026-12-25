from typing import Any


def print_all(club: dict[str, dict[str, Any]]) -> None:
    if not club:
        print("Словник порожній.")
        return
    for student_id, info in club.items():
        print(
            f"{student_id}: {info['surname']} {info['name']}, "
            f"школа №{info['school']}, {info['grade']} клас, "
            f"адреса: {info['address']}"
        )


def add_student(club: dict[str, dict[str, Any]]) -> None:
    student_id = input("Введи ключ (наприклад, u11): ").strip()
    if not student_id:
        print("Помилка: ключ не може бути порожнім.")
        return
    if student_id in club:
        print(f"Помилка: запис '{student_id}' уже існує.")
        return

    surname = input("Прізвище: ").strip()
    name = input("Ім'я: ").strip()
    address = input("Адреса: ").strip()
    if not surname or not name or not address:
        print("Помилка: прізвище, ім'я та адреса є обов'язковими.")
        return

    try:
        school = int(input("Номер школи: ").strip())
        grade = int(input("Клас (1-11): ").strip())
        if not (1 <= grade <= 11) or school <= 0:
            raise ValueError("Некоректний номер школи або класу.")
    except ValueError as exc:
        print(f"Помилка введення чисел: {exc}")
        return

    club[student_id] = {
        "surname": surname,
        "name": name,
        "address": address,
        "school": school,
        "grade": grade,
    }
    print(f"Додано запис '{student_id}'.")


def delete_student(club: dict[str, dict[str, Any]]) -> None:
    student_id = input("Введи ключ для видалення: ").strip()
    try:
        removed = club.pop(student_id)
        print(f"Видалено запис '{student_id}' ({removed['surname']} {removed['name']}).")
    except KeyError:
        print(f"Помилка: запис із ключем '{student_id}' не існує.")


def print_sorted_by_keys(club: dict[str, dict[str, Any]]) -> None:
    keys = sorted(club.keys())
    print("Відсортовані ключі:", keys)
    for k in keys:
        info = club[k]
        print(f"  {k}: {info['surname']} {info['name']} (школа №{info['school']}, {info['grade']} кл.)")


def senior_students_in_school(
    club: dict[str, dict[str, Any]], school_num: int
) -> list[dict[str, tuple[str, str, str]]]:
    result: list[dict[str, tuple[str, str, str]]] = []
    for student_id, info in club.items():
        if info["school"] == school_num and info["grade"] in (10, 11):
            result.append({student_id: (info["surname"], info["name"], info["address"])})
    return result


def create_initial_club() -> dict[str, dict[str, Any]]:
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


def main() -> None:
    club = create_initial_club()
    while True:
        print("\n--- Гурток з робототехніки (Варіант 11) ---")
        print("1 - Вивести всі записи словника")
        print("2 - Додати новий запис")
        print("3 - Видалити запис за ключем")
        print("4 - Перегляд за відсортованими ключами")
        print("5 - Старшокласники (10-11 кл.) заданої школи [ключ: кортеж]")
        print("0 - Вихід")
        choice = input("Обери пункт меню: ").strip()

        if choice == "1":
            print_all(club)
        elif choice == "2":
            add_student(club)
        elif choice == "3":
            delete_student(club)
        elif choice == "4":
            print_sorted_by_keys(club)
        elif choice == "5":
            try:
                school_num = int(input("Введи номер школи: ").strip())
            except ValueError:
                print("Помилка: номер школи має бути цілим числом.")
                continue
            selected = senior_students_in_school(club, school_num)
            print(f"Результат для школи №{school_num}:", selected)
        elif choice == "0":
            break
        else:
            print("Невірний пункт меню.")


if __name__ == "__main__":
    main()