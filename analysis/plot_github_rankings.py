"""Render Saudi global/Arab ranks and all-Arab density with absolute totals. Python 3."""
import csv
from html import escape
from pathlib import Path
from fractions import Fraction
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data'/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def t(x,y,label,size=15,**attrs):
    a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
    return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(label))}</text>'
def start(title,subtitle,height,width=1100):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',t(30,36,title,24,font_weight='bold'),t(30,63,subtitle,14)]
def finish(parts,height,name,note):
    notes=[note] if isinstance(note,str) else note
    parts += [t(30,height-66-22*(len(notes)-1-i),line,13) for i,line in enumerate(notes)]
    parts += [t(30,height-42,'Sources: GitHub Innovation Graph; UN WPP2024, 2026 medium population projection',13),t(30,height-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>']
    (root/'charts'/name).write_text(''.join(parts),encoding='utf-8')
rows=read('github-arab-growth-2023-2026.csv')
sa=next(r for r in rows if r['iso2_code']=='SA')
p=start('Saudi Arabia: global and Arab GitHub rankings','Q2 2026 developer counts | UN projected population at 1 July 2026',400)
p += [t(30,112,'Measure',15,font_weight='bold'),t(390,112,'Saudi Arabia',15,font_weight='bold'),t(670,112,'Global rank',15,font_weight='bold'),t(900,112,'Arab rank',15,font_weight='bold'),'<path d="M30 130 H1070" stroke="#dce4e8"/>',t(30,175,'Absolute developers',19),t(390,175,f"{int(sa['developers_2026']):,}",25,font_weight='bold',fill='#087e62'),t(670,175,f"#{sa['global_absolute_rank_2026']} / 231",21),t(900,175,f"#{sa['arab_absolute_rank_2026']} / 22",21),t(30,240,'Developers per 1,000 residents',19),t(390,240,f"{float(sa['developers_per_1000_2026']):.1f}",25,font_weight='bold',fill='#087e62'),t(670,240,f"#{sa['global_density_rank_2026']} / 229",21),t(900,240,f"#{sa['arab_density_rank_2026']} / 22",21),t(30,292,'Global comparison includes countries and territories; Arab comparison covers all 22 League members.',14)]
finish(p,400,'saudi-github-rankings.svg','Density ranks exclude Åland and Antarctica (no matched population). EU aggregate excluded.')
rows.sort(key=lambda r:Fraction(r['developers_2026'])/Fraction(r['population_2026']),reverse=True)
h=274+len(rows)*48
plot_bottom=145+(len(rows)-1)*48+32
p=start('GitHub developers: density and absolute totals across Arab countries','Q2 2026 | all 22 Arab League members | sorted by unrounded developers per 1,000 residents',h,1400)
p += [t(30,92,'Arab density rank / country',14,font_weight='bold'),t(300,92,'Developers per 1,000 residents',14,font_weight='bold'),t(840,92,'Absolute developers',14,font_weight='bold')]
for tick in range(0,71,10):
    x=300+tick/70*400
    p += [f'<path d="M{x} 127 V{plot_bottom}" stroke="#e2e8f0"/>',t(x,119,tick,12,text_anchor='middle')]
for tick in range(0,2000001,500000):
    x=840+tick/2000000*380
    p += [f'<path d="M{x} 127 V{plot_bottom}" stroke="#e2e8f0"/>',t(x,119,f'{tick/1000000:g}m',12,text_anchor='middle')]
for i,r in enumerate(rows):
    y=145+i*48;value=float(r['developers_per_1000_2026']);w=value/70*400
    total=int(r['developers_2026']);total_width=total/2000000*380
    color='#087e62' if r['iso2_code']=='SA' else '#527c9c'
    p += [t(30,y+17,f"#{r['arab_density_rank_2026']} {r['economy']}",16,font_weight='bold' if r['iso2_code']=='SA' else 'normal'),t(30,y+35,f"Global density #{r['global_density_rank_2026']} / 229",12),f'<rect x="300" y="{y}" width="{w:.2f}" height="28" fill="{color}"/>',t(310+w,y+21,f'{value:.1f}',16,font_weight='bold'),f'<rect x="840" y="{y}" width="{total_width:.2f}" height="28" fill="{color}"/>',t(850+total_width,y+21,f'{total:,} developers',13)]
finish(p,h,'github-arab-density.svg',['Separate zero-based scales: density at left, developer totals at right. UN projected resident population, 1 July 2026.', 'Interpretation hypothesis: expatriate talent may contribute to UAE/Bahrain density; its contribution is not measured here.', 'GitHub location is not nationality. Citizen/expatriate developer shares are unknown; see the linked report for context.'])
