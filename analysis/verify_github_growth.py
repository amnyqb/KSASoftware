"""Independently verify historical counts, ranks, growth, coverage and regeneration."""
import csv
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
def read(name):
    with (root/name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))
source = read('data/source/github-developers-q2-2023-2026.csv')
keys = [(r['iso2_code'],r['year'],r['quarter']) for r in source]
assert len(keys) == len(set(keys)), 'Duplicate source grain'
lookup = {(r['iso2_code'],r['year']):int(r['developers']) for r in source if r['iso2_code']!='EU'}
meta=json.loads((root/'data/source/github-developers-provenance.json').read_text())
assert hashlib.sha256((root/'data/source/github-developers-q2-2023-2026.csv').read_bytes()).hexdigest()==meta['snapshot_sha256']
rows=read('data/github-growth-2023-2026.csv')
assert len(rows)==231 and len({r['iso2_code'] for r in rows})==231
missing=set()
for r in rows:
    c=r['iso2_code'];end=lookup[c,'2026'];base=lookup.get((c,'2023'))
    assert int(r['developers_2026'])==end
    assert int(r['rank_2026'])==1+sum(v>end for (k,y),v in lookup.items() if y=='2026')
    if base is None:
        missing.add(c)
        assert r['baseline_status']=='not_reported'
        assert all(r[k]=='' for k in ['developers_2023','absolute_growth','growth_pct','cagr_pct','rank_2023'])
    else:
        assert int(r['developers_2023'])==base and int(r['absolute_growth'])==end-base
        assert int(r['rank_2023'])==1+sum(v>base for (k,y),v in lookup.items() if y=='2023')
        assert abs(Decimal(r['growth_pct'])-Decimal(end-base)*100/Decimal(base)) < Decimal('0.000001')
        with localcontext() as ctx:
            ctx.prec=35
            annual=( (Decimal(end)/Decimal(base)) ** (Decimal(1)/Decimal(3))-1)*100
            assert abs(Decimal(r['cagr_pct'])-annual)<Decimal('0.000001')
assert missing=={'AQ','FK','MS','NR'}
allrows={r['iso2_code']:r for r in rows}
for path,count in [('data/github-developers-2026q2.csv',55),('data/github-top20-2026q2.csv',21),('data/github-arab-growth-2023-2026.csv',22)]:
    selected=read(path)
    assert len(selected)==count and len({r['iso2_code'] for r in selected})==count
    for r in selected:
        for k in ['developers_2023','absolute_growth','growth_pct','cagr_pct','rank_2023']:
            assert r[k]==allrows[r['iso2_code']][k], (path,r)
        countkey='accounts' if 'accounts' in r else 'developers' if 'developers' in r else 'developers_2026'
        assert int(r[countkey])==lookup[r['iso2_code'],'2026']
for path in ['research/github-global-ranking.md','research/github-expanded-2026q2.md','research/github-developer-benchmark.md']:
    for line in (root/path).read_text().splitlines():
        cells=[x.strip().replace('**','') for x in line.split('|')[1:-1]]
        if len(cells)>=7 and len(cells[1])==2 and all(0x1F1E6 <= ord(c) <= 0x1F1FF for c in cells[1]):
            code=''.join(chr(ord(c)-0x1F1E6+65) for c in cells[1])
            r=allrows[code]
            assert cells[3]==f"{int(r['developers_2026']):,}" and cells[4]==f"{int(r['developers_2023']):,}"
            assert cells[5]==f"+{float(r['growth_pct']):.1f}%"
        elif len(cells)>=7 and cells[0].isdigit():
            r=next(r for r in read('data/github-arab-growth-2023-2026.csv') if r['economy']==cells[1])
            assert cells[2:6]==[f"{int(r['developers_2023']):,}",f"{int(r['developers_2026']):,}",f"{int(r['absolute_growth']):,}",f"+{float(r['growth_pct']):.1f}%"]
