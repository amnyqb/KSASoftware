"""Verify complete table coverage, exact displayed cells and deterministic offline output."""
from html.parser import HTMLParser
from pathlib import Path
import shutil
import re
import subprocess
import sys
import tempfile
from build_sortable_tables import collect, plain

root=Path(__file__).resolve().parents[1]
class Tables(HTMLParser):
    def __init__(self):
        super().__init__();self.tables=[];self.table=None;self.row=None;self.cell=None;self.text=[];self.in_section=None;self.scripts=0;self.external=[];self.types=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='section':self.in_section=a.get('id')
        if tag=='table':self.table=[];self.tables.append((self.in_section,self.table));self.types=[]
        if tag=='tr':self.row=[]
        if tag in ('th','td'):self.cell=tag;self.text=[]
        if tag=='th':self.types.append(a['data-type'])
        if tag=='td' and self.types[len(self.row)]=='number' and a['data-sort']:
            assert re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)',a['data-sort']), 'Numeric sort keys must be unformatted numbers'
        if tag=='script':
            self.scripts+=1
            if a.get('src'):self.external.append(a['src'])
        if tag in ('link','img') and a.get('src',a.get('href','')).startswith(('http:','https:')):self.external.append(a.get('src',a.get('href')))
    def handle_data(self,text):
        if self.cell:self.text.append(text)
    def handle_endtag(self,tag):
        if tag in ('th','td'):
            self.row.append(''.join(self.text).strip().removesuffix(' ↕'));self.cell=None
        if tag=='tr' and self.table is not None:self.table.append(self.row)
        if tag=='table':self.table=None
p=Tables();p.feed((root/'docs/tables.html').read_text())
source=collect()
assert len(p.tables)==len(source)+1
assert len(p.tables[0][1])-1==231
for expected,(ident,actual) in zip(source,p.tables[1:]):
    assert ident==expected['id']
    assert actual[0]==[plain(c) for c in expected['headers']]
    assert actual[1:]==[[plain(c) or '—' for c in row] for row in expected['rows']],expected['path']
assert p.scripts==1 and not p.external,'Viewer must work offline without remote scripts/assets'
assert len({t[0] for t in p.tables})==len(p.tables)
with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)
    for folder in ['analysis','data','docs','research']:shutil.copytree(root/folder,target/folder)
    for name in ['README.md','AGENTS.md']:shutil.copyfile(root/name,target/name)
    subprocess.run([sys.executable,str(target/'analysis/build_sortable_tables.py')],check=True)
    assert (target/'docs/tables.html').read_bytes()==(root/'docs/tables.html').read_bytes()
print(f'PASS complete coverage and exact cell parity: {len(source)} Markdown tables + 231-economy table')
print('PASS self-contained offline viewer, unique table anchors and deterministic regeneration')
