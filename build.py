"""Build the fully offline report from reviewed local evidence and simulation data."""
from pathlib import Path
import csv,json, re, base64
from markdown_it import MarkdownIt
from check_lean import digest
from rankings import atlas_records, build_rankings
P=Path(__file__).resolve().parent
def read(f): return (P/f).read_text(encoding='utf-8-sig')
def get(name): return json.loads(read(name+'.json'))
def export(name,items):
    with (P/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(items[0]))
        out.writeheader()
        out.writerows(items)
atlas=atlas_records()
ideas=get('lead')+get('ideas')
commercial=get('commercial')
trails=get('trails')
sim=get('results')
assert [d['id'] for d in ideas]==[f'H{i:02}' for i in range(1,11)]
assert len(atlas)==60 and len(commercial)==5 and len(trails)>=3
ranking=build_rankings(atlas,ideas,export)
assert len(sim['charts'])==9
refs={}
def ref(tag,name,url):
    assert url.startswith('https://'),url
    if url not in refs: refs[url]=dict(group=tag,reference=name,url=url)
for p in atlas: ref('Atlas',p['ref'],p['url'])
for h in ideas:
    ref('Studies',h['id']+' · '+h['prior'],h['url'])
    ref('Patents',h['id']+' · '+h['patent'],h['patentUrl'])
for t in commercial:ref('Engineering',t['ref'],t['url'])
for t in trails:
    ref('Trails',t['name'],t['url'])
    ref('Trails',t['trail'],t['second'])
md=MarkdownIt('commonmark',{'html':False}).enable('table')
pages={}
for name in ['Methods','Economics','e01','e02','e03','skeptic','README','Formal','Ranking-guide']:
    raw=read(name+'.md')
    # GitHub's file links are unnecessary in the standalone offline report.
    raw=re.sub(r'<!-- repository-guide -->.*?<!-- end-repository-guide -->\n', '', raw, flags=re.S)
    for desc,url in re.findall(r'\[([^\]\n]+)\]\((https://[^)\s]+)\)',raw):
        ref('Evidence',desc,url)
    page=md.render(raw).replace('<a href="https:', '<a target="_blank" rel="noopener noreferrer" href="https:')
    page=page.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
    if name=='README':
        page=page.replace('src="predictions.png"','src="data:image/png;base64,'+base64.b64encode((P/'predictions.png').read_bytes()).decode('ascii')+'"')
    pages[name]=page
ref('Evidence','Canadian Centre for Occupational Health and Safety · Electrical safety','https://www.ccohs.ca/oshanswers/safety_haz/electrical.html')
records=list(refs.values())
for n,data in [('comparison',atlas),('hypotheses',ideas),('commercial',commercial),('sources',records)]:
    assert all(set(d)==set(data[0]) and all(d.values()) for d in data)
    export(n,data)
payload=dict(atlas=atlas,ideas=ideas,commercial=commercial,trails=trails,refs=records,sim=sim,pages=pages,
             code=read('simulate.py'),downloads={f:read(f) for f in ['README.md','replay.py','example-cycle.csv','requirements.txt','comparison.csv','hypotheses.csv','commercial.csv','sources.csv']})
payload['ranking']=ranking
payload['downloads'].update({f:read(f) for f in ['rankings.csv','hypothesis-rankings.csv','Rankings.md',
                             'Ranking-guide.md','criteria.json','assessments.csv','rankings.py']})
proof=get('lean-checks')
payload['proof']=proof
payload['proofCurrent']=all(digest(name)==expected for name,expected in proof['sha256'].items())
payload['downloads'].update({f:read(f) for f in ['lean-toolchain','lean-checks.json','check_lean.py',
                             'Formal.md',*(name+'.lean' for name in proof['modules'])]})
doc=read('template.html').replace('/*DATA_HERE*/',json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
doc=doc.replace('/*RANK_CSS*/',read('ranking.css')).replace('/*RANK_JS*/',read('ranking.js'))
doc=doc.replace('/*SITE_CSS*/',read('site.css')).replace('/*SITE_JS*/',read('site.js'))
assert '/*DATA_HERE*/' not in doc and 'undefined<' not in doc
(P/'index.html').write_text(doc,encoding='utf8')
print(f'{len(records)} unique sources. Offline dashboard {len(doc.encode())} bytes.')