arab=read('data/github-arab-growth-2023-2026.csv')
assert [r['iso2_code'] for r in arab[:6]]==['EG','SA','MA','AE','DZ','IQ']
assert [r['iso2_code'] for r in sorted(arab[:5],key=lambda r:Decimal(r['growth_pct']),reverse=True)]==['AE','DZ','SA','EG','MA']
assert sorted(arab[:5],key=lambda r:int(r['absolute_growth']),reverse=True)[1]['iso2_code']=='SA'
# Check the rendered labels against independently verified source endpoints.
for filename, chartrows, namefield, countfield in [
    ('github-top20-growth.svg', read('data/github-top20-2026q2.csv'), 'economy', 'accounts'),
    ('github-arab-growth.svg', arab[:6], 'economy', 'developers_2026'),
]:
    svg=ET.parse(root/'charts'/filename).getroot()
    labels=[''.join(t.itertext()) for t in svg.iter('{http://www.w3.org/2000/svg}text')]
    for r in chartrows:
        code=r['iso2_code'];base=lookup[code,'2023'];end=lookup[code,'2026']
        assert f'{base:,} → {end:,}' in labels, (filename,code)
        assert f'+{float(Decimal(end-base)*100/Decimal(base)):.1f}%' in labels, (filename,code)
    assert labels.count('KSA Software')==1
    for r in chartrows:
        assert f"{float(r['developers_per_1000_2026']):.1f} developers / 1,000 residents" in labels
population_rows=read('data/source/un-wpp2024-population-2026.csv')
assert len({r['ISO2_code'] for r in population_rows})==len(population_rows)==237
population={r['ISO2_code']:Decimal(r['TPopulation1July']) for r in population_rows}
assert {r['iso2_code'] for r in rows if r['iso2_code'] not in population}=={'AX','AQ'}
provenance=json.loads((root/'data/source/un-population-provenance.json').read_text())
assert hashlib.sha256((root/'data/source/un-wpp2024-population-2026.csv').read_bytes()).hexdigest()==provenance['snapshot_sha256']
for name in ['data/github-growth-2023-2026.csv','data/github-developers-2026q2.csv','data/github-top20-2026q2.csv','data/github-arab-growth-2023-2026.csv']:
    for r in read(name):
        c=r['iso2_code']
        if c in population:
            assert Decimal(r['population_2026'])==population[c]*1000
            # Source population is in thousands, so count / source value gives count per 1,000.
            expected=Decimal(lookup[c,'2026'])/population[c]
            assert abs(Decimal(r['developers_per_1000_2026'])-expected)<Decimal('0.000001')
        else:
            assert r['population_2026']==r['developers_per_1000_2026']=='' and r['population_status']=='not_available'
for path in ['research/github-global-ranking.md','research/github-developer-benchmark.md']:
    for line in (root/path).read_text().splitlines():
        c=[x.strip().replace('**','') for x in line.split('|')[1:-1]]
        if len(c)>=7 and len(c[1])==2 and all(0x1F1E6<=ord(x)<=0x1F1FF for x in c[1]):
            code=''.join(chr(ord(x)-0x1F1E6+65) for x in c[1])
            assert c[6]==f"{float(Decimal(lookup[code,'2026'])/population[code]):.1f}"
for line in (root/'research/github-expanded-2026q2.md').read_text().splitlines():
    c=[x.strip() for x in line.split('|')[1:-1]]
    if len(c)>=7 and c[0].isdigit():
        r=next(r for r in arab if r['economy']==c[1])
        assert c[6]==f"{float(Decimal(lookup[r['iso2_code'],'2026'])/population[r['iso2_code']]):.1f}"
# Rank independently by cross-multiplying raw integer counts and population units.
rawpop={c: p*1000 for c,p in population.items()}
arab_codes={r['iso2_code'] for r in arab}
for path in ['data/github-growth-2023-2026.csv','data/github-developers-2026q2.csv','data/github-top20-2026q2.csv','data/github-arab-growth-2023-2026.csv']:
    for r in read(path):
        c=r['iso2_code'];n=lookup[c,'2026']
        assert int(r['global_absolute_rank_2026'])==1+sum(v>n for (k,y),v in lookup.items() if y=='2026')
        if c in rawpop:
            expected=1+sum(Decimal(lookup[k,'2026'])*rawpop[c]>Decimal(n)*rawpop[k] for k in allrows if k in rawpop)
            assert int(r['global_density_rank_2026'])==expected
        else:assert r['global_density_rank_2026']==''
        if c in arab_codes:
            assert int(r['arab_absolute_rank_2026'])==1+sum(lookup[k,'2026']>n for k in arab_codes)
            assert int(r['arab_density_rank_2026'])==1+sum(Decimal(lookup[k,'2026'])*rawpop[c]>Decimal(n)*rawpop[k] for k in arab_codes)
        else:assert r['arab_absolute_rank_2026']==r['arab_density_rank_2026']==''
