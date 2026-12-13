"""Add developers per 1,000 residents using the pinned UN 2026 July projection."""
import csv
from decimal import Decimal
from pathlib import Path

root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))
def write(name,rows):
    with (root/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
pop={r['ISO2_code']:Decimal(r['TPopulation1July'])*1000 for r in read('data/source/un-wpp2024-population-2026.csv')}
for path in ['data/github-growth-2023-2026.csv','data/github-developers-2026q2.csv','data/github-top20-2026q2.csv','data/github-arab-growth-2023-2026.csv']:
    rows=read(path)
    for r in rows:
        p=pop.get(r['iso2_code'])
        n=int(r.get('developers_2026',r.get('developers',r.get('accounts','0'))))
        r.update(population_2026=format(p,'f') if p else '',developers_per_1000_2026=f'{Decimal(n)*1000/p:.6f}' if p else '',population_status='UN WPP2024 medium projection, 1 July 2026' if p else 'not_available')
    write(path,rows)
allrows={r['iso2_code']:r for r in read('data/github-growth-2023-2026.csv')}
# Update every modern country-comparison table, preserving the historical exploratory table.
for path in ['research/github-global-ranking.md','research/github-developer-benchmark.md']:
    p=root/path;lines=[]
    for line in p.read_text().splitlines():
        c=[v.strip() for v in line.split('|')[1:-1]]
        if len(c)==7 and len(c[1])==2 and all(0x1F1E6<=ord(x)<=0x1F1FF for x in c[1]):
            code=''.join(chr(ord(x)-0x1F1E6+65) for x in c[1]);r=allrows[code]
            c[4]=f"{int(r['developers_2023']):,}";c[5]=f"+{float(r['growth_pct']):.1f}%"
            c[6]=f"{float(r['developers_per_1000_2026']):.1f}" if r['developers_per_1000_2026'] else '—'
            if code=='SA':
                c[4:7]=['**'+v+'**' for v in c[4:7]]
            line='| '+' | '.join(c)+' |'
        lines.append(line)
    p.write_text('\n'.join(lines)+'\n')
p=root/'research/github-expanded-2026q2.md';lines=[]
for line in p.read_text().splitlines():
    c=[v.strip() for v in line.split('|')[1:-1]]
    if c and c[0]=='Rank by 2026 count':
        c=c[:6]+['Developers per 1,000 residents (2026)']
        line='| '+' | '.join(c)+' |'
    elif len(c) in (6,7) and c[0].startswith('---'):
        line='|---:|---|---:|---:|---:|---:|---:|'
    elif len(c) in (6,7) and c[0].isdigit():
        r=next(r for r in read('data/github-arab-growth-2023-2026.csv') if r['economy']==c[1])
        c=c[:6]+[f"{float(r['developers_per_1000_2026']):.1f}"]
        line='| '+' | '.join(c)+' |'
    lines.append(line)
p.write_text('\n'.join(lines)+'\n')
print('Normalized all comparison exports and tables against the same UN population vintage')
