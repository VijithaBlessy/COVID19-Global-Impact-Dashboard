
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "covid_data_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "docs" / "data"
OUTPUT_FILE = OUTPUT_DIR / "covid_monthly_summary.csv"

print("Loading cleaned COVID-19 dataset...")


df = pd.read_csv(INPUT_FILE, parse_dates=["date"])


df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()

print("Preparing monthly country-wise data...")


monthly = (
    df.sort_values("date")
    .groupby(["country", "month"], as_index=False)
    .agg({
        "total_cases": "last",
        "new_cases": lambda x: x.sum(min_count=1),
        "total_deaths": "last",
        "new_deaths": lambda x: x.sum(min_count=1),
        "people_vaccinated": "last",
        "people_fully_vaccinated": "last",
        "population": "last",
        "total_cases_per_million": "last",
        "total_deaths_per_million": "last",
        "case_fatality_rate": "last"
    })
)


OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


monthly.to_csv(OUTPUT_FILE, index=False, date_format="%Y-%m-%d")

print("\nMonthly dataset created successfully!")
print("Total rows:", len(monthly))
print("Total countries/entities:", monthly["country"].nunique())
print("Date range:", monthly["month"].min(), "to", monthly["month"].max())
print("Output file:", OUTPUT_FILE)
print("File size:", round(OUTPUT_FILE.stat().st_size / (1024 * 1024), 2), "MB")
