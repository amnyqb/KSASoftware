"""Independently audit newer definitions, years, source flags, missing denominators and displayed calculations."""
import csv,json,hashlib,re,shutil,subprocess,sys,tempfile
from decimal import Decimal as D
from pathlib import Path
import xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];S=R/'data/source/software-refresh';PEERS={'SAU','IND','IRL','ISR','GBR','USA','EST','ARE'}
def read(n):
 with (R/n).open() as f:return list(csv.DictReader(f))
for m in json.loads((S/'manifest.json').read_text()):
 assert hashlib.sha256((S/m['file']).read_bytes()).hexdigest()==m['sha256'],m['file']
 assert m['retrieved']=='2026-12-13' and m['url'].startswith('https://')
raw=json.loads((S/'wto-services-selected-2023-2025.json').read_text());assert len(raw)==89
keys=[(x['ReporterISO3A'],x['Year'],x['ProductCode']) for x in raw];assert len(keys)==len(set(keys));tr=dict(zip(keys,raw))
for x in raw:assert x['IndicatorCode']=='ITS_CS_AX6' and x['PartnerCode']=='000' and x['ProductClassificationCode']=='BOP6' and x['UnitCode']=='USM'
def wdi(n):
 a=json.loads((S/n).read_text(),parse_float=D);assert a[0]['pages']==1 and a[0]['total']==len(a[1])==24
 return {(x['countryiso3code'],x['date']):D(str(x['value'])) if x['value'] is not None else None for x in a[1]}
gdp=wdi('wdi-gdp-2023-2025.json');pop=wdi('wdi-pop-2023-2025.json')
rows=read('data/software-computer-exports-2024-2025.csv');assert len(rows)==16
page=(R/'research/software-international-benchmark.md').read_text();ns='{http://www.w3.org/2000/svg}'
for year in ['2024','2025']:
 rr=[x for x in rows if x['year']==year];assert {x['iso3'] for x in rr}==PEERS
 for x in rr:
  k=x['iso3'],year;v=D(x['value_current_usd']);src=tr[*k,'SI2'];assert v==D(src['Value'])*1000000
  assert x['source_flag']==(src['ValueFlag'] or 'No estimate flag')
  assert D(x['population'])==pop[k] and abs(D(x['usd_per_resident'])-v/pop[k])<=D('.0000005')
  if gdp[k] is None:assert x['iso3']=='ARE' and year=='2025' and x['gdp_current_usd']==x['percent_of_gdp']==''
  else:assert D(x['gdp_current_usd'])==gdp[k] and abs(D(x['percent_of_gdp'])-v/gdp[k]*100)<=D('.0000005')
  if year=='2025':
   old=next(z for z in rows if z['iso3']==x['iso3'] and z['year']=='2024');s=f"{D(x['percent_of_gdp']):.3f}" if x['percent_of_gdp'] else '—'
   assert f"| {x['country']} | {v/D(10**9):.3f} | {s} | {D(x['usd_per_resident']):,.2f} | {x['source_flag']} | {D(old['value_current_usd'])/D(10**9):.3f} | {D(old['percent_of_gdp']):.3f} |" in page
assert tr['SAU','2025','SI2']['Value']=='730' and tr['SAU','2024','SI2']['Value']=='652'
va=json.loads((S/'oecd-amne-it-2023.json').read_text());ref=json.loads((S/'oecd-tiva-it-2022.json').read_text())
assert len(va)==16 and len(ref)==8
production=read('data/software-it-value-added-2023.csv');assert len(production)==8 and {x['iso3'] for x in production}==PEERS
for x in production:
 rr={z['own']:z for z in va if z['cou']==x['iso3']};assert set(rr)=={'D','F'}
 assert all(z['year']=='2023' and z['isic']=='J62T63' for z in rr.values())
 dv,fv=[D(rr[k]['GVA'])*1000000 for k in ['D','F']];v=dv+fv;k=x['iso3'],'2023'
 assert D(x['value_current_usd'])==v and D(x['domestic_owned_gva_current_usd'])==dv and D(x['foreign_owned_gva_current_usd'])==fv
 assert x['domestic_source_flag']==rr['D']['flag_gva'] and x['foreign_source_flag']==rr['F']['flag_gva']
 assert 'projected' in x['estimate_status']
 for field,expected in [('percent_of_gdp',v/gdp[k]*100),('usd_per_resident',v/pop[k]),('foreign_owned_share_percent',fv/v*100)]:assert abs(D(x[field])-expected)<=D('.0000005')
 z=next(z for z in ref if z['REF_AREA']==x['iso3']);assert z['MEASURE']=='VALU' and z['ACTIVITY']=='J62_63' and z['TIME_PERIOD']=='2022' and z['UNIT_MULT']=='6' and z['UNIT_MEASURE']=='USD'
 assert D(x['reference_2022_tiva_value_added_usd'])==D(z['OBS_VALUE'])*1000000
 assert f"| {x['country']} | {v/D(10**9):.3f} | {D(x['percent_of_gdp']):.3f} | {D(x['usd_per_resident']):,.2f} | {D(x['foreign_owned_share_percent']):.2f} | {D(x['reference_2022_tiva_value_added_usd'])/D(10**9):.3f} |" in page
