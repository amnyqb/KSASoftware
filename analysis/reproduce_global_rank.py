"""Fetch official source and reproduce ranks and selected CSV tables. Python 3."""
import csv, io, urllib.request
from pathlib import Path
url="https://raw.githubusercontent.com/github/innovationgraph/main/data/developers.csv"
with urllib.request.urlopen(url) as r:
    rows=list(csv.DictReader(io.StringIO(r.read().decode())))
root=Path(__file__).resolve().parents[1]
for year in range(2023,2027):
    subset=sorted((r for r in rows if int(r["year"])==year and int(r["quarter"])==2 and r["iso2_code"]!="EU"),key=lambda r:int(r["developers"]),reverse=True)
    sa=next((i,r) for i,r in enumerate(subset,1) if r["iso2_code"]=="SA")
    print(year,sa[0],sa[1]["developers"])
    if year==2026:
        for i,r in enumerate(subset,1):
            if i<=20 or r["iso2_code"]=="SA": print(i,r["iso2_code"],r["developers"])
