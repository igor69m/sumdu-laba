import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def task1_pandas_analysis(data_dir: Path) -> pd.DataFrame:
    df = pd.read_csv(data_dir / "pr05_v11_enriched.csv")
    df["year"] = df["year"].astype(int)
    df["exports_per_capita_proxy"] = df["exports_pct_gdp"] * df["gdp_per_capita"] / 100.0
    filtered_df = df[df["exports_pct_gdp"] > 50].copy()
    sorted_df = df.sort_values(by="exports_pct_gdp", ascending=False).copy()
    grouped_df = df.groupby("country_name", as_index=False).agg(
        mean_exports=("exports_pct_gdp", "mean"),
        max_exports=("exports_pct_gdp", "max"),
        min_exports=("exports_pct_gdp", "min"),
        unique_years=("year", "nunique"),
    )
    grouped_df.to_csv(data_dir / "pr08_task1_summary_v11.csv", index=False, encoding="utf-8")
    print("Filtered:", len(filtered_df), "Top:", sorted_df.iloc[0]["country_name"])
    return grouped_df


def task2_montreal_bikes_2018(data_dir: Path, out_dir: Path) -> None:
    df_bike = pd.read_csv(data_dir / "montreal_cyclistes_2018.csv", parse_dates=["Date"])
    df_bike = df_bike[df_bike["Date"].dt.year == 2018].copy()
    df_bike["Month"] = df_bike["Date"].dt.month
    lanes = ["Berri1", "Maisonneuve1", "Maisonneuve2", "Rachel1", "du_Parc"]
    total_2018 = int(df_bike[lanes].sum().sum())
    monthly = df_bike.groupby("Month")[lanes].sum()
    top3 = {c: int(monthly[c].idxmax()) for c in ["Berri1", "Maisonneuve1", "Rachel1"]}
    print("Total 2018:", total_2018, "Top3:", top3)

    lane_series = monthly["Berri1"]
    plt.figure(figsize=(8.6, 4.5))
    plt.plot(lane_series.index, lane_series.values, marker="o", linewidth=2.2, color="#2563EB")
    plt.xticks(range(1, 13))
    plt.title("Динаміка використання Berri1 за 2018 рік (по місяцях)")
    plt.xlabel("Місяць")
    plt.ylabel("Кількість велосипедистів")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig(out_dir / "fig8_1_bike_2018.png", dpi=180)
    plt.show()


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    data_dir = base_dir / "data"
    out_dir = base_dir / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    task1_pandas_analysis(data_dir)
    task2_montreal_bikes_2018(data_dir, out_dir)


if __name__ == "__main__":
    main()
