import csv
import json
from pathlib import Path
import requests

INDICATOR = "NE.EXP.GNFS.ZS"  # Exports of goods and services (% of GDP)
YEARS = ("2015", "2019")


def build_api_url(indicator: str = INDICATOR, per_page: int = 1000) -> str:
    return (
        f"https://api.worldbank.org/v2/country/all/indicator/{indicator}"
        f"?format=json&date=2015:2019&per_page={per_page}"
    )


def fetch_json_from_api(url: str, timeout: int = 20) -> list:
    response = requests.get(url, timeout=timeout)
    print(f"HTTP status_code: {response.status_code}")
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list) or len(data) < 2 or not isinstance(data[1], list):
        raise ValueError("Неочікуваний формат відповіді API Світового банку.")
    return data


def save_json_file(payload: list, json_path: Path) -> bool:
    try:
        json_path.parent.mkdir(parents=True, exist_ok=True)
        with json_path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        return True
    except OSError as exc:
        print(f"Помилка запису JSON-файлу '{json_path}': {exc}")
        return False


def extract_filtered_rows(records: list[dict], years: tuple[str, ...]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for item in records:
        year = str(item.get("date", ""))
        if year not in years:
            continue
        country = item.get("country") or {}
        rows.append(
            {
                "country_code": item.get("countryiso3code") or country.get("id", ""),
                "country_name": country.get("value", ""),
                "year": year,
                "exports_pct_gdp": "" if item.get("value") is None else str(item.get("value")),
            }
        )
    return rows


def save_csv_file(rows: list[dict[str, str]], csv_path: Path) -> bool:
    fieldnames = ["country_code", "country_name", "year", "exports_pct_gdp"]
    try:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        return True
    except OSError as exc:
        print(f"Помилка запису CSV-файлу '{csv_path}': {exc}")
        return False


def print_file_preview(path: Path, max_chars: int = 1500) -> None:
    try:
        content = path.read_text(encoding="utf-8")
        print(f"\n=== {path.name} (показ перших {max_chars} символів) ===")
        print(content[:max_chars])
    except OSError as exc:
        print(f"Помилка читання файлу '{path}': {exc}")


def main() -> None:
    base_dir = Path(__file__).resolve().parent / "data"
    json_path = base_dir / "exports_v11_2015_2019.json"
    csv_path = base_dir / "exports_v11_2015_2019.csv"

    url = build_api_url()
    try:
        payload = fetch_json_from_api(url)
    except requests.RequestException as exc:
        print(f"Помилка HTTP-запиту: {exc}")
        return

    if save_json_file(payload, json_path):
        rows = extract_filtered_rows(payload[1], YEARS)
        if save_csv_file(rows, csv_path):
            print(f"Збережено записів у CSV (2015 та 2019): {len(rows)}")
            print_file_preview(json_path, max_chars=1200)
            print_file_preview(csv_path, max_chars=1500)


if __name__ == "__main__":
    main()