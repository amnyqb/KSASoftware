"""Reproduce GitHub comparisons offline from the pinned Q2 source snapshot. Python 3."""
import csv
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
ARAB_CODES = set('DZ BH KM DJ EG IQ JO KW LB LY MR MA OM PS QA SA SO SD SY TN AE YE'.split())
NAMES = dict(EG='Egypt', SA='Saudi Arabia', MA='Morocco', AE='United Arab Emirates', DZ='Algeria', IQ='Iraq', TN='Tunisia', JO='Jordan', LB='Lebanon', YE='Yemen', KW='Kuwait', PS='Palestine', QA='Qatar', OM='Oman', LY='Libya', SO='Somalia', SY='Syria', BH='Bahrain', SD='Sudan', MR='Mauritania', DJ='Djibouti', KM='Comoros')
def read(path):
    with (root / path).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))
def write(path, fields, rows):
    with (root / path).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        w.writerows({key: row[key] for key in fields} for row in rows)
source = read('data/source/github-developers-q2-2023-2026.csv')
series = {}
for year in range(2023, 2027):
    rows = [r for r in source if int(r['year']) == year and int(r['quarter']) == 2 and r['iso2_code'] != 'EU']
    assert len(rows) == len({r['iso2_code'] for r in rows}), 'Duplicate economy-period'
    series[year] = {r['iso2_code']: (int(r['developers']), 1 + sum(int(other['developers']) > int(r['developers']) for other in rows)) for r in sorted(rows, key=lambda r: int(r['developers']), reverse=True)}
fields = ['iso2_code', 'developers_2023', 'developers_2026', 'absolute_growth', 'growth_pct', 'cagr_pct', 'rank_2023', 'rank_2026', 'baseline_status']
comparison = {}
for code, (end, rank) in series[2026].items():
    base, oldrank = series[2023].get(code, (None, None))
    comparison[code] = dict(zip(fields, [code, base if base is not None else '', end, end-base if base is not None else '', f'{(end/base-1)*100:.6f}' if base else '', f'{((end/base)**(1/3)-1)*100:.6f}' if base else '', oldrank or '', rank, 'reported' if base is not None else 'not_reported']))
write('data/github-growth-2023-2026.csv', fields, comparison.values())
selected = read('data/github-developers-2026q2.csv')
extras = ['developers_2023', 'absolute_growth', 'growth_pct', 'cagr_pct', 'rank_2023', 'rank_2026']
for row in selected:
    item = comparison[row['iso2_code']]
    assert int(row['developers']) == item['developers_2026']
    row.update({k: item[k] for k in extras})
write('data/github-developers-2026q2.csv', ['iso2_code', 'developers', 'year', 'quarter']+extras, selected)
# Preserve existing names, counts and 2026 rankings while filling every historical column.
p = root / 'research/github-global-ranking.md'
text = p.read_text()
lines = []
for line in text.splitlines():
    cells = [c.strip() for c in line.split('|')[1:-1]]
    if len(cells) >= 7 and len(cells[1]) == 2 and all(0x1F1E6 <= ord(c) <= 0x1F1FF for c in cells[1]):
        code = ''.join(chr(ord(c)-0x1F1E6+65) for c in cells[1])
        item = comparison[code]
        assert int(cells[3].replace('*','').replace(',','')) == item['developers_2026']
        bold = code == 'SA'
        cells[4] = f"{item['developers_2023']:,}"
        cells[5] = f"+{float(item['growth_pct']):.1f}%"
        if bold:
            cells[4:6] = ['**'+v+'**' for v in cells[4:6]]
        line = '| ' + ' | '.join(cells) + ' |'
    lines.append(line)
p.write_text('\n'.join(lines)+'\n')
# Top-20 export includes Saudi Arabia as the focal comparator.
top = read('data/github-top20-2026q2.csv')
name_to_code = {}
for line in text.splitlines():
    c = [v.strip().replace('**','') for v in line.split('|')[1:-1]]
    if len(c) >= 7 and len(c[1]) == 2 and all(0x1F1E6 <= ord(x) <= 0x1F1FF for x in c[1]):
        name_to_code[c[2]] = ''.join(chr(ord(x)-0x1F1E6+65) for x in c[1])
for row in top:
    code = name_to_code[row['economy']]
    row.update(iso2_code=code, **{k: comparison[code][k] for k in extras if k != 'rank_2026'})
write('data/github-top20-2026q2.csv', ['economy','accounts','global_economy_rank','iso2_code']+[k for k in extras if k != 'rank_2026'], top)
arab = sorted((comparison[c] for c in ARAB_CODES), key=lambda r: r['developers_2026'], reverse=True)
write('data/github-arab-growth-2023-2026.csv', ['economy']+fields, [dict(economy=NAMES[r['iso2_code']], **r) for r in arab])
p = root / 'research/github-expanded-2026q2.md'
text = p.read_text()
start = text.index('| Rank')
end = text.index('\n\n', start)
lines = ['| Rank by 2026 count | Economy | Q2 2023 | Q2 2026 | Added accounts | Growth |', '|---:|---|---:|---:|---:|---:|']
for i, r in enumerate(arab, 1):
    lines.append(f"| {i} | {NAMES[r['iso2_code']]} | {r['developers_2023']:,} | {r['developers_2026']:,} | {r['absolute_growth']:,} | +{float(r['growth_pct']):.1f}% |")
p.write_text(text[:start]+'\n'.join(lines)+text[end:])
print(f'Built {len(comparison)} economy comparisons; {sum(r["baseline_status"] == "reported" for r in comparison.values())} reported baselines; all {len(selected)} selected economies complete.')

subprocess.run([sys.executable, str(root / "analysis/normalize_github.py")], check=True)
