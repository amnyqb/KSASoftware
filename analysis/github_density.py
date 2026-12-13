"""Reproduce preliminary density table; mixed-period snapshot, not a ranking."""
import csv
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "data/preliminary/github_accounts.csv"
with p.open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        density = 1000 * int(row["accounts"]) / int(row["population_2026"])
        print(f'{row["country"]}: {density:.1f} accounts per 1,000 residents ({row["account_period"]})')
