"""Generate branded SVGs from repository CSVs. Python 3, standard library."""
import csv
from pathlib import Path
from html import escape
root = Path(__file__).resolve().parents[1]
def chart(csv_name, label, value, title, subtitle, source, filename, approximate=False):
    with (root / "data" / csv_name).open() as f:
        rows = [(r[label], float(r[value])) for r in csv.DictReader(f)]
    width, height = 900, 165 + 49 * len(rows)
    maximum = max(v for _, v in rows)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">', f'<text x="30" y="36" font-size="24" font-weight="bold">{escape(title)}</text>', f'<text x="30" y="61" font-size="14" fill="#64748b">{escape(subtitle)}</text>']
    for i, (name, val) in enumerate(rows):
        y = 80 + i*49
        w = 510*val/maximum
        color = "#087e62" if name == "Saudi Arabia" or label == "year" else "#527c9c"
        shown = f"~{val:g}%" if approximate else f"{val:,.0f}"
        parts.append(f'<text x="30" y="{y+21}" font-size="16">{escape(name)}</text><rect x="190" y="{y}" width="{w:.1f}" height="29" rx="3" fill="{color}"/><text x="{200+w:.1f}" y="{y+21}" font-size="16">{shown}</text>')
    parts.append(f'<text x="30" y="{height-48}" font-size="13" fill="#64748b">{escape(source)}</text><text x="30" y="{height-23}" font-size="13" font-weight="bold" fill="#087e62">Analysis and visualization: KSA Software Research Observatory</text></g></svg>')
    (root / "images").mkdir(exist_ok=True)
    (root / "images" / filename).write_text("".join(parts), encoding="utf-8")
chart("ai-related-graduates.csv","year","graduates","AI-related graduates in Saudi Arabia","Annual counts | 2019–2023 | broader computing disciplines included","Source: SDAIA, State of AI in Saudi Arabia (2024), pp. 40–42","ai-related-graduates.svg")
chart("gcc-ict-graduates.csv","economy","share","ICT share of tertiary graduates in the GCC","2024 | approximate values read from source figure | Kuwait unavailable","Source: World Bank, Gulf Economic Update (Dec 2025), Figure 57","gcc-ict-graduates.svg",True)
