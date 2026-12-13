"""Extract 2026 UN WPP medium July population from official downloads. Python 3.

Usage: python analysis/extract_population.py MEDIUM.csv.gz UPDATE.zip
Download URLs and SHA-256 values are recorded in data/source/un-population-provenance.json.
"""
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

root=Path(__file__).resolve().parents[1]
base,update=map(Path,sys.argv[1:])
fields=['ISO2_code','ISO3_code','Location','Time','Variant','TPopulation1July']
with gzip.open(base,'rt',encoding='utf-8-sig') as f:
    rows={r['ISO2_code']:{k:r[k] for k in fields} for r in csv.DictReader(f) if r['Time']=='2026' and r['ISO2_code'] and r['Variant']=='Medium'}
with zipfile.ZipFile(update) as z:
    with io.TextIOWrapper(z.open('WPP2024_Demographic_Indicators_Medium_Update.csv'),encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            if r['Time']=='2026' and r['ISO2_code'] and r['Variant']=='Medium':
                rows[r['ISO2_code']]={k:r[k] for k in fields}
p=root/'data/source/un-wpp2024-population-2026.csv'
with p.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows[c] for c in sorted(rows))
meta={'publisher':'United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition.','retrieved':'2026-12-13','license':'CC BY 3.0 IGO','population_unit':'thousands of persons','reference_date':'2026-07-01','scenario':'Medium projection','filter':'Time=2026; nonempty ISO2_code; Medium; original columns selected; Togo interim correction applied','sources':[{'url':'https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz','sha256':hashlib.sha256(base.read_bytes()).hexdigest()},{'url':'https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/WPP2024_CSV_files_update.zip','sha256':hashlib.sha256(update.read_bytes()).hexdigest()}],'snapshot_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
(root/'data/source/un-population-provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(f'Extracted {len(rows)} UN economy populations')
