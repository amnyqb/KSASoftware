"""Current scoped benchmarks: WTO computer services and OECD 2023 analytical IT value added. Stdlib only."""
import csv,json
from decimal import Decimal as D
from html import escape
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=R/'data/source/software-refresh'
(R/'images').mkdir(exist_ok=True)
PEERS={'SAU':'Saudi Arabia','IND':'India','IRL':'Ireland','ISR':'Israel','GBR':'United Kingdom','USA':'United States','EST':'Estonia','ARE':'United Arab Emirates'}
def read(n):return json.loads((S/n).read_text(),parse_float=D)
def wdi(n):return {(x['countryiso3code'],x['date']):D(str(x['value'])) for x in read(n)[1] if x['value'] is not None}
gdp=wdi('wdi-gdp-2023-2025.json');pop=wdi('wdi-pop-2023-2025.json')
def write(n,rows):
 with (R/'data'/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
trade=read('wto-services-selected-2023-2025.json');lookup={(x['ReporterISO3A'],x['Year'],x['ProductCode']):x for x in trade}
exports=[]
for year in ['2024','2025']:
 for code,name in PEERS.items():
  x=lookup[code,year,'SI2'];v=D(x['Value'])*1000000;k=code,year
  assert x['IndicatorCode']=='ITS_CS_AX6' and x['UnitCode']=='USM' and x['ProductClassificationCode']=='BOP6'
  exports.append(dict(iso3=code,country=name,year=year,scope='EBOPS 2010 SI2 Computer services; telecom and information excluded',value_current_usd=str(v),source_flag=x['ValueFlag'] or 'No estimate flag',gdp_current_usd=str(gdp[k]) if k in gdp else '',population=str(pop[k]),percent_of_gdp=f'{v/gdp[k]*100:.6f}' if k in gdp else '',usd_per_resident=f'{v/pop[k]:.6f}',denominator_status='Matched year' if k in gdp else 'GDP not available; population matched',source_ids='WTO_COMPUTER;WDI_GDP;WDI_POP'))
write('software-computer-exports-2024-2025.csv',exports)
va=read('oecd-amne-it-2023.json');reference={x['REF_AREA']:D(x['OBS_VALUE'])*D(10)**int(x['UNIT_MULT']) for x in read('oecd-tiva-it-2022.json')}
production=[]
for code,name in PEERS.items():
 rr={x['own']:x for x in va if x['cou']==code};assert set(rr)=={'D','F'}
 v=sum(D(x['GVA'])*1000000 for x in rr.values());foreign=D(rr['F']['GVA'])*1000000;k=code,'2023'
 production.append(dict(iso3=code,country=name,year='2023',scope='ISIC Rev4 J62T63 programming consultancy and information services',value_current_usd=str(v),domestic_owned_gva_current_usd=str(D(rr['D']['GVA'])*1000000),foreign_owned_gva_current_usd=str(foreign),foreign_owned_share_percent=f'{foreign/v*100:.6f}',domestic_source_flag=rr['D']['flag_gva'],foreign_source_flag=rr['F']['flag_gva'],estimate_status='2023 projected ICIO / analytical AMNE 2026 release',gdp_current_usd=str(gdp[k]),population=str(pop[k]),percent_of_gdp=f'{v/gdp[k]*100:.6f}',usd_per_resident=f'{v/pop[k]:.6f}',reference_2022_tiva_value_added_usd=str(reference[code]),source_ids='OECD_AMNE;OECD_AMNE_METHOD;OECD_TIVA;WDI_GDP;WDI_POP'))
write('software-it-value-added-2023.csv',production)
components=[]
for year in ['2023','2024','2025']:
 for category in ['SI','SI1','SI2','SI3']:
  x=lookup['SAU',year,category];components.append(dict(iso3='SAU',year=year,category_code=category,category=x['Product'],value_usd_million=x['Value'],source_flag=x['ValueFlag'] or 'No estimate flag',source_ids='WTO_COMPUTER'))
write('saudi-services-export-components.csv',components)
def text(x,y,s,size=15,**attrs):
 a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items());return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(s))}</text>'
