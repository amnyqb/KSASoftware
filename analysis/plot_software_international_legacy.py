"""Reproduce two separately scoped international comparisons from pinned public data. Python 3 stdlib."""
import csv
import json
from decimal import Decimal
from html import escape
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/source/software-international'
PEERS = {'SAU':'Saudi Arabia','IND':'India','IRL':'Ireland','ISR':'Israel','GBR':'United Kingdom','USA':'United States','EST':'Estonia','ARE':'United Arab Emirates'}
def wdi(file):
    payload = json.loads((SOURCE/file).read_text(), parse_float=Decimal)
    assert payload[0]['pages'] == 1
    return {(r['countryiso3code'], r['date']): Decimal(str(r['value'])) for r in payload[1] if r['value'] is not None}
def write(name, rows):
    with (ROOT/'data'/name).open('w', newline='', encoding='utf-8') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n');w.writeheader();w.writerows(rows)
pop=wdi('wb-SP.POP.TOTL.json');gdp=wdi('wb-NY.GDP.MKTP.CD.json');exports=wdi('wb-ict-exports-2024.json')
def observation(code,year,value,scope,source):
    return dict(iso3=code,country=PEERS[code],year=year,scope=scope,value_current_usd=str(value),gdp_current_usd=str(gdp[code,year]),population=str(pop[code,year]),percent_of_gdp=f'{value/gdp[code,year]*100:.6f}',usd_per_resident=f'{value/pop[code,year]:.6f}',source_ids=source)
trade=[observation(c,'2024',exports[c,'2024'],'ICT service exports (BoP); includes telecom and information services','WDI_ICT_EXPORTS;WDI_GDP;WDI_POP') for c in PEERS]
va=json.loads((SOURCE/'wb-it-value-added-2020.json').read_text())
values={r[2]:Decimal(r[5])*1000000 for r in va['rows']}
production=[observation(c,'2020',values[n],'IT services value added; historical World Bank ICTD estimate','WB_IT_VA;WDI_GDP;WDI_POP') for c,n in PEERS.items() if n in values]
write('software-international-exports-2024.csv',trade)
write('software-international-value-added-2020.csv',production)
def text(x,y,s,size=15,**attrs):
    a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
    return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(s))}</text>'
def chart(rows,title,subtitle,max_total,max_share,name,notes,source):
    rows=sorted(rows,key=lambda r:Decimal(r['value_current_usd']),reverse=True)
    h=265+len(rows)*54
    p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{h}" viewBox="0 0 1400 {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle+". Two zero-based bar panels show absolute US dollar billions and percent of GDP. "+" ".join(notes))}</desc><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',text(30,38,title,25,font_weight='bold'),text(30,68,subtitle,15),text(300,104,'Total · current US$ billion',17,font_weight='bold'),text(850,104,'Relative to GDP · %',17,font_weight='bold')]
    for origin,maximum,suffix in [(300,max_total,'bn'),(850,max_share,'%')]:
        for frac in [0,.5,1]:
            x=origin+frac*400
            p += [f'<line x1="{x}" y1="130" x2="{x}" y2="{132+len(rows)*54}" stroke="#e2e8ec"/>',text(x,124,f'{frac*maximum:g}{suffix}',12,text_anchor='middle')]
    for i,r in enumerate(rows):
        y=148+i*54;total=Decimal(r['value_current_usd'])/1000000000;share=Decimal(r['percent_of_gdp']);color='#087e62' if r['iso3']=='SAU' else '#527c9c'
        p += [text(30,y+22,r['country'],17,font_weight='bold' if r['iso3']=='SAU' else 'normal')]
        for x,value,maximum,label in [(300,total,max_total,f'${total:,.3f}bn'),(850,share,max_share,f'{share:.3f}%')]:
            width=float(value)/maximum*400
            p += [f'<rect x="{x}" y="{y}" width="{width:.3f}" height="30" fill="{color}"/>',text(x+width+9,y+22,label,15,font_weight='bold' if r['iso3']=='SAU' else 'normal')]
    base=155+len(rows)*54
    for i,n in enumerate(notes):p.append(text(30,base+i*23,n,13))
    p += [text(30,h-42,source,13),text(30,h-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>']
    (ROOT/'images'/name).write_text(''.join(p),encoding='utf-8')
chart(trade,'ICT service exports · 2024','Broader software-related trade: telecommunications, computer and information services | selected peers; not a global ranking',320,55,'software-international-ict-exports-2024-legacy.svg',[
    'Exports/GDP measures export intensity; it is not the sector’s contribution to GDP. Domestic and foreign inputs are included in exports.',
    'Not software-only: telecom and information services are included. Cross-border exports exclude sales by foreign affiliates abroad.',
    'Ireland’s multinational production and intellectual-property structures affect interpretation; these are resident-economy flows.'
], 'Sources: World Bank WDI BX.GSR.CCIS.CD (IMF balance of payments) and NY.GDP.MKTP.CD; snapshot 13 Dec 2026')
chart(production,'IT-services value added · 2020 historical comparison','Software-related production including IT services | common year for seven selected economies; not current software-only GDP',700,8,'software-international-value-added-2020-legacy.svg',[
    'Value added excludes purchased intermediate inputs. This historical IT-services measure is distinct from turnover and ICT-market size.',
    'GDP shares are derived using WDI 2020 GDP (2026 vintage); the World Bank IT-sector estimates were published in 2024.',
    'Definitions and revisions vary across national inputs; ratios are indicative. UAE is absent from this source and is not assigned zero.'
], 'Sources: World Bank Digital Progress and Trends Report 2023 / ICTD official interactive chart; WDI 2020 GDP')
print('PASS rebuilt international exports/value-added CSVs and two separately scoped charts')
