"""Build eight-country ecosystem comparisons from WIPO GII 2026 raw indicator values. Python 3 stdlib."""
import csv,json
from decimal import Decimal as D
from html import escape
from pathlib import Path
R=Path(__file__).resolve().parents[1];(R/'images').mkdir(exist_ok=True)
raw=json.loads((R/'data/source/ecosystem-benchmarks/wipo-gii-2026-selected.json').read_text())
PEERS={'SAU':'Saudi Arabia','USA':'United States','GBR':'United Kingdom','IND':'India','IRL':'Ireland','EST':'Estonia','ISR':'Israel','ARE':'United Arab Emirates'}
idx={(x['ISO3'],x['NUM']):x for x in raw};rows=[]
fields={'vc_deals_per_bn_ppp_gdp':'IN.4.2.2','late_stage_deals_percent_global_vc':'IN.4.2.3','private_unicorn_valuation_percent_gdp':'OUT.6.2.2','software_spending_percent_gdp':'OUT.6.2.3'}
for code,country in PEERS.items():
 x=dict(iso3=code,country=country,edition='WIPO GII 2026',vc_period='2023–2025 annual average',unicorn_snapshot='January 2026',software_spending_year='2025')
 for field,id in fields.items():x[field]=idx[code,id]['VALUE_SCREEN']
 x['source_ids']='WIPO_GII2026;WIPO_GII2026_DEFS';rows.append(x)
with (R/'data/software-ecosystem-benchmarks-2026.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def text(x,y,s,size=16,**attrs):
 a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items());return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(s))}</text>'
def start(title,sub,h):return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{h}" viewBox="0 0 1400 {h}" role="img"><title>{escape(title)}</title><desc>{escape(sub)}</desc><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',text(30,38,title,25,font_weight='bold'),text(30,68,sub,15)]
def end(p,h,n,notes,source):
 for i,s in enumerate(notes):p.append(text(30,h-112+i*23,s,13))
 p += [text(30,h-42,source,13),text(30,h-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>'];(R/'images'/n).write_text(''.join(p))
def grid(p,origin,width,maxval,yend,suffix,precision=1):
 for f in [0,.5,1]:
  x=origin+width*f;p += [f'<line x1="{x}" y1="135" x2="{x}" y2="{yend}" stroke="#e2e8ec"/>',text(x,126,f'{maxval*f:.{precision}f}{suffix}',12,text_anchor='middle')]
rs=sorted(rows,key=lambda x:D(x['vc_deals_per_bn_ppp_gdp']),reverse=True);h=715;p=start('Venture activity across benchmark countries','WIPO GII 2026 | 2023–2025 annual averages | all sectors, companies headquartered in each economy',h)
p += [text(300,103,'VC deals / bn PPP$ GDP',17,font_weight='bold'),text(850,103,'Late-stage deals / global VC · %',17,font_weight='bold')]
grid(p,300,400,1.6,575,'');grid(p,850,400,12,575,'%')
for i,r in enumerate(rs):
 y=148+54*i;c='#087e62' if r['iso3']=='SAU' else '#527c9c';p.append(text(30,y+22,r['country'],17,font_weight='bold' if r['iso3']=='SAU' else 'normal'))
 for x,v,m,s in [(300,D(r['vc_deals_per_bn_ppp_gdp']),D('1.6'),f"{D(r['vc_deals_per_bn_ppp_gdp']):.4f}"),(850,D(r['late_stage_deals_percent_global_vc']),D('12'),f"{D(r['late_stage_deals_percent_global_vc']):.4f}%")]:
  w=v/m*400;p += [f'<rect x="{x}" y="{y}" width="{w:.3f}" height="30" fill="{c}"/>',text(float(D(x)+w)+9,y+22,s,15)]
end(p,h,'ecosystem-vc-benchmarks.svg',[
 'Left: deal activity normalized by economic size at purchasing power parity. These are funding events, not startup births.',
 'Right: domestic late-stage deals divided by all-stage VC deals worldwide; not the late-stage share within each country.',
 'One common source/window; excludes pure debt. Selected peers, not a global ranking; no software-only inference.'
], 'Sources: WIPO Global Innovation Index 2026, raw indicators 4.2.2 / 4.2.3; PitchBook and IMF; retrieved 13 Dec 2026')
def single(field,title,sub,maxval,name,notes,source,precision):
 rs=sorted(rows,key=lambda x:D(x[field]),reverse=True);p=start(title,sub,715);grid(p,310,850,maxval,575,'%',1)
 for i,r in enumerate(rs):
  y=148+i*54;v=D(r[field]);w=v/D(str(maxval))*850;c='#087e62' if r['iso3']=='SAU' else '#527c9c'
  p += [text(30,y+22,r['country'],17,font_weight='bold' if r['iso3']=='SAU' else 'normal'),f'<rect x="310" y="{y}" width="{w:.3f}" height="30" fill="{c}"/>',text(float(D(310)+w)+10,y+22,f'{v:.{precision}f}%',16)]
 end(p,715,name,notes,source)
single('private_unicorn_valuation_percent_gdp','Private-unicorn valuation relative to GDP','WIPO GII 2026 | January 2026 company snapshot | private companies valued above US$1bn; all sectors',20,'ecosystem-unicorn-benchmarks.svg',[
 'Valuation is a stock of financial value; GDP is annual production. This ratio is not a GDP contribution or an export share.',
 'Published WIPO ratio uses its own IMF denominator; no absolute valuation or company count is back-solved from another GDP source.',
 'This fixed snapshot differs from December 2026 valuations, former unicorns, founder-origin counts and support-program membership.'
], 'Sources: WIPO GII 2026 raw indicator 6.2.2; CB Insights, complementary PitchBook data and IMF; retrieved 13 Dec 2026',3)
single('software_spending_percent_gdp','Purchased software demand relative to GDP · 2025','WIPO GII 2026 | packaged software purchased or leased | estimated spending; internal development excluded',1.4,'ecosystem-software-demand.svg',[
 'Demand measure: purchases may be supplied by foreign vendors. This is not domestic software value added, SaaS revenue or exports.',
 'Includes operating systems, databases, programming tools, utilities and applications; source estimates may use macro/trade models.',
 'All eight observations are 2025; compare separately from 2023–2025 VC averages and the January 2026 unicorn snapshot.'
], 'Sources: WIPO GII 2026 raw indicator 6.2.3; S&P Global Market Intelligence software-spending estimates; retrieved 13 Dec 2026',3)
print('PASS generated 8-country CSV and three separately scoped ecosystem charts')
