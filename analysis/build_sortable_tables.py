"""Build an offline sortable companion for every Markdown table plus the full country CSV."""
import csv
import hashlib
from html import escape
import re
import posixpath
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def plain(value):
    value=re.sub(r'!\[([^\]]*)\]\([^)]*\)',r'\1',value)
    value=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',value)
    return re.sub(r'[*`]', '', value).replace('\\|','|').strip()
def cells(line):return [v.strip() for v in re.split(r'(?<!\\)\|',line.strip().strip('|'))]
def inline(value,source_path):
    value=re.sub(r'!\[([^\]]*)\]\([^)]*\)',r'\1',value)
    parts=[];cursor=0
    for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)',value):
        parts.append(escape(re.sub(r'[*`]', '', value[cursor:m.start()]).replace('\\|','|')))
        url=m.group(2)
        if not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',url):
            url='https://github.com/amnyqb/KSASoftware/blob/main/'+posixpath.normpath(posixpath.join(posixpath.dirname(source_path),url))
        if url.startswith(('https://','http://')):
            parts.append(f'<a href="{escape(url,quote=True)}">{escape(plain(m.group(1)))}</a>')
        else:parts.append(escape(plain(m.group(1))))
        cursor=m.end()
    parts.append(escape(re.sub(r'[*`]', '', value[cursor:]).replace('\\|','|')))
    return ''.join(parts) or '—'

def numeric(value):
    v=plain(value).strip()
    if v in ('','—','–','-','N/A'):return ''
    v=re.sub(r'^[~≈↑↓#\s]+','',v).replace(',','').rstrip('%').strip()
    return v if re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)',v) else None
def collect():
    found=[]
    paths=[root/'README.md']+sorted(root.glob('research/**/*.md'))+sorted(root.glob('data/**/*.md'))+[root/'AGENTS.md']
    for path in paths:
        lines=path.read_text().splitlines();heading=path.stem;i=0;number=0
        while i<len(lines):
            if lines[i].startswith('#'):heading=lines[i].lstrip('# ').strip()
            if i+1<len(lines) and lines[i].lstrip().startswith('|') and re.fullmatch(r'[\s|:\-]+',lines[i+1]) and '-' in lines[i+1]:
                headers=cells(lines[i]);data=[];j=i+2
                while j<len(lines) and lines[j].lstrip().startswith('|'):
                    row=cells(lines[j]);assert len(row)==len(headers),(path,j+1)
                    data.append(row);j+=1
                number+=1;relative=path.relative_to(root).as_posix()
                found.append(dict(id='t-'+hashlib.sha256(f'{relative}:{number}'.encode()).hexdigest()[:10],title=heading,path=relative,line=i+1,headers=headers,rows=data))
                i=j
            else:i+=1
    return found
def render(item):
    hs=item['headers'];rows=item['rows'];ident=item['id']
    types=['number' if any(numeric(r[i]) not in ('',None) for r in rows) and all(numeric(r[i]) is not None for r in rows) else 'text' for i in range(len(hs))]
    label=f"{item['path']} · {item['title']}"
    source=f"https://github.com/amnyqb/KSASoftware/blob/main/{item['path']}#L{item['line']}"
    out=[f'<section id="{ident}" data-table="{escape(item["path"])}"><h2>{escape(item["title"])}</h2><p class="source"><a href="{escape(source)}">Source: {escape(item["path"])}</a></p>']
    note='Earlier exploratory snapshot: mixed reporting periods; not a current ranking.' if 'earlier' in item['title'].lower() else 'Read the source document for definitions, evidence, dates and limitations.'
    if item['path']=='research/github-expanded-2026q2.md':note+=' Expatriate talent may partly contribute to UAE/Bahrain density (hypothesis); developer nationality shares are unknown. See the linked report for sources.'
    if item['path'].endswith('.csv'):note='Q2 2026 GitHub developers; UN projected resident population at 1 July 2026. EU aggregate excluded. Density ranks cover 229 economies; AX and AQ remain unknown. Arab ranks cover all 22 League members. Rank values never change when sorting or filtering.'
    out += [f'<p class="context">{escape(note)}</p><div class="filter"><div><label for="filter-{ident}">Filter rows</label><input id="filter-{ident}" type="search" placeholder="Search this table"></div></div><p class="count" aria-live="polite"></p><div class="scroll" tabindex="0" role="region" aria-label="{escape(item["title"])}"><table><caption>{escape(item["title"])} — click a column to sort</caption><thead><tr>']
    for i,h in enumerate(hs):
        out.append(f'<th scope="col" data-type="{types[i]}" aria-sort="none" class="{types[i]}"><button type="button">{escape(plain(h))} <span class="direction" aria-hidden="true">↕</span></button></th>')
    out.append('</tr></thead><tbody>')
    for order,row in enumerate(rows):
        sa=any(plain(x)=='Saudi Arabia' for x in row)
        out.append(f'<tr data-order="{order}" class="{"saudi" if sa else ""}">')
        for i,value in enumerate(row):
            raw=numeric(value) if types[i]=='number' else plain(value)
            if types[i]=='number' and item.get('sort_rows'):
                raw=numeric(item['sort_rows'][order][i])
            if plain(value) in ('','—','–','-','N/A'):raw=''
            out.append(f'<td class="{types[i]}" data-sort="{escape(raw or "")}">{inline(value,item["path"])}</td>')
        out.append('</tr>')
    out += ['</tbody></table></div><p class="empty" hidden>No matching rows. Clear the filter to show all rows.</p></section>']
    return ''.join(out)
