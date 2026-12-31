"""Transparent ordinal comparisons. Run python build.py to refresh all outputs."""
import csv
import json
from pathlib import Path
from fractions import Fraction

ROOT = Path(__file__).resolve().parent
ROLES = ('Generation', 'Storage', 'Transfer', 'Sensing', 'Transport')
SETS = ('physics', 'added-conversion', 'added-quantum', 'added-systems', 'added-crossfield')


def get(stem):
    return json.loads((ROOT/(stem+'.json')).read_text(encoding='utf-8-sig'))


def atlas_records():
    blocks = [get(key) for key in SETS]
    if list(map(len, blocks)) != [20,10,10,10,10]:
        raise ValueError('Atlas block size changed. Review stable IDs and rankings.')
    return sum(blocks, [])


def score(ratings, weights):
    """Exact on [0,100]. The 1..5 scale is ordinal, treated as equally spaced by choice."""
    if len(ratings) != len(weights) or any(w < 0 for w in weights) or not sum(weights):
        raise ValueError('Expected one nonnegative weight per criterion and a positive total')
    return Fraction(25*sum((s-1)*w for s,w in zip(ratings,weights)), sum(weights))


def ranks(values):
    """Standard competition ranks. A tie at first produces 1,1,3."""
    return [1+sum(other > v for other in values) for v in values]


def evaluate(items, labels, rows, cfg):
    metrics = [c['key'] for c in cfg['criteria']]
    records = []
    for item, code in zip(items, labels, strict=True):
        r = rows[code]
        if r['role'] not in ROLES or not r['reason'] or r['name'] != item['name']:
            raise ValueError(f'Check assessment {code} against its atlas name, role and reason')
        grades = [int(r[key]) for key in metrics]
        if any(s not in range(1,6) for s in grades):
            raise ValueError(code)
        records.append(dict(id=code,name=item['name'],role=r['role'],grades=grades,
                            reason=r['reason'],url=item['url']))
    for i,key in enumerate(metrics):
        grades = [r['grades'][i] for r in records]
        for rec,rank in zip(records,ranks(grades)):
            rec[key+'_rank'] = rank
    for profile in cfg['profiles']:
        k,w = profile['key'],profile['weights']
        if len(w)!=len(metrics) or sum(w)!=100 or any(n<0 for n in w):
            raise ValueError(k)
        vals = [score(r['grades'],w) for r in records]
        for r,value,rank in zip(records,vals,ranks(vals)):
            r[k+'_score'] = float(value)
            r[k+'_rank'] = rank
    # Leave each balanced criterion out once, renormalizing the others.
    w = cfg['profiles'][0]['weights']
    trials = [ranks([score(r['grades'], w[:i]+[0]+w[i+1:]) for r in records])
              for i in range(len(w))]
    for r,places in zip(records,zip(*trials)):
        r['omit_one_best'] = min(places)
        r['omit_one_worst'] = max(places)
    return records


def compact_csv(items, cfg):
    for x in sorted(items,key=lambda r:(r['balanced_rank'],r['id'])):
        out = {k:x[k] for k in ('id','name','role')}
        for p in cfg['profiles']:
            k=p['key']
            for suffix in ['_rank','_score']:
                out[k+suffix]=x[k+suffix]
        out.update(omit_one_best=x['omit_one_best'],omit_one_worst=x['omit_one_worst'])
        for c,v in zip(cfg['criteria'],x['grades']):
            k=c['key']
            out[k]=v
            out[k+'_rank']=x[k+'_rank']
        out.update(reason=x['reason'],source=x['url'])
        yield out


