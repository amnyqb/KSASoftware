"""Pair absolute startup/unicorn/funding figures with explicit matched-period normalization. Stdlib only."""
import csv,json
from decimal import Decimal as D
from html import escape
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=R/'data/source/ecosystem-absolute';(R/'images').mkdir(exist_ok=True)
def js(n):return json.loads((S/n).read_text(),parse_float=D)
records=js('wipo-unicorn-numeric-records.json');bands=js('dealroom-funded-company-bands.json');population={x['ISO3_code']:x for x in js('un-population-2026-jan-july.json')}
def wdi(n):return {(x['countryiso3code'],x['date']):D(str(x['value'])) for x in json.loads((R/'data/source/software-refresh'/n).read_text(),parse_float=D)[1] if x['value'] is not None}
pop25=wdi('wdi-pop-2023-2025.json');gdp25=wdi('wdi-gdp-2023-2025.json')
with (R/'data/software-ecosystem-benchmarks-2026.csv').open() as f:legacy={x['iso3']:x for x in csv.DictReader(f)}
rows=[]
for x in bands:
 c=x['iso3'];ur=[z for z in records if z['ISO3']==c];u=len(ur);value=sum(D(z['VALUE'].replace(',','.')) for z in ur)
 pjan=D(population[c]['TPopulation1Jan'])*1000;pjuly=D(population[c]['TPopulation1July'])*1000
 funded=x['startup_count']+x['breakout_count']+x['scaleup_count'];f=js(f'dealroom-funding-{c}-2025.json');meta=f['meta'];total=sum(D(str(z['amount'])) for z in f['rounds'])
 assert meta['aggregateCapped'] is False and meta['vcDefinition']=='tech' and meta['verifiedOnly'] is True and meta['minAmount']==0 and meta['startYear']==meta['endYear']==2025 and meta['location']==x['location_id']
 assert total==D(str(meta['totalRaised']))
 k=c,'2025';rows.append(dict(iso3=c,country=x['country'],unicorn_snapshot='January 2026',wipo_listed_unicorn_count=u,unicorn_valuation_usd_bn=str(value),unicorn_population_2026_jan_persons=str(pjan),unicorns_per_million_jan2026=f'{D(u)/pjan*1000000:.6f}',wipo_unicorn_valuation_percent_gdp=legacy[c]['private_unicorn_valuation_percent_gdp'],startup_snapshot='2026-12-14',startup_geography_basis='Founded or headquartered; countries may overlap',tracked_startup_100k_15m_count=x['startup_count'],tracked_breakout_15m_100m_count=x['breakout_count'],tracked_scaleup_100m_plus_count=x['scaleup_count'],tracked_funded_company_count=funded,startup_population_2026_july_persons=str(pjuly),funded_companies_per_million_2026=f'{D(funded)/pjuly*1000000:.6f}',vc_year='2025',vc_filter='Dealroom verified tech; min amount zero; headquarters geography',vc_funding_usd_million=str(total),vc_source_round_count=meta['totalCount'],vc_population_2025_persons=str(pop25[k]),vc_funding_usd_per_resident_2025=f'{total*1000000/pop25[k]:.6f}',vc_gdp_2025_usd=str(gdp25[k]) if k in gdp25 else '',vc_funding_percent_gdp_2025=f'{total*1000000/gdp25[k]*100:.6f}' if k in gdp25 else '',source_ids='WIPO_UNICORN_ROSTER;DEALROOM_FUNDED_STOCK;DEALROOM_VC2025;UN_POP_STOCK2026;WDI_POP;WDI_GDP;WIPO_GII2026'))
with (R/'data/ecosystem-absolute-and-normalized.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def text(x,y,s,size=16,**attrs):
 a=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in attrs.items());return f'<text x="{x}" y="{y}" font-size="{size}" {a}>{escape(str(s))}</text>'