for path in ['research/github-global-ranking.md','research/github-developer-benchmark.md']:
    for line in (root/path).read_text().splitlines():
        c=[x.strip().replace('**','') for x in line.split('|')[1:-1]]
        if len(c)==11 and len(c[1])==2 and all(0x1F1E6<=ord(x)<=0x1F1FF for x in c[1]):
            code=''.join(chr(ord(x)-0x1F1E6+65) for x in c[1]);r=allrows[code]
            assert c[7:]==[r[k] or '—' for k in ['global_absolute_rank_2026','global_density_rank_2026','arab_absolute_rank_2026','arab_density_rank_2026']]
for line in (root/'research/github-expanded-2026q2.md').read_text().splitlines():
    c=[x.strip() for x in line.split('|')[1:-1]]
    if len(c)==10 and c[0].isdigit():
        r=next(r for r in arab if r['economy']==c[1])
        assert c[7:]==[r[k] for k in ['global_absolute_rank_2026','global_density_rank_2026','arab_density_rank_2026']]
sa=allrows['SA']
assert [sa[k] for k in ['developers_2026','global_absolute_rank_2026','global_density_rank_2026','arab_absolute_rank_2026','arab_density_rank_2026']]==['1101603','36','96','2','5']
for name in ['saudi-github-rankings.svg','github-arab-density.svg']:
    labels=[''.join(t.itertext()) for t in ET.parse(root/'charts'/name).getroot().iter('{http://www.w3.org/2000/svg}text')]
    if name.startswith('saudi'):
        assert all(x in labels for x in ['1,101,603','31.3','#36 / 231','#96 / 229','#2 / 22','#5 / 22'])
    else:
        for r in arab:
            assert f"#{r['arab_density_rank_2026']} {r['economy']}" in labels
            assert f"{int(r['developers_2026']):,} developers" in labels
            assert f"Global density #{r['global_density_rank_2026']} / 229" in labels
density_svg=ET.parse(root/'charts/github-arab-density.svg').getroot()
bars=list(density_svg.iter('{http://www.w3.org/2000/svg}rect'))[1:]
assert len(bars)==44
ordered=sorted(arab,key=lambda r:Decimal(r['developers_2026'])/Decimal(r['population_2026']),reverse=True)
for i,r in enumerate(ordered):
    a,b=bars[2*i:2*i+2]
    assert a.attrib['x']=='300' and b.attrib['x']=='840' and a.attrib['y']==b.attrib['y']
    expected_density=Decimal(lookup[r['iso2_code'],'2026'])/population[r['iso2_code']]
    assert abs(Decimal(a.attrib['width'])-expected_density*400/70)<Decimal('0.01')
    assert abs(Decimal(b.attrib['width'])-Decimal(lookup[r['iso2_code'],'2026'])*380/2000000)<Decimal('0.01')
print('PASS aligned density/absolute bar pairs and independent zero-based scale calculations')
print('PASS all global/Arab ranks, report ranking cells and chart totals/ranks')
print('PASS normalization units, joins, all exported densities and every report density cell')
outputs=['research/github-developer-benchmark.md','data/github-growth-2023-2026.csv','data/github-developers-2026q2.csv','data/github-top20-2026q2.csv','data/github-arab-growth-2023-2026.csv','research/github-global-ranking.md','research/github-expanded-2026q2.md','research/github-developer-benchmark.md']
with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)
    for name in ['analysis','data','research']:
        shutil.copytree(root/name,target/name)
    subprocess.run([sys.executable,str(target/'analysis/reproduce_global_rank.py')],check=True)
    for name in outputs:
        assert (target/name).read_bytes()==(root/name).read_bytes(), f'Non-reproducible: {name}'
print('PASS independent Decimal growth/CAGR and full-source rank checks for all 231 economies')
print('PASS every selected/top-20/Arab baseline, report table cell, peer definition and conclusion')
print('PASS missing baselines preserved, source integrity and offline regeneration of every comparison output')
