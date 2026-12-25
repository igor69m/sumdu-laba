from pathlib import Path


def open_file_safe(path: Path, mode: str):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        return open(path, mode, encoding="utf-8")
    except OSError as exc:
        print(f"Помилка відкриття файлу '{path}' у режимі '{mode}': {exc}")
        return None


def create_tf9_1(path: Path, lines: list[str]) -> bool:
    f = open_file_safe(path, "w")
    if f is None:
        return False
    try:
        for line in lines:
            f.write(line.rstrip("\n") + "\n")
        return True
    finally:
        f.close()


def normalize_line_20(line: str, width: int = 20) -> str:
    clean = line.rstrip("\r\n")
    if len(clean) < width:
        return clean.ljust(width, " ")
    return clean[:width]


def transform_tf9_1_to_tf9_2(src: Path, dst: Path, width: int = 20) -> bool:
    f_in = open_file_safe(src, "r")
    if f_in is None:
        return False
    f_out = open_file_safe(dst, "w")
    if f_out is None:
        f_in.close()
        return False
    try:
        for line in f_in:
            f_out.write(normalize_line_20(line, width) + "\n")
        return True
    finally:
        f_in.close()
        f_out.close()


def read_and_print_tf9_2(path: Path) -> None:
    f = open_file_safe(path, "r")
    if f is None:
        return
    try:
        print(f"\nВміст файлу {path.name} (кожен рядок у квадратних дужках для перевірки довжини):")
        for idx, line in enumerate(f, start=1):
            content = line.rstrip("\r\n")
            print(f"{idx:02d}: [{content}] (len={len(content)})")
    finally:
        f.close()


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    tf9_1 = base_dir / "TF9_1.txt"
    tf9_2 = base_dir / "TF9_2.txt"

    sample_lines = [
        "Короткий рядок",
        "Рядок рівно двадцять",
        "Дуже довгий рядок, який точно перевищує двадцять символів у довжину",
        "Python",
        "СумДУ КН-52/1 — практика з текстових файлів",
    ]

    if create_tf9_1(tf9_1, sample_lines):
        print(f"Створено {tf9_1.name}")
    if transform_tf9_1_to_tf9_2(tf9_1, tf9_2, width=20):
        print(f"Оброблено та записано {tf9_2.name}")
    read_and_print_tf9_2(tf9_2)

    print("\nПеревірка обробки помилки відкриття неіснуючого файлу:")
    read_and_print_tf9_2(base_dir / "NO_SUCH_FILE.txt")


if __name__ == "__main__":
    main()