"""Verify source coverage, quantitative scope, scenario arithmetic and new chart values."""
import csv
from datetime import date
from decimal import Decimal
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
sources=read('data/research-sources.csv');lookup={r['source_id']:r for r in sources}
assert len(lookup)==len(sources)
for r in sources:
    assert r['url'].startswith('https://') and date.fromisoformat(r['retrieved']).isoformat()==r['retrieved']
    assert r['publisher'] and r['period'] and r['scope']
platforms=read('data/source-code-platforms.csv')
assert len(platforms)==12
for r in platforms:
    assert r['eligibility'] and r['hosting'] and r['support']
    assert all(k in lookup for k in r['source_ids'].split(';'))
page=(root/'research/source-code-sovereignty.md').read_text()
lines=[line for line in page.splitlines() if line.startswith('| ')][1:]
assert len(lines)==12
assert all('https://' in line for line in lines),'A platform row lacks its primary source'
assert 'not been freshly verified' in page and 'not a finding that no such service exists' in page
inputs=read('data/software-economic-indicators.csv');m={r['metric_id']:r for r in inputs}
for r in inputs:
    Decimal(r['value']);assert all(k in lookup for k in r['source_ids'].split(';'))
# Independently checked publication values; this is not a live source freshness claim.
expected={'digital_economy_gdp_share':'16.0','core_digital_gdp_share':'2.7','programming_revenue':'31.1','programming_consultancy_revenue':'53.4','programming_consultancy_compensation':'6.8','ict_market_size':'180','nominal_gdp':'4703','services_exports':'2.418','services_imports':'3.392','telecom_export_share':'51.4','ict_goods_exports':'25.8','india_software_services_exports':'221.4'}
assert {k:r['value'] for k,r in m.items()}==expected
for r in read('data/software-gdp-scenarios.csv'):
    assert Decimal(r['required_additional_gva_sar_bn'])==Decimal(r['assumed_gdp_percentage_points'])*Decimal('47.03')
    assert r['baseline_year']=='2024' and 'not a forecast' in r['status']
trade=read('data/software-related-services-trade.csv')
assert {r['direction']:r['value_sar_bn'] for r in trade}=={'Exports':'2.418','Imports':'3.392'}
assert all(r['period']=='Q3 2025' for r in trade)
assert Decimal(trade[0]['value_sar_bn'])-Decimal(trade[1]['value_sar_bn'])==Decimal('-0.974')
ns='{http://www.w3.org/2000/svg}'
for name,values in [('software-gdp-scale.svg',['SAR 4.703bn','SAR 23.515bn','SAR 47.030bn']),('software-related-services-trade.svg',['SAR 2.418bn','SAR 3.392bn','Exports minus imports: SAR -0.974bn (one quarter)'])]:
    svg=ET.parse(root/'charts'/name).getroot();texts=[''.join(t.itertext()) for t in svg.iter(ns+'text')]
    assert all(v in texts for v in values)
    bars=list(svg.iter(ns+'rect'))[1:]
    expected_widths=[Decimal('4.703')/50*620,Decimal('23.515')/50*620,Decimal('47.030')/50*620] if name.startswith('software-gdp') else [Decimal('2.418')/4*660,Decimal('3.392')/4*660]
    assert all(abs(Decimal(b.attrib['width'])-w)<Decimal('0.01') for b,w in zip(bars,expected_widths))
for name in ['software-economy.md','software-exports.md','software-clusters.md']:
    text=(root/'research'/name).read_text()
    assert text.count('https://')>=3 and '2026' in text
assert 'not a forecast' in (root/'research/software-economy.md').read_text()
assert 'hypotheses' in (root/'research/software-clusters.md').read_text()
expat=(root/'research/github-expanded-2026q2.md').read_text()
assert 'Interpretation hypothesis' in expat and 'do **not** establish whether expatriates account for most developers' in expat
chart_text=(root/'charts/github-arab-density.svg').read_text()
assert 'its contribution is not measured here' in chart_text and 'Citizen/expatriate developer shares are unknown' in chart_text
# Prevent accidental reference rot for repository-local links in the authored pages.
for name in ['software-economy.md','software-exports.md','software-clusters.md','source-code-sovereignty.md','github-expanded-2026q2.md']:
    p=root/'research'/name
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if not target.startswith(('http:','https:','#')):
            assert (p.parent/target.split('#')[0]).exists(),(name,target)
with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)
    for d in ['analysis','data','charts']:shutil.copytree(root/d,target/d)
    subprocess.run([sys.executable,str(target/'analysis/plot_software_economy.py')],check=True)
    for name in ['data/software-gdp-scenarios.csv','data/software-related-services-trade.csv','charts/software-gdp-scale.svg','charts/software-related-services-trade.svg']:
        assert (target/name).read_bytes()==(root/name).read_bytes()
print('PASS sources on all 12 platform rows; source-linked numeric inputs and local links')
print('PASS scope/period labels, non-forecast scenarios, trade arithmetic and chart scales')
print('PASS qualified expatriate interpretation and isolated economic-chart regeneration')