def build():
    tables=collect()
    with (root/'data/source/un-wpp2024-population-2026.csv').open() as f:names={r['ISO2_code']:r['Location'] for r in csv.DictReader(f)}
    names.update(AX='Åland Islands',AQ='Antarctica')
    with (root/'data/github-growth-2023-2026.csv').open() as f:rows=list(csv.DictReader(f))
    headers=['Country / economy','ISO code','Q2 2026 developers','Developers per 1,000 residents','Global total rank','Global density rank','Arab total rank','Arab density rank','Q2 2023 developers','Growth (%)']
    data=[]
    for r in rows:
        data.append([names.get(r['iso2_code'],r['iso2_code']),r['iso2_code'],f"{int(r['developers_2026']):,}",f"{float(r['developers_per_1000_2026']):.1f}" if r['developers_per_1000_2026'] else '—',*[r[k] or '—' for k in ['global_absolute_rank_2026','global_density_rank_2026','arab_absolute_rank_2026','arab_density_rank_2026']],f"{int(r['developers_2023']):,}" if r['developers_2023'] else '—',f"{float(r['growth_pct']):+.1f}%" if r['growth_pct'] else '—'])
    sort_rows=[list(row) for row in data]
    for row,r in zip(sort_rows,rows):row[3]=r['developers_per_1000_2026']
    tables.insert(0,dict(sort_rows=sort_rows,id='worldwide',title='Worldwide GitHub comparison — all 231 economies',path='data/github-growth-2023-2026.csv',line=1,headers=headers,rows=data))
    allrows={r['iso2_code']:r for r in rows}
    with (root/'data/github-arab-growth-2023-2026.csv').open() as f:arab_names={r['economy']:r['iso2_code'] for r in csv.DictReader(f)}
    for item in tables[1:]:
        if item['path'] in ['research/github-global-ranking.md','research/github-developer-benchmark.md','research/github-expanded-2026q2.md'] and 'earlier' not in item['title'].lower():
            item['sort_rows']=[[numeric(v) if numeric(v) is not None else plain(v) for v in row] for row in item['rows']]
            for raw,row in zip(item['sort_rows'],item['rows']):
                code=None
                if len(row)>1 and len(plain(row[1]))==2 and all(0x1F1E6<=ord(c)<=0x1F1FF for c in plain(row[1])):
                    code=''.join(chr(ord(c)-0x1F1E6+65) for c in plain(row[1]))
                elif len(row)>1:code=arab_names.get(plain(row[1]))
                if code:raw[6]=allrows[code]['developers_per_1000_2026']
    sa=next(r for r in rows if r['iso2_code']=='SA')
    css=(root/'docs/tables.css').read_text();js=(root/'docs/tables.js').read_text()
    options=''.join(f'<option value="{t["id"]}">{escape(t["path"]+" · "+t["title"])}</option>' for t in tables)
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>KSA Software — Sortable research tables</title><link rel="icon" href="data:,"><style>{css}</style></head><body><main><header><div class="brand">KSA Software</div><h1>Research tables</h1><p>Explore every repository table. Sort any column in either direction, or filter rows. Missing values stay last; density sorting uses underlying precision. Sorting changes display order and preserves the published ranks.</p><p><strong>Saudi Arabia, Q2 2026:</strong> {int(sa['developers_2026']):,} developers · {float(sa['developers_per_1000_2026']):.1f} per 1,000 residents · global #{sa['global_absolute_rank_2026']} by total / #{sa['global_density_rank_2026']} by density · Arab #{sa['arab_absolute_rank_2026']} by total / #{sa['arab_density_rank_2026']} by density.</p><p class="notice">GitHub Markdown tables remain static. This companion works offline when downloaded and opened in a browser. Historical tables are labeled separately. Sources: GitHub Innovation Graph and UN WPP2024; see each original document for its full context.</p></header><nav aria-label="Choose a research table"><label for="table-choice">Choose a table ({len(tables)} available)</label><select id="table-choice">{options}</select></nav><noscript><p>JavaScript is disabled. All tables remain readable below; enable JavaScript for sorting and filtering.</p></noscript>{''.join(render(t) for t in tables)}<footer>KSA Software · Generated from committed research tables and CSVs. Rebuild with analysis/build_sortable_tables.py.</footer></main><script>{js}</script></body></html>'''
    (root/'docs/tables.html').write_text(html,encoding='utf-8')
    print(f'Built sortable viewer: {len(tables)-1} Markdown tables + full 231-economy comparison')
if __name__=='__main__':build()
