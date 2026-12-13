"""Recreate the rank-history SVG from the committed CSV. Python 3, no dependencies."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with (root / "data/saudi-github-rank-history.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="390" viewBox="0 0 860 390"><rect width="860" height="390" fill="white"/><g font-family="Arial,sans-serif" fill="#183447"><text x="30" y="35" font-size="23" font-weight="bold">Saudi Arabia: global GitHub account rank</text><text x="30" y="60" font-size="14">Same quarter each year · EU aggregate excluded · smaller rank is better</text>']
for rank in range(36, 41):
    y = 100 + (rank - 36) * 40
    parts.append(f'<text x="35" y="{y+5}" font-size="14">{rank}</text><path d="M65 {y} H820" stroke="#dce4e8"/>')
points = [(130 + i * 630 // (len(rows)-1), 100 + (int(r["global_economy_rank"])-36)*40) for i, r in enumerate(rows)]
parts.append('<polyline points="' + ' '.join(f'{x},{y}' for x, y in points) + '" fill="none" stroke="#087e62" stroke-width="4"/>')
for row, (x, y) in zip(rows, points):
    rank, year, quarter, accounts = (int(row[k]) for k in ("global_economy_rank", "year", "quarter", "accounts"))
    parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#087e62"/><text x="{x}" y="{y-15}" text-anchor="middle" font-size="17" font-weight="bold">#{rank}</text><text x="{x}" y="290" text-anchor="middle" font-size="15">{year} Q{quarter}</text><text x="{x}" y="312" text-anchor="middle" font-size="13">{accounts:,} accounts</text>')
parts.append('<text x="30" y="345" font-size="12">Source: GitHub Innovation Graph, developers.csv · 13 Dec 2026</text><text x="30" y="370" font-size="13" font-weight="bold" fill="#087e62">KSA Software</text></g></svg>')
(root / "charts").mkdir(exist_ok=True)
(root / "charts/saudi-rank-history.svg").write_text(''.join(parts), encoding="utf-8")
