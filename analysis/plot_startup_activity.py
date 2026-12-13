"""Render selected VC activity from the pinned SVC/MAGNiTT full-year 2025 facts. Stdlib only."""
import csv,json
from pathlib import Path
from html import escape
R=Path(__file__).resolve().parents[1]
(R/'images').mkdir(exist_ok=True)
facts=json.loads((R/'data/source/startup-evidence.json').read_text())
def text(x,y,s,size=16,**attrs):
 a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items());return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(s))}</text>'
def start(title,sub,h):return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{h}" viewBox="0 0 1400 {h}" role="img"><title>{escape(title)}</title><desc>{escape(sub)}</desc><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',text(30,38,title,25,font_weight='bold'),text(30,68,sub,15)]
def finish(p,h,n,notes,pages):
 for i,s in enumerate(notes):p.append(text(30,h-112+i*23,s,13))
 p += [text(30,h-42,f'Source: SVC / MAGNiTT FY2025 Saudi Arabia Venture Capital Report, pages {pages}; retrieved 13 Dec 2026',13),text(30,h-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>'];(R/'images'/n).write_text(''.join(p))
def paired(rows,title,sub,name,pages):
 h=265+len(rows)*62;p=start(title,sub,h);p += [text(300,105,'VC funding · US$ million',18,font_weight='bold'),text(850,105,'Number of transactions',18,font_weight='bold')]
 for x,m in [(300,1800),(850,300)]:
  for frac in [0,.5,1]:
   at=x+frac*400;p += [f'<line x1="{at}" y1="132" x2="{at}" y2="{138+len(rows)*62}" stroke="#e2e8ec"/>',text(at,125,f'{m*frac:,.0f}',12,text_anchor='middle')]
 for i,r in enumerate(rows):
  y=150+i*62;label=r.get('country',str(r.get('year','')));color='#087e62' if label in ['Saudi Arabia','2025'] else '#527c9c';p.append(text(30,y+23,label,18))
  for x,v,m,s in [(300,r['funding_usd_million'],1800,f"${r['funding_usd_million']:,}m"),(850,r['deals'],300,str(r['deals']))]:
   w=v/m*400;p += [f'<rect x="{x}" y="{y}" width="{w:.3f}" height="32" fill="{color}"/>',text(x+w+8,y+23,s,16)]
 finish(p,h,name,['All-sector venture activity, not software-only investment or the number of startups founded.', 'One full-year provider/vintage; funding is capital raised, not company valuation, revenue, exports or GDP.', 'Debt facilities, IPO proceeds and secondary transactions must not be added without reconciling provider coverage.'],pages)
paired(facts['annual'],'Saudi venture activity · 2021–2025','Funding and deal count shown separately | a pipeline indicator, not a software-output measure','saudi-startup-activity.svg','9')
paired(facts['regional'],'Regional venture comparison · 2025','Three selected markets in one provider’s full-year report | all sectors; country totals, not city ecosystems','regional-startup-activity.svg','11–12')
rows=facts['industry'];h=590;p=start('Saudi venture transactions by sector · 2025','Five leading source categories | Enterprise Software is separate from FinTech, IT Solutions and commerce',h)
for i,r in enumerate(rows):
 y=135+i*60;v=r['deals'];w=v/60*650;color='#087e62' if r['industry']=='Enterprise Software' else '#527c9c'
 p += [text(30,y+25,r['industry'],18),f'<rect x="310" y="{y}" width="{w:.3f}" height="34" fill="{color}"/>',text(320+w,y+25,f"{v} deals",18,font_weight='bold'),text(1120,y+25,f"{r['reported_yoy_percent']:+d}% YoY",16)]
finish(p,h,'saudi-startup-sectors.svg',['Enterprise Software: 40 / 257 total deals = 15.6%; source reports +111% YoY. Categories follow MAGNiTT’s taxonomy.', 'IT Solutions has another 20 deals; it is not automatically added to software or treated as software-product funding.', 'These are funding transactions, not unique companies, startup births or an estimate of sector GDP.'],'15')
print('PASS rendered 3 source-scoped startup activity charts')
