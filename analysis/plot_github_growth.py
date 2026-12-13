"""Render same-quarter count and growth comparisons from committed CSVs. Python 3."""
import csv
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1]
def read(name):
    with (root / 'data' / name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))
def text(x, y, label, size=15, **attrs):
    properties = ' '.join(f'{k.replace("_", "-")}="{v}"' for k,v in attrs.items())
    return f'<text x="{x}" y="{y}" font-size="{size}" {properties}>{escape(str(label))}</text>'
def start(title, subtitle, height):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}" role="img"><title>{escape(title)}</title><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">', text(30,36,title,24,font_weight='bold'),text(30,63,subtitle,14)]
def finish(parts, height, filename, note):
    parts += [text(30,height-65,note,13),text(30,height-42,'Sources: GitHub Innovation Graph; UN WPP2024, 2026 medium population projection',13),text(30,height-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>']
    (root/'charts'/filename).write_text(''.join(parts),encoding='utf-8')
rows=read('github-top20-2026q2.csv')
height=190+len(rows)*53
parts=start('GitHub developers: Q2 2023 and Q2 2026','Top 20 economies by Q2 2026 count, plus Saudi Arabia | public-activity measure',height)
parts += [text(270,92,'2023: open bars',13),text(445,92,'2026: solid bars',13),text(905,92,'2023 → 2026 | growth',13)]
maxval=40000000
for tick in range(0,40000001,10000000):
    x=270+tick/maxval*600
    parts += [f'<path d="M{x} 112 V{height-90}" stroke="#e2e8f0"/>',text(x,110,f'{tick/1e6:g}m',12,text_anchor='middle')]
for i,r in enumerate(rows):
    y=123+i*53
    a,b=int(r['developers_2023']),int(r['accounts'])
    color='#087e62' if r['iso2_code']=='SA' else '#527c9c'
    label=f"#{r['global_economy_rank']} {r['economy']}"
    parts += [text(30,y+23,label,15,font_weight='bold' if r['iso2_code']=='SA' else 'normal'),f'<rect x="270" y="{y}" width="{a/maxval*600:.2f}" height="12" fill="white" stroke="{color}"/><rect x="270" y="{y+17}" width="{b/maxval*600:.2f}" height="12" fill="{color}"/>',text(900,y+12,f'{a:,} → {b:,}',12),text(900,y+30,f"+{float(r['growth_pct']):.1f}%",13,font_weight='bold'),text(900,y+46,f"{float(r['developers_per_1000_2026']):.1f} developers / 1,000 residents",11)]
finish(parts,height,'github-top20-growth.svg','Growth = (Q2 2026 / Q2 2023 − 1) × 100. EU aggregate excluded; territories retained.')
rows=read('github-arab-growth-2023-2026.csv')
# Saudi Arabia plus the five largest other Arab League economies by 2026 count.
peers=[r for r in rows if r['iso2_code']!='SA'][:5]
rows=sorted(peers+[next(r for r in rows if r['iso2_code']=='SA')],key=lambda r:float(r['growth_pct']),reverse=True)
height=200+len(rows)*65
parts=start('GitHub developer growth: Saudi Arabia and Arab peers','Q2 2023 → Q2 2026 | Saudi Arabia + five largest other Arab League economies by 2026 count',height)
for tick in range(0,201,50):
    x=220+tick/200*540
    parts += [f'<path d="M{x} 115 V{height-90}" stroke="#e2e8f0"/>',text(x,105,f'{tick}%',13,text_anchor='middle')]
for i,r in enumerate(rows):
    y=130+i*65;g=float(r['growth_pct']);w=g/200*540
    color='#087e62' if r['iso2_code']=='SA' else '#527c9c'
    parts += [text(30,y+20,r['economy'],16,font_weight='bold' if r['iso2_code']=='SA' else 'normal'),f'<rect x="220" y="{y}" width="{w:.2f}" height="29" fill="{color}"/>',text(230+w,y+21,f'+{g:.1f}%',16,font_weight='bold'),text(825,y+13,f"{int(r['developers_2023']):,} → {int(r['developers_2026']):,}",13),text(825,y+33,f"+{int(r['absolute_growth']):,} accounts",13),text(825,y+52,f"{float(r['developers_per_1000_2026']):.1f} developers / 1,000 residents",12)]
finish(parts,height,'github-arab-growth.svg','Cumulative growth over three years, not annual growth. Counts reflect GitHub public-activity coverage.')