def make_report(ranked, cfg):
    lines = ['# Rankings across 60 electrical phenomena and 10 hypotheses','',
             'These are engineering judgments. The same method is applied separately to each list. '
             'Lower rank numbers are better. Ties share rank. Scores run from 0 to 100 and are not percentages of efficiency or probability. '
             'The last column shows the best and worst ranks after removing each balanced criterion in turn.','',
             '[How the criteria work](Ranking-guide.md) · [All scores and individual ranks](rankings.csv) · '
             '[Hypothesis scores](hypothesis-rankings.csv) · [Evidence atlas](comparison.csv)','',
             'For interactive filters, adjustable priorities and row-by-row evidence, open the downloaded index.html and select Rankings. '
             '[Jump to all nine individual ranks](#individual-ranks) for every entry.','',
             '## First in each role','',
             '| Role | Balanced | Shop | Deployment | Research |',
             '| --- | --- | --- | --- | --- |']
    for role in ROLES:
        group=[r for r in ranked['phenomena'] if r['role']==role]
        row=[role]
        for prof in cfg['profiles']:
            k=prof['key']+'_score'
            best=max(r[k] for r in group)
            row.append(' / '.join(r['name'] for r in group if r[k]==best))
        lines.append('| '+' | '.join(row)+' |')
    for kind,title in [('phenomena','All 60 phenomena'),('hypotheses','The 10 proposed improvements')]:
        lines.extend(['', '## '+title, '',
          '| ID | Candidate and related evidence | Role | Balanced rank | Score | Shop rank | Deployment rank | Research rank | Omit one |',
          '| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |'])
        for r in sorted(ranked[kind],key=lambda i:(i['balanced_rank'], i['id'])):
            lines.append('| {id} | [{name}]({url}) | {role} | {balanced_rank} | {balanced_score:g} | {shop_rank} | {deploy_rank} | {discovery_rank} | {omit_one_best}–{omit_one_worst} |'.format(**r))
    lines.extend(['','## Individual ranks','',
                  'Each column ranks a single criterion within its list. A smaller number is better. '
                  'For cost, first place means easiest to afford. In a column where every entry has the same grade, '
                  'every rank is 1. All ten proposals have the lowest possible commercial grade. '
                  'See [grades and reasons](assessments.csv) for the underlying assessments.'])
    for group, title in zip(ranked.values(), ['Phenomena and implementations','Proposed improvements']):
        lines.extend(['','### '+title,'',
                      '| ID | Entry | Evidence | Bench | Cost | Safety | Market | Scale | Novelty | Value | Test |',
                      '| --- | --- |' + ' ---: |'*9])
        for r in group:
            entries=[r['id'],r['name']]+[str(r[c['key']+'_rank']) for c in cfg['criteria']]
            lines.append('| '+' | '.join(entries)+' |')
    lines.extend(['','## Leaders by individual criterion','',
                  'Shared first places are listed together. Numbers in parentheses give the best grade achieved out of five.','',
                  '| Criterion | Leading phenomena | Leading proposals |','| --- | --- | --- |'])
    for c in cfg['criteria']:
        values=[c['label']]
        for group in ranked.values():
            grade=max(r['grades'][cfg['criteria'].index(c)] for r in group)
            leaders=[r['name'] for r in group if r[c['key']+'_rank']==1]
            values.append(f'({grade}/5) '+(', '.join(leaders) if len(leaders)<len(group) else 'All entries tied'))
        lines.append('| '+' | '.join(values)+' |')
    (ROOT/'Rankings.md').write_text('\n'.join(lines)+'\n',encoding='utf8')


def build_rankings(atlas,ideas,export):
    cfg=get('criteria')
    with (ROOT/'assessments.csv').open(encoding='utf-8-sig',newline='') as f:
        judgments=list(csv.DictReader(f))
    rows={r['id']:r for r in judgments}
    codes=[f'{i:02}' for i in range(1,61)]
    ids=[h['id'] for h in ideas]
    if len(rows)!=len(judgments) or set(rows)!=set(codes+ids):
        raise ValueError('Unmatched or duplicate IDs')
    result={'phenomena':evaluate(atlas,codes,rows,cfg),
            'hypotheses':evaluate(ideas,ids,rows,cfg)}
    export('rankings', list(compact_csv(result['phenomena'],cfg)))
    export('hypothesis-rankings', list(compact_csv(result['hypotheses'],cfg)))
    make_report(result,cfg)
    return dict(**result,**cfg)
