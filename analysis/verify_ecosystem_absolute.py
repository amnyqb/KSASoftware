"""Audit absolute totals, provider filters, matched denominators, report/chart parity and regeneration."""
import csv,json,hashlib,re,shutil,subprocess,sys,tempfile
from decimal import Decimal as D
from pathlib import Path
import xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];S=R/'data/source/ecosystem-absolute'
def js(p):return json.loads(p.read_text(),parse_float=D)
def csvrows(p):return list(csv.DictReader(p.open()))
m=js(S/'manifest.json');assert m['retrieved']=='2026-12-14'
assert {x['file'] for x in m['files']}=={x.name for x in S.glob('*.json') if x.name!='manifest.json'}
for f in m['files']:
 assert hashlib.sha256((S/f['file']).read_bytes()).hexdigest()==f['sha256'],f['file']
 assert f['url'].startswith('https://') and f['retrieved']=='2026-12-14'
assert len(m['un_population_upstream_sha256'])==64
expected={'SAU':(3,586,1497,128),'USA':(1021,91760,283518,7122),'GBR':(73,17513,26079,3011),'IND':(86,8772,13222,1529),'IRL':(10,1523,1027,168),'EST':(2,649,222,75),'ISR':(28,4200,6776,335),'ARE':(7,1108,3062,153)}
raw=js(S/'wipo-unicorn-numeric-records.json');assert len(raw)==1230 and {x['ISO3'] for x in raw}==set(expected)
assert len({(x['ISO3'],x['RANK']) for x in raw})==len(raw)
assert all(x['GIIYR']=='2026' and D(x['VALUE'].replace(',','.'))>=D('0.99999998') for x in raw)
near=[x for x in raw if D(x['VALUE'].replace(',','.'))<1];assert len(near)==4 and all(x['ISO3']=='USA' for x in near)
audit=js(S/'wipo-saudi-uae-attribution-audit.json');assert len(audit)==10
assert {x['FIRM'] for x in audit if x['ISO3']=='SAU'}=={'Ninja','Tamara','GI WaaS'}
tabby=[x for x in audit if x['FIRM']=='Tabby'];assert len(tabby)==1 and tabby[0]['ISO3']=='ARE' and D(tabby[0]['VALUE'].replace(',','.'))==D('3.3')
assert {(x['ISO3'],x['RANK'],x['VALUE']) for x in audit}=={(x['ISO3'],x['RANK'],x['VALUE']) for x in raw if x['ISO3'] in {'SAU','ARE'}}
bands={x['iso3']:x for x in js(S/'dealroom-funded-company-bands.json')};pop={x['ISO3_code']:x for x in js(S/'un-population-2026-jan-july.json')}
assert set(pop)==set(bands)==set(expected)
assert all(x['Time']=='2026' and x['Variant']=='Medium' for x in pop.values())
def wdi(n):return {(x['countryiso3code'],x['date']):D(str(x['value'])) for x in js(R/'data/source/software-refresh'/n)[1] if x['value'] is not None}
p25=wdi('wdi-pop-2023-2025.json');g25=wdi('wdi-gdp-2023-2025.json');old={x['iso3']:x for x in csvrows(R/'data/software-ecosystem-benchmarks-2026.csv')}
rows=csvrows(R/'data/ecosystem-absolute-and-normalized.csv');assert len(rows)==8 and {x['iso3'] for x in rows}==set(expected)
page=(R/'research/software-ecosystem-benchmarks.md').read_text();ids={x['source_id'] for x in csvrows(R/'data/research-sources.csv')}
for r in rows:
 c=r['iso3'];u,n,v,rounds=expected[c];b=bands[c];ur=[x for x in raw if x['ISO3']==c]
 assert len(ur)==u and sorted(int(x['RANK']) for x in ur)==list(range(1,u+1))
 assert int(r['wipo_listed_unicorn_count'])==u
 val=sum(D(x['VALUE'].replace(',','.')) for x in ur);assert D(r['unicorn_valuation_usd_bn'])==val
 if c in {'SAU','ARE'}:assert val=={'SAU':D('3.5'),'ARE':D('11.70')}[c]
 assert r['unicorn_snapshot']=='January 2026' and r['startup_snapshot']==b['snapshot']=='2026-12-14'
 assert r['wipo_unicorn_valuation_percent_gdp']==old[c]['private_unicorn_valuation_percent_gdp']
 assert b['geography_basis']=='Companies founded or headquartered in the country'
 for stage,field in [('startup','tracked_startup_100k_15m_count'),('breakout','tracked_breakout_15m_100m_count'),('scaleup','tracked_scaleup_100m_plus_count')]:
  assert int(r[field])==b[stage+'_count']
  subtotal=sum(int(re.match(r'([\d,]+)',s.strip()).group(1).replace(',','')) for s in b[stage+'_substages'].split('·'))
  assert subtotal==b[stage+'_count']
 assert sum(b[x+'_count'] for x in ['startup','breakout','scaleup'])==n==int(r['tracked_funded_company_count'])
 assert b['excluded_or_bucket'][1]=='Unicorns and/or $100M+ revenue' and len(b['source_html_sha256'])==64
 f=js(S/f'dealroom-funding-{c}-2025.json');meta=f['meta']
 assert meta['source']=='nextgen-aggregate' and meta['startYear']==meta['endYear']==2025
 assert meta['minAmount']==0 and meta['roundType']=='all' and meta['groupBy']=='year' and meta['region']=='Global'
 assert meta['verifiedOnly'] is True and meta['vcDefinition']=='tech' and meta['aggregateCapped'] is False and meta['location']==b['location_id']
 assert sum(x['amount'] for x in f['rounds'])==meta['totalRaised']==v==D(r['vc_funding_usd_million'])
 assert sum(x['syntheticCount'] for x in f['rounds'])==meta['totalCount']==rounds==int(r['vc_source_round_count'])
 assert all(x['synthetic'] is True and x['year']==2025 for x in f['rounds'])
 for sourcefield,outfield,num,norm in [('TPopulation1Jan','unicorn_population_2026_jan_persons',u,'unicorns_per_million_jan2026'),('TPopulation1July','startup_population_2026_july_persons',n,'funded_companies_per_million_2026')]:
  denominator=D(pop[c][sourcefield])*1000;assert D(r[outfield])==denominator and r[norm]==f'{D(num)*1000000/denominator:.6f}'
 assert D(r['vc_population_2025_persons'])==p25[c,'2025'] and r['vc_year']=='2025'
 assert r['vc_funding_usd_per_resident_2025']==f'{D(v)*1000000/p25[c,"2025"]:.6f}'
 if c=='ARE':assert r['vc_gdp_2025_usd']==r['vc_funding_percent_gdp_2025']=='' and (c,'2025') not in g25
 else:assert D(r['vc_gdp_2025_usd'])==g25[c,'2025'] and r['vc_funding_percent_gdp_2025']==f'{D(v)*100000000/g25[c,"2025"]:.6f}'
 assert all(s in ids for s in r['source_ids'].split(';'))
 line=f"| {r['country']} | {u:,} | {D(r['unicorns_per_million_jan2026']):.3f} | {n:,} | {D(r['funded_companies_per_million_2026']):.3f} | {D(v)/1000:.3f} | {D(r['vc_funding_usd_per_resident_2025']):.2f} |"
 assert line in page,line
