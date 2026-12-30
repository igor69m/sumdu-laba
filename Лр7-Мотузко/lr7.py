import csv
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def load_series_from_csv(csv_path: Path) -> dict[str, dict[int, float]]:
    data: dict[str, dict[int, float]] = {}
    try:
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                country = (row.get("country_name") or "").strip()
                raw_year = (row.get("year") or "").strip()
                raw_val = (row.get("exports_pct_gdp") or "").strip()
                if not country or not raw_year or not raw_val:
                    continue
                try:
                    year = int(raw_year)
                    val = float(raw_val)
                except ValueError:
                    continue
                data.setdefault(country, {})[year] = val
    except FileNotFoundError:
        print(f"Помилка: файл '{csv_path}' не знайдено.")
    except (OSError, csv.Error) as exc:
        print(f"Помилка читання CSV '{csv_path}': {exc}")
    return data


def plot_line_comparison(data: dict[str, dict[int, float]], c1: str, c2: str) -> None:
    common_years = sorted(set(data[c1].keys()) & set(data[c2].keys()))
    years = np.array(common_years, dtype=int)
    v1 = np.array([data[c1][y] for y in common_years], dtype=float)
    v2 = np.array([data[c2][y] for y in common_years], dtype=float)

    plt.figure(figsize=(8.2, 4.6))
    plt.plot(years, v1, marker="o", linewidth=2, label=c1)
    plt.plot(years, v2, marker="s", linewidth=2, label=c2)
    plt.title(f"Exports of goods and services (% of GDP): {c1} vs {c2}", fontsize=13)
    plt.xlabel("Year", fontsize=11)
    plt.ylabel("Exports (% of GDP)", fontsize=11)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()


def plot_country_bar(data: dict[str, dict[int, float]], country: str) -> None:
    years_sorted = sorted(data[country].keys())
    vals = np.array([data[country][y] for y in years_sorted], dtype=float)

    plt.figure(figsize=(8.2, 4.6))
    plt.bar([str(y) for y in years_sorted], vals, color="#2563EB")
    plt.title(f"Exports of goods and services (% of GDP) — {country}", fontsize=13)
    plt.xlabel("Year", fontsize=11)
    plt.ylabel("Exports (% of GDP)", fontsize=11)
    plt.grid(True, axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()


def plot_year_pie(data: dict[str, dict[int, float]], c1: str, c2: str, year: int) -> None:
    v1, v2 = data[c1].get(year), data[c2].get(year)
    if v1 is None or v2 is None:
        print(f"Немає даних для обох країн за {year} рік.")
        return

    vals = np.array([v1, v2], dtype=float)
    labels = [c1, c2]

    def fmt(pct, allvals):
        abs_v = pct / 100.0 * np.sum(allvals)
        return f"{pct:.1f}%\n({abs_v:.1f})"

    plt.figure(figsize=(6.2, 5.2))
    _, _, autotexts = plt.pie(
        vals,
        labels=labels,
        autopct=lambda pct: fmt(pct, vals),
        startangle=90,
        colors=["#2563EB", "#D97706"],
    )
    plt.setp(autotexts, size=9, weight="bold", color="white")
    plt.title(f"Exports (% of GDP) share: {c1} vs {c2} ({year})", fontsize=12)
    plt.tight_layout()
    plt.show()


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / "data" / "exports_ukr_pol_v11.csv"
    data = load_series_from_csv(csv_path)
    if not data:
        return

    c1, c2 = "Ukraine", "Poland"
    if c1 not in data or c2 not in data:
        print("У CSV відсутні дані для Ukraine або Poland.")
        return

    plot_line_comparison(data, c1, c2)

    user_country = input(f"Введіть назву країни ({', '.join(data.keys())}): ").strip()
    matched = next((k for k in data if k.lower() == user_country.lower()), None)
    if not matched:
        print(f"Країну '{user_country}' не знайдено.")
        return
    plot_country_bar(data, matched)

    available_years = sorted(set(data[c1].keys()) & set(data[c2].keys()))
    try:
        year = int(input(f"Введіть рік ({available_years[0]}..{available_years[-1]}): ").strip())
    except ValueError:
        print("Помилка: рік має бути цілим числом.")
        return
    plot_year_pie(data, c1, c2, year)


if __name__ == "__main__":
    main()