components=read('data/saudi-services-export-components.csv');assert len(components)==12
for year in ['2023','2024','2025']:
 rr={x['category_code']:D(x['value_usd_million']) for x in components if x['year']==year}
 assert rr['SI']==rr['SI1']+rr['SI2']+rr['SI3']
 for code,value in rr.items():assert value==D(tr['SAU',year,code]['Value'])
assert round((D(730)/652-1)*100,1)==D('12.0') and round(D(730)/2509*100,1)==D('29.1')
for name,rs,field,m0,m1 in [('software-international-exports.svg',[x for x in rows if x['year']=='2025'],'usd_per_resident',360,65000),('software-international-value-added.svg',production,'percent_of_gdp',1000,10)]:
 svg=E.parse(R/'images'/name).getroot();txt=[''.join(x.itertext()) for x in svg.iter(ns+'text')];bars=list(svg.iter(ns+'rect'))[1:];assert len(bars)==16
 for i,x in enumerate(sorted(rs,key=lambda x:D(x['value_current_usd']),reverse=True)):
  v=D(x['value_current_usd'])/D(10**9);q=D(x[field]);assert f'${v:,.3f}bn' in txt
  assert (f'${q:,.1f}' if field=='usd_per_resident' else f'{q:.3f}%') in txt
  flag=' *' if x.get('source_flag')=='Estimate' else '';assert x['country']+flag in txt
  for j,(a,m) in enumerate([(v,m0),(q,m1)]):assert abs(D(bars[i*2+j].attrib['width'])-a/D(m)*400)<=D('.00051')
 assert txt.count('KSA Software')==1
svg=E.parse(R/'images/saudi-computer-telecom-exports.svg').getroot();bars=list(svg.iter(ns+'rect'))[1:];assert len(bars)==9
for j,code in enumerate(['SI1','SI2','SI3']):
 for i,year in enumerate(['2023','2024','2025']):assert abs(D(bars[j*3+i].attrib['width'])-D(tr['SAU',year,code]['Value'])/1400*230)<=D('.00051')
for phrase in ['2023 is the newest validated','projected 2023','HTTP 403','not a global ranking','export intensity']:
 assert phrase in page or phrase in (R/'research/software-startups-and-unicorns.md').read_text(),phrase
for target in re.findall(r'\]\(([^)]+)\)',page):
 if not target.startswith(('http:','https:','#')):assert (R/'research'/target.split('#')[0]).exists(),target
outputs=['data/software-computer-exports-2024-2025.csv','data/software-it-value-added-2023.csv','data/saudi-services-export-components.csv','images/software-international-exports.svg','images/software-international-value-added.svg','images/saudi-computer-telecom-exports.svg']
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);shutil.copytree(R/'data',t/'data');(t/'images').mkdir();(t/'analysis').mkdir();shutil.copyfile(R/'analysis/plot_software_international.py',t/'analysis/plot_software_international.py')
 subprocess.run([sys.executable,str(t/'analysis/plot_software_international.py')],check=True)
 for p in outputs:assert (R/p).read_bytes()==(t/p).read_bytes(),p
print('PASS source hashes, WTO SI2 boundaries/flags, all 16 export observations, 8 OECD totals/ownership splits, missing UAE GDP, same-year ratios, report cells, bar scales and regeneration')
