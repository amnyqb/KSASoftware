"""Reproduce economic scale scenarios and broad services trade from source-linked inputs."""
import csv
from decimal import Decimal
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with (root/'data/software-economic-indicators.csv').open(encoding='utf-8') as f:inputs={r['metric_id']:r for r in csv.DictReader(f)}
def text(x,y,value,size=15,**attrs):
    a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items())
    return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(value))}</text>'
def start(title,subtitle,height):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" role="img"><title>{escape(title)}</title><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',text(30,36,title,24,font_weight='bold'),text(30,64,subtitle,14)]
def end(parts,height,name,source,note):
    parts += [text(30,height-66,note,13),text(30,height-42,source,13),text(30,height-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>']
    (root/'charts'/name).write_text(''.join(parts),encoding='utf-8')
gdp=Decimal(inputs['nominal_gdp']['value'])
scenarios=[]
for pp in ['0.1','0.5','1.0']:
    scenarios.append(dict(assumed_gdp_percentage_points=pp,required_additional_gva_sar_bn=f'{gdp*Decimal(pp)/100:.3f}',baseline_gdp_sar_bn=str(gdp),baseline_year='2024',status='Illustrative scale assumption; not a forecast',source_ids='GASTAT_GDP'))
with (root/'data/software-gdp-scenarios.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(scenarios[0]),lineterminator='\n');w.writeheader();w.writerows(scenarios)
p=start('Illustrative scale of additional software value added','Assumed GDP increments | fixed 2024 nominal GDP base of SAR 4,703bn | not a forecast',420)
for i,r in enumerate(scenarios):
    y=115+i*70;v=Decimal(r['required_additional_gva_sar_bn']);w=float(v)/50*620
    p += [text(30,y+23,f"+{r['assumed_gdp_percentage_points']} GDP percentage points",16),f'<rect x="320" y="{y}" width="{w:.2f}" height="32" fill="#087e62"/>',text(330+w,y+24,f'SAR {v:.3f}bn',16,font_weight='bold')]
end(p,420,'software-gdp-scale.svg','Source: GASTAT Annual National Accounts 2024; GDP increments are illustrative model assumptions','Required additional domestic value added, not revenue. Future GDP and achievable market size are not forecast here.')
# Preserve the exact quarterly scope and broad category in chart-ready data.
trade=[dict(direction=direction,value_sar_bn=inputs[key]['value'],period='Q3 2025',category='Communications computer and information services',source_ids='GASTAT_TRADE') for direction,key in [('Exports','services_exports'),('Imports','services_imports')]]
with (root/'data/software-related-services-trade.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(trade[0]),lineterminator='\n');w.writeheader();w.writerows(trade)
p=start('Saudi communications, computer and information services trade','Q3 2025 | a broader category than software | telecommunications are included',350)
for i,r in enumerate(trade):
    y=108+i*65;v=Decimal(r['value_sar_bn']);w=float(v)/4*660
    p += [text(30,y+23,r['direction'],17),f'<rect x="190" y="{y}" width="{w:.2f}" height="32" fill="{["#087e62","#527c9c"][i]}"/>',text(200+w,y+24,f'SAR {v:.3f}bn',17,font_weight='bold')]
balance=Decimal(trade[0]['value_sar_bn'])-Decimal(trade[1]['value_sar_bn'])
p.append(text(30,250,f'Exports minus imports: SAR {balance:.3f}bn (one quarter)',16))
end(p,350,'software-related-services-trade.svg','Source: GASTAT International Trade in Services, Q3 2025, figures 3–4','Not pure software exports; not an annual series. Telecom is 51.4% of this category’s exports.')
