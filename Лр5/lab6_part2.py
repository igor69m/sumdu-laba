import csv
from pathlib import Path


def ensure_csv_headers(csv_path: Path, fieldnames: list[str]) -> None:
    if not csv_path.exists():
        return
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        first_row = next(reader, None)
        if first_row == fieldnames:
            return
        rest = [] if first_row is None else [first_row] + list(reader)
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(fieldnames)
        writer.writerows(rest)


def parse_country_queries(raw: str) -> list[str]:
    parts = [p.strip().lower() for p in raw.split(",")]
    return [p for p in parts if p]


def search_countries_in_csv(
    src_csv: Path, queries: list[str], fieldnames: list[str]
) -> list[dict[str, str]]:
    ensure_csv_headers(src_csv, fieldnames)
    matches: list[dict[str, str]] = []
    with src_csv.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("country_name") or "").strip().lower()
            code = (row.get("country_code") or "").strip().lower()
            if any(q in name or q == code for q in queries):
                matches.append({k: (row.get(k) or "") for k in fieldnames})
    return matches


def write_results_csv(dst_csv: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> bool:
    try:
        dst_csv.parent.mkdir(parents=True, exist_ok=True)
        with dst_csv.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        return True
    except OSError as exc:
        print(f"Помилка запису файлу '{dst_csv}': {exc}")
        return False


def main() -> None:
    fieldnames = ["country_code", "country_name", "year", "exports_pct_gdp"]
    base_dir = Path(__file__).resolve().parent
    default_src = base_dir.parent / "lab05_part1" / "data" / "exports_v11_2015_2019.csv"

    src_raw = input(f"Шлях до вхідного CSV [{default_src}]: ").strip()
    src_csv = Path(src_raw) if src_raw else default_src

    raw_countries = input("Введіть назви або коди країн через кому (напр. Ukraine, Germany): ").strip()
    queries = parse_country_queries(raw_countries)
    if not queries:
        print("Помилка: потрібно ввести хоча б одну назву країни.")
        return

    out_name = input("Назва нового CSV-файлу (напр. filtered_v11.csv): ").strip() or "filtered_v11.csv"
    if not out_name.lower().endswith(".csv"):
        out_name += ".csv"
    dst_csv = base_dir / "out" / out_name

    try:
        rows = search_countries_in_csv(src_csv, queries, fieldnames)
    except FileNotFoundError:
        print(f"Помилка: вхідний файл '{src_csv}' не знайдено.")
        return
    except (OSError, csv.Error) as exc:
        print(f"Помилка читання CSV '{src_csv}': {exc}")
        return

    if write_results_csv(dst_csv, rows, fieldnames):
        print(f"Знайдено записів: {len(rows)}. Збережено у: {dst_csv}")


if __name__ == "__main__":
    main()