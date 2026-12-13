"""Audit international source provenance, same-year joins, calculations, chart/table parity and reproduction."""
import csv
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];source=root/'data/source/software-international'
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
manifest=json.loads((source/'manifest.json').read_text())
assert len(manifest)==4
for m in manifest:
    assert hashlib.sha256((source/m['file']).read_bytes()).hexdigest()==m['sha256'],m['file']
    assert m['url'].startswith(('https://api.worldbank.org/','https://public.flourish.studio/'))
    assert m['retrieved']=='2026-12-13' and 'CC BY' in m['license']

def observations(name):
    payload=json.loads((source/name).read_text(),parse_float=D)
    assert payload[0]['pages']==1 and len(payload[1])==payload[0]['total']
    assert payload[0]['lastupdated']=='2026-11-11'
    keys=[(x['countryiso3code'],x['date']) for x in payload[1]]
    assert len(keys)==len(set(keys))
    return {k:D(str(x['value'])) for k,x in zip(keys,payload[1]) if x['value'] is not None}
exports=observations('wb-ict-exports-2024.json');pop=observations('wb-SP.POP.TOTL.json');gdp=observations('wb-NY.GDP.MKTP.CD.json')
original=json.loads((source/'wb-it-value-added-2020.json').read_text())
assert original['columns'][5]=='IT services value added (mn USD)'
assert len(original['rows'])==7 and all(x[4]=='2020' for x in original['rows'])
va={x[2]:D(x[5])*1000000 for x in original['rows']}
# Independent publication spot-checks and missing-observation contract.
assert va['Saudi Arabia']==D('1731000000') and va['United States']==D('674549000000')
assert 'United Arab Emirates' not in va and exports['SAU','2024']==D('2166288253.6')
assert exports['IRL','2024']==D('304681844435.647')
page=(root/'research/software-international-benchmark-legacy.md').read_text()
lookup={x['source_id'] for x in read(root/'data/research-sources.csv')}
ns='{http://www.w3.org/2000/svg}'
for kind,year,n,chart,max_total,max_share in [('exports','2024',8,'software-international-ict-exports-2024-legacy.svg',320,55),('value-added','2020',7,'software-international-value-added-2020-legacy.svg',700,8)]:
    rows=read(root/f'data/software-international-{kind}-{year}.csv')
    assert len(rows)==n and len({x['iso3'] for x in rows})==n
    assert {x['year'] for x in rows}=={year}
    assert {x['iso3'] for x in rows}==({'SAU','IND','IRL','ISR','GBR','USA','EST','ARE'} if n==8 else {'SAU','IND','IRL','ISR','GBR','USA','EST'})
    for r in rows:
        k=r['iso3'],year;v=D(r['value_current_usd'])
        assert v==(exports[k] if kind=='exports' else va[r['country']])
        assert D(r['gdp_current_usd'])==gdp[k] and D(r['population'])==pop[k]
        assert abs(D(r['percent_of_gdp'])-v/gdp[k]*100)<=D('0.0000005')
        assert abs(D(r['usd_per_resident'])-v/pop[k])<=D('0.0000005')
        assert all(id in lookup for id in r['source_ids'].split(';'))
        expected=f"| {r['country']} | {v/D(10**9):,.3f} | {D(r['percent_of_gdp']):.3f} | {D(r['usd_per_resident']):,.2f} |"
        assert expected in page,expected
    svg=ET.parse(root/'images'/chart).getroot();texts=[''.join(x.itertext()) for x in svg.iter(ns+'text')]
    bars=list(svg.iter(ns+'rect'))[1:]
    assert len(bars)==n*2
    sorted_rows=sorted(rows,key=lambda r:D(r['value_current_usd']),reverse=True)
    for i,r in enumerate(sorted_rows):
        values=[D(r['value_current_usd'])/D(10**9),D(r['percent_of_gdp'])]
        assert f'${values[0]:,.3f}bn' in texts and f'{values[1]:.3f}%' in texts
        for j,(v,m) in enumerate(zip(values,[max_total,max_share])):
            assert abs(D(bars[i*2+j].attrib['width'])-v/D(m)*400)<=D('0.00051')
        if r['iso3']=='SAU': assert all(bars[i*2+j].attrib['fill']=='#087e62' for j in [0,1])
    assert texts.count('KSA Software')==1
    assert any(t.startswith('Sources:') for t in texts)
assert 'export intensity' in page and 'not a global ranking' in page.lower()
assert 'historical' in page and 'UAE is unavailable' in page and '2026 vintage' in (source/'README.md').read_text()
for target in re.findall(r'\]\(([^)]+)\)',page):
    if not target.startswith(('https:','http:','#')):assert (root/'research'/target.split('#')[0]).exists(),target
outputs=['data/software-international-exports-2024.csv','data/software-international-value-added-2020.csv','images/software-international-ict-exports-2024-legacy.svg','images/software-international-value-added-2020-legacy.svg']
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp);shutil.copytree(root/'data',t/'data');(t/'analysis').mkdir();(t/'images').mkdir()
    shutil.copyfile(root/'analysis/plot_software_international_legacy.py',t/'analysis/plot_software_international_legacy.py')
    subprocess.run([sys.executable,str(t/'analysis/plot_software_international_legacy.py')],check=True)
    for p in outputs:assert (t/p).read_bytes()==(root/p).read_bytes(),p
print('PASS 4 source checksums; 8 export / 7 historical value-added observations; same-year joins; all ratios, tables, bars and isolated regeneration')
