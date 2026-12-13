"""Audit selected primary facts, sector boundaries, dated valuation evidence and all startup chart values."""
import csv,json,re,shutil,subprocess,sys,tempfile
from decimal import Decimal as D
from pathlib import Path
import xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/n).open() as f:return list(csv.DictReader(f))
f=json.loads((R/'data/source/startup-evidence.json').read_text());assert len(f['source_pdf_sha256'])==64
expected=[(2021,613,162),(2022,1061,167),(2023,1368,160),(2024,701,177),(2025,1720,257)]
assert [(x['year'],x['funding_usd_million'],x['deals']) for x in f['annual']]==expected
assert f['industry'][1]==dict(industry='Enterprise Software',deals=40,reported_yoy_percent=111)
assert f['concentration']['mega_funding_usd_million']+f['concentration']['nonmega_funding_usd_million']==1720
assert sum(f['concentration']['top_five_funding_usd_million'])==697
assert f['ma_2025']==10 and f['vc_backed_ipo_2025']==1
for name,key in [('saudi-vc-activity-2021-2025.csv','annual'),('regional-vc-2025.csv','regional'),('saudi-vc-sector-deals-2025.csv','industry')]:
 rows=read('data/'+name);assert len(rows)==len(f[key])
 for a,b in zip(rows,f[key]):assert all(a[k]==str(v) for k,v in b.items())
company=read('data/saudi-software-company-watchlist.csv');assert len(company)==7 and len({x['company'] for x in company})==7
lookup={x['source_id'] for x in read('data/research-sources.csv')}
for x in company:assert all(k in lookup for k in x['source_ids'].split(';')) and x['software_scope'] and x['saudi_connection']
c={x['company']:x for x in company};assert c['Tabby']['valuation_usd_billion']=='6.5' and 'approvals' in c['Tabby']['valuation_evidence']
assert c['Tamara']['valuation_usd_billion']=='1.0' and c['Tamara']['valuation_event_date']=='2023-12-18'
assert all(c[n]['valuation_usd_billion']=='' for n in ['Ninja','Foodics','Unifonic','Salla','Lucidya'])
assert 'Reported unicorn' in c['Ninja']['valuation_evidence'] and 'Program membership' in c['Unifonic']['valuation_evidence']
page=(R/'research/software-startups-and-unicorns.md').read_text()
for n in c:assert f'| {n} |' in page
for value,denom,expected_text in [(D(40),D(257),'15.6'),(D(697),D(1720),'40.5'),(D(571),D(1720),'33.2')]:assert f'{value/denom*100:.1f}'==expected_text and expected_text in page
assert round((D(1720)/701-1)*100,1)==D('145.4') and round((D(257)/177-1)*100,1)==D('45.2')
ns='{http://www.w3.org/2000/svg}'
for chart,key in [('saudi-startup-activity.svg','annual'),('regional-startup-activity.svg','regional')]:
 svg=E.parse(R/'images'/chart).getroot();bars=list(svg.iter(ns+'rect'))[1:];txt=[''.join(x.itertext()) for x in svg.iter(ns+'text')];assert len(bars)==len(f[key])*2
 for i,x in enumerate(f[key]):
  for j,(v,m,s) in enumerate([(x['funding_usd_million'],1800,f"${x['funding_usd_million']:,}m"),(x['deals'],300,str(x['deals']))]):
   assert abs(D(bars[i*2+j].attrib['width'])-D(v)/m*400)<=D('.00051') and s in txt
svg=E.parse(R/'images/saudi-startup-sectors.svg').getroot();bars=list(svg.iter(ns+'rect'))[1:];assert len(bars)==5
for x,b in zip(f['industry'],bars):assert abs(D(b.attrib['width'])-D(x['deals'])/60*650)<=D('.00051')
for name in ['software-startups-and-unicorns.md','software-ecosystems.md']:
 p=R/'research'/name;s=p.read_text();assert s.count('https://')>=7
 for target in re.findall(r'\]\(([^)]+)\)',s):
  if not target.startswith(('http:','https:','#')):assert (p.parent/target.split('#')[0]).exists(),target
 assert 'not' in s and '2026' in s
outputs=['images/saudi-startup-activity.svg','images/regional-startup-activity.svg','images/saudi-startup-sectors.svg']
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);shutil.copytree(R/'data',t/'data');(t/'images').mkdir();(t/'analysis').mkdir();shutil.copyfile(R/'analysis/plot_startup_activity.py',t/'analysis/plot_startup_activity.py')
 subprocess.run([sys.executable,str(t/'analysis/plot_startup_activity.py')],check=True)
 for p in outputs:assert (R/p).read_bytes()==(t/p).read_bytes(),p
print('PASS SVC source facts/CSV parity, revision boundary, arithmetic, 7 company evidence categories, source references, chart scales and isolated regeneration')