def start(title,sub,h):return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{h}" viewBox="0 0 1400 {h}" role="img"><title>{escape(title)}</title><desc>{escape(sub)}</desc><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',text(30,38,title,25,font_weight='bold'),text(30,68,sub,15)]
def finish(p,h,name,notes,source):
 for i,s in enumerate(notes):p.append(text(30,h-112+i*23,s,13))
 p += [text(30,h-42,source,13),text(30,h-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>'];(R/'images'/name).write_text(''.join(p))
def paired(rows,title,sub,name,right_field,right_title,max_total,max_right,right_suffix,notes,source):
 rows=sorted(rows,key=lambda x:D(x['value_current_usd']),reverse=True);h=275+54*len(rows);p=start(title,sub,h)
 p += [text(300,104,'Total · current US$ billion',17,font_weight='bold'),text(850,104,right_title,17,font_weight='bold')]
 for origin,maximum,suffix in [(300,max_total,'bn'),(850,max_right,right_suffix)]:
  for f in [0,.5,1]:
   x=origin+f*400;p += [f'<line x1="{x}" y1="130" x2="{x}" y2="{135+len(rows)*54}" stroke="#e2e8ec"/>',text(x,124,f'{f*maximum:,.0f}{suffix}',12,text_anchor='middle')]
 for i,r in enumerate(rows):
  y=148+54*i;v=D(r['value_current_usd'])/D(10**9);q=D(r[right_field]);color='#087e62' if r['iso3']=='SAU' else '#527c9c';flag=' *' if r.get('source_flag')=='Estimate' else ''
  p.append(text(30,y+22,r['country']+flag,17,font_weight='bold' if r['iso3']=='SAU' else 'normal'))
  for x,value,m,label in [(300,v,max_total,f'${v:,.3f}bn'),(850,q,max_right,f'${q:,.1f}' if right_field=='usd_per_resident' else f'{q:.3f}%')]:
   w=float(value)/m*400;p += [f'<rect x="{x}" y="{y}" width="{w:.3f}" height="30" fill="{color}"/>',text(x+w+9,y+22,label,15,font_weight='bold' if r['iso3']=='SAU' else 'normal')]
 finish(p,h,name,notes,source)
paired([r for r in exports if r['year']=='2025'],'Computer-services exports · 2025','EBOPS 2010 SI2 | computer services only; telecom and information services excluded | eight selected peers','software-international-exports.svg','usd_per_resident','Normalized · US$ per resident',360,65000,'',[
 '* WTO estimate flag. Unstarred observations have no estimate flag in this release; all figures remain subject to revision.',
 'Computer services include software and related IT services, not SaaS alone. Cross-border receipts exclude affiliate sales abroad.',
 'GDP ratios are in the data/table; UAE 2025 GDP is missing. Nominal USD and all-resident population; no ownership inference.'
], 'Sources: WTO annual services dataset, ITS_CS_AX6 / SI2; World Bank WDI population 2025; retrieved 13 Dec 2026')
paired(production,'Programming and information-services value added · 2023','OECD analytical AMNE 2026 release | ISIC J62T63; telecom excluded | 2023 is model-based, using projected ICIO tables','software-international-value-added.svg','percent_of_gdp','Indicative value added / GDP · %',1000,10,'%',[
 'Analytical estimates, not a current software-only GDP release. 2023 projections and national-source harmonization may be revised.',
 'Total = domestic-owned + foreign-owned resident firms. The sector includes information services; it excludes software publishing J58.',
 'Same-year WDI GDP denominator; 2022 TiVA reference values and ownership/estimation flags are retained in the CSV.'
], 'Sources: OECD Analytical AMNE 2026 (GVA, D + F, J62T63, 2023), readme and WDI GDP; retrieved 13 Dec 2026')
p=start('Saudi exports: computer services separated from telecom','Calendar years | current US$ million | each category shown separately; categories sum to the broad SI aggregate',540)
for j,(code,label,color) in enumerate([('SI1','Telecom','#527c9c'),('SI2','Computer services','#087e62'),('SI3','Information','#a47b3e')]):
 x=300+j*350;p.append(text(x,108,label,18,font_weight='bold'))
 for i,year in enumerate(['2023','2024','2025']):
  value=D(lookup['SAU',year,code]['Value']);y=150+i*75;w=float(value)/1400*230
  if j==0:p.append(text(30,y+24,year,18))
  p += [f'<rect x="{x}" y="{y}" width="{w:.3f}" height="32" fill="{color}"/>',text(x+w+8,y+24,f'${value:,.0f}m',16)]
finish(p,540,'saudi-computer-telecom-exports.svg',[
 '2025 computer services: $730m; telecom: $1,290m; information: $489m. Broad total: $2,509m.',
 'Computer services grew 12.0% from 2024 to 2025; they represent 29.1% of the broad 2025 total.',
 'These are service-export receipts, not software-sector value added, company revenue or exports of ICT goods.'
], 'Source: WTO annual services dataset, Saudi Arabia, ITS_CS_AX6, SI/SI1/SI2/SI3; no estimate flags on these rows')
print('PASS regenerated newer computer-services and analytical value-added datasets and 3 charts')
