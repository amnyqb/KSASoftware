"""Check WIPO source fidelity, coverage, periods, report cells, bars and offline reproducibility."""
import csv,json,hashlib,re,shutil,subprocess,sys,tempfile
from decimal import Decimal as D
from pathlib import Path
import xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];S=R/'data/source/ecosystem-benchmarks';m=json.loads((S/'manifest.json').read_text())
assert hashlib.sha256((S/m['extract_file']).read_bytes()).hexdigest()==m['extract_sha256']
assert len(m['upstream_sha256'])==64 and m['source_sheet']=='Data' and m['retrieved']=='2026-12-13'
raw=json.loads((S/m['extract_file']).read_text());assert len(raw)==32
keys=[(x['ISO3'],x['NUM']) for x in raw];assert len(set(keys))==32
idx=dict(zip(keys,raw));ids={'IN.4.2.2','IN.4.2.3','OUT.6.2.2','OUT.6.2.3'};peers={'SAU','USA','GBR','IND','IRL','EST','ISR','ARE'}
assert set(keys)=={(c,i) for c in peers for i in ids}
for x in raw:
 assert x['VALUE_SCREEN'] and x['DATAYR']==('2026' if x['NUM']=='OUT.6.2.2' else '2025')
 assert D(x['VALUE_SCREEN'])>=0 and not x['OUTDATED']
# Independently inspected spreadsheet values, not borrowed normalized index scores.
assert abs(D(idx['SAU','IN.4.2.2']['VALUE_SCREEN'])-D('0.061173921096218602'))<D('1e-16')
assert D(idx['EST','OUT.6.2.2']['VALUE_SCREEN'])==D('19.398071949212301')
assert D(idx['SAU','OUT.6.2.3']['VALUE_SCREEN'])==D('0.308')
assert D(idx['USA','IN.4.2.3']['VALUE_SCREEN'])==D('11.6311343240556')
with (R/'data/software-ecosystem-benchmarks-2026.csv').open() as f:rows=list(csv.DictReader(f))
assert len(rows)==8 and {x['iso3'] for x in rows}==peers
mapping={'vc_deals_per_bn_ppp_gdp':'IN.4.2.2','late_stage_deals_percent_global_vc':'IN.4.2.3','private_unicorn_valuation_percent_gdp':'OUT.6.2.2','software_spending_percent_gdp':'OUT.6.2.3'}
page=(R/'research/software-ecosystem-benchmarks.md').read_text();sources=list(csv.DictReader((R/'data/research-sources.csv').open()));source_ids={x['source_id'] for x in sources}
for x in rows:
 assert x['edition']=='WIPO GII 2026' and x['vc_period']=='2023–2025 annual average' and x['unicorn_snapshot']=='January 2026' and x['software_spending_year']=='2025'
 for field,id in mapping.items():assert x[field]==idx[x['iso3'],id]['VALUE_SCREEN']
 assert all(i in source_ids for i in x['source_ids'].split(';'))
 assert f"| {x['country']} | {D(x['vc_deals_per_bn_ppp_gdp']):.4f} | {D(x['late_stage_deals_percent_global_vc']):.4f} | {D(x['private_unicorn_valuation_percent_gdp']):.3f} | {D(x['software_spending_percent_gdp']):.3f} |" in page
sa=next(x for x in rows if x['iso3']=='SAU')
assert all(D(sa['vc_deals_per_bn_ppp_gdp'])<D(x['vc_deals_per_bn_ppp_gdp']) for x in rows if x['iso3']!='SAU')
assert {x['iso3'] for x in rows if D(x['software_spending_percent_gdp'])<D(sa['software_spending_percent_gdp'])}=={'EST','ISR'}
for phrase in ['2023–2025','January 2026','all-stage VC deals worldwide','not GII 0–100','213','257','software-only','cannot independently']:
 assert phrase in page,phrase
ns='{http://www.w3.org/2000/svg}'
svg=E.parse(R/'images/ecosystem-vc-benchmarks.svg').getroot();bars=list(svg.iter(ns+'rect'))[1:];texts=[''.join(x.itertext()) for x in svg.iter(ns+'text')];assert len(bars)==16
for i,x in enumerate(sorted(rows,key=lambda x:D(x['vc_deals_per_bn_ppp_gdp']),reverse=True)):
 for j,(field,maximum,suffix) in enumerate([('vc_deals_per_bn_ppp_gdp','1.6',''),('late_stage_deals_percent_global_vc','12','%')]):
  v=D(x[field]);b=bars[i*2+j];assert abs(D(b.attrib['width'])-v/D(maximum)*400)<=D('.00051')
  assert f'{v:.4f}{suffix}' in texts and b.attrib['x']==str([300,850][j])
 assert x['country'] in texts
for name,field,maximum in [('ecosystem-unicorn-benchmarks.svg','private_unicorn_valuation_percent_gdp',20),('ecosystem-software-demand.svg','software_spending_percent_gdp',D('1.4'))]:
 svg=E.parse(R/'images'/name).getroot();bars=list(svg.iter(ns+'rect'))[1:];texts=[''.join(x.itertext()) for x in svg.iter(ns+'text')];assert len(bars)==8
 for x,b in zip(sorted(rows,key=lambda x:D(x[field]),reverse=True),bars):
  v=D(x[field]);assert abs(D(b.attrib['width'])-v/D(maximum)*850)<=D('.00051')
  assert x['country'] in texts and f'{v:.3f}%' in texts and b.attrib['x']=='310'
  if x['iso3']=='SAU':assert b.attrib['fill']=='#087e62'
for target in re.findall(r'\]\(([^)]+)\)',page):
 if not target.startswith(('https:','http:','#')):assert (R/'research'/target.split('#')[0]).exists(),target
outputs=['data/software-ecosystem-benchmarks-2026.csv','images/ecosystem-vc-benchmarks.svg','images/ecosystem-unicorn-benchmarks.svg','images/ecosystem-software-demand.svg']
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);shutil.copytree(R/'data',t/'data');(t/'analysis').mkdir();shutil.copyfile(R/'analysis/plot_ecosystem_benchmarks.py',t/'analysis/plot_ecosystem_benchmarks.py')
 subprocess.run([sys.executable,str(t/'analysis/plot_ecosystem_benchmarks.py')],check=True)
 for p in outputs:assert (R/p).read_bytes()==(t/p).read_bytes(),p
print('PASS 32 source cells / 8 countries, raw-value fidelity, dates/denominators, report parity, all bar scales, qualified conclusions and deterministic regeneration')
print('LIMIT: verifies published ratios; proprietary numerators and WIPO denominators are not independently re-estimated')