for phrase in ['3 to 4','7 to 6','US$1.497bn','US$1.720bn','founded OR headquartered','not software-only','1 January 2026','1 July 2026','2025 WDI population','not inferred','may lag']:
 assert phrase in page,phrase
ns='{http://www.w3.org/2000/svg}';charts=[('ecosystem-unicorn-counts','wipo_listed_unicorn_count','unicorns_per_million_jan2026',1100,D('3.5')),('ecosystem-startup-counts','tracked_funded_company_count','funded_companies_per_million_2026',100000,550),('ecosystem-vc-funding-totals','vc_funding_usd_million','vc_funding_usd_per_resident_2025',300000,900)]
for name,lft,rgt,lmax,rmax in charts:
 svg=E.parse(R/'images'/f'{name}.svg').getroot();bars=list(svg.iter(ns+'rect'))[1:];texts=[''.join(t.itertext()) for t in svg.iter(ns+'text')];assert len(bars)==16 and texts.count('KSA Software')==1
 for i,r in enumerate(sorted(rows,key=lambda x:D(x[lft]),reverse=True)):
  assert r['country'] in texts
  for j,(field,maxval) in enumerate([(lft,lmax),(rgt,rmax)]):
   b=bars[i*2+j];val=D(r[field]);assert b.attrib['x']==str([300,850][j]) and abs(D(b.attrib['width'])-val/D(maxval)*400)<=D('.00051')
   label=f'{val:,.0f}' if j==0 else f'{val:,.3f}'
   if 'funding' in name:label=f'${val/1000:,.3f}bn' if j==0 else f'${val:,.2f}'
   assert label in texts,label
   assert b.attrib['fill']==('#087e62' if r['iso3']=='SAU' else '#527c9c')
for target in re.findall(r'\]\(([^)]+)\)',page):
 if not target.startswith(('http:','https:','#')):assert (R/'research'/target.split('#')[0]).exists(),target
outputs=['data/ecosystem-absolute-and-normalized.csv']+[f'images/{x[0]}.svg' for x in charts]
with tempfile.TemporaryDirectory() as td:
 t=Path(td);shutil.copytree(R/'data',t/'data');(t/'analysis').mkdir();shutil.copyfile(R/'analysis/plot_ecosystem_absolute.py',t/'analysis/plot_ecosystem_absolute.py');subprocess.run([sys.executable,str(t/'analysis/plot_ecosystem_absolute.py')],check=True)
 for p in outputs:assert (R/p).read_bytes()==(t/p).read_bytes(),p
print('PASS eight-country absolute totals, 1230 roster entries, attribution audit, funding filters/units/round counts, population joins, missing GDP, report and paired chart parity; deterministic regeneration')
print('LIMIT: provider coverage and country assignments retained; no independent valuation audit or all-startup census')