def chart(name,title,subtitle,left_field,right_field,left_title,right_title,left_max,right_max,kind,notes,source):
 rr=sorted(rows,key=lambda x:D(str(x[left_field])),reverse=True);h=735
 p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{h}" viewBox="0 0 1400 {h}" role="img"><title>{escape(title)}</title><desc>{escape(subtitle+". Both panels start at zero; totals and population-normalized values are shown separately.")}</desc><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172b3a">',text(30,38,title,25,font_weight='bold'),text(30,68,subtitle,15),text(300,104,left_title,17,font_weight='bold'),text(850,104,right_title,17,font_weight='bold')]
 for origin,maxval,is_left in [(300,left_max,True),(850,right_max,False)]:
  for frac in [D(0),D('.5'),D(1)]:
   x=D(origin)+frac*400;value=D(str(maxval))*frac;label=f'{value:,.0f}' if is_left else f'{value:,.1f}'
   if kind=='funding' and is_left:label=f'${value/1000:,.0f}bn'
   p += [f'<line x1="{x}" y1="135" x2="{x}" y2="580" stroke="#e2e8ec"/>',text(x,126,label,12,text_anchor='middle')]
 for i,r in enumerate(rr):
  y=148+i*54;color='#087e62' if r['iso3']=='SAU' else '#527c9c';p.append(text(30,y+22,r['country'],17,font_weight='bold' if r['iso3']=='SAU' else 'normal'))
  for j,(x,field,maxval) in enumerate([(300,left_field,left_max),(850,right_field,right_max)]):
   v=D(str(r[field]));w=v/D(str(maxval))*400;label=f'{v:,.0f}' if j==0 else f'{v:,.3f}'
   if kind=='funding':label=f'${v/1000:,.3f}bn' if j==0 else f'${v:,.2f}'
   p += [f'<rect x="{x}" y="{y}" width="{w:.3f}" height="30" fill="{color}"/>',text(float(D(x)+w)+9,y+22,label,15,font_weight='bold' if r['iso3']=='SAU' else 'normal')]
 for i,n in enumerate(notes):p.append(text(30,h-128+i*23,n,13))
 p += [text(30,h-42,source,13),text(30,h-18,'KSA Software',13,font_weight='bold',fill='#087e62'),'</g></svg>'];(R/'images'/name).write_text(''.join(p))
chart('ecosystem-unicorn-counts.svg','Unicorn counts: absolute and population-normalized','WIPO-listed private-unicorn entries | January 2026 source snapshot | all sectors; provider country attribution', 'wipo_listed_unicorn_count','unicorns_per_million_jan2026','Listed unicorn count','Per million residents · Jan 2026',1100,3.5,'count',[
 'Counts are tallied from the underlying roster, not inferred from valuation/GDP. No valuation is independently re-audited here.',
 'WIPO attributes Tabby to UAE. Reassigning that one record to Saudi Arabia changes Saudi/UAE counts from 3/7 to 4/6.',
 'Population: UN WPP2024 medium projection for 1 Jan 2026. A private-company count is distinct from historical unicorn outcomes.'
], 'Sources: WIPO GII 2026 public unicorn roster; UN WPP2024; retrieved 14 Dec 2026')
chart('ecosystem-startup-counts.svg','Tracked funded startup companies: absolute and normalized','Dealroom country profiles | snapshot retrieved 14 Dec 2026 | firms founded OR headquartered in each country', 'tracked_funded_company_count','funded_companies_per_million_2026','Tracked funded companies · count','Per million residents · mid-2026',100000,550,'count',[
 'Total = three provider funding bands: $100K–15M, $15–100M and $100M+ raised; includes breakouts and scaleups.',
 'A database-covered funded-company stock, not all startups, active-only firms or annual births. Country attribution can overlap.',
 'The separate valuation-or-revenue bucket is excluded. Population: UN medium projection, 1 July 2026; no cohort conversion inferred.'
], 'Sources: Dealroom country profile funding bands; UN WPP2024; retrieved 14 Dec 2026')
chart('ecosystem-vc-funding-totals.svg','Total venture funding: absolute and per resident · 2025','Dealroom verified tech-VC definition | full calendar 2025 | headquarters geography; no minimum round-size floor', 'vc_funding_usd_million','vc_funding_usd_per_resident_2025','Funding · current US$ billion','Funding per resident · current US$',300000,900,'funding',[
 'Provider filter: verified rounds, excluding mature and outside-tech firms; all round-size bands, including sub-$1M rounds.',
 'Source totals are rounded to USD million. These are investments in companies, not VC-fund fundraising, revenue or GDP.',
 'All eight use one definition. This coverage differs from SVC/MAGNiTT and WIPO/PitchBook; do not splice their counts or growth rates.'
], 'Sources: Dealroom public annual funding-summary chart data (verified tech); WDI population 2025; retrieved 14 Dec 2026')
print('PASS built absolute and normalized eight-country CSV and three paired charts')
