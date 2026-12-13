"""Recreate the SVG charts from the committed preliminary CSV. Python 3, no dependencies."""
import csv
from pathlib import Path
from html import escape
root = Path(__file__).resolve().parents[1]
with (root / "data/preliminary/github_accounts.csv").open(encoding="utf-8") as f:
    rows = [(r["country"], int(r["accounts"]), 1000*int(r["accounts"])/int(r["population_2026"])) for r in csv.DictReader(f)]
def draw(index, title, unit, maximum, filename):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="520" viewBox="0 0 960 520"><rect width="960" height="520" fill="#fff"/><g font-family="Arial,sans-serif" fill="#172b3a">',
             f'<text x="32" y="40" font-size="25" font-weight="bold">{title}</text>',
             '<text x="32" y="67" font-size="14" fill="#64748b">Exploratory snapshot · mixed reporting periods · not a harmonized ranking</text>']
    for i, row in enumerate(sorted(rows, key=lambda r:r[index], reverse=True)):
        country, value = escape(row[0]), row[index]
        y, w = 96+i*48, value/maximum*570
        color = "#087e62" if country=="Saudi Arabia" else "#a3aeb8" if country=="China" else "#527c9c"
        label = f"{value/1e6 if index==1 else value:.1f}{unit}"
        parts.append(f'<text x="32" y="{y+22}" font-size="17">{country}</text><rect x="190" y="{y}" width="{w:.2f}" height="30" rx="3" fill="{color}"/><text x="{200+w:.2f}" y="{y+22}" font-size="16">{label}</text>')
    parts.append('<text x="32" y="460" font-size="13" fill="#64748b">Sources: preliminary CSV; GitHub Innovation Graph / Octoverse and 2026 population estimates.</text><text x="32" y="481" font-size="13" fill="#64748b">China: platform coverage differs. Saudi observation is a series maximum, not a matched quarter.</text><text x="32" y="503" font-size="13" font-weight="bold" fill="#087e62">KSA SOFTWARE  /  December 2026</text></g></svg>')
    (root / "charts").mkdir(exist_ok=True)
    (root / "charts" / filename).write_text("".join(parts), encoding="utf-8")
draw(1,"GitHub developer accounts","m",32000000,"github-accounts.svg")
draw(2,"GitHub accounts per 1,000 residents","",80,"github-density.svg")
