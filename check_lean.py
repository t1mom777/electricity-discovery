"""Run from the repository with Python 3.10+ and the pinned Lean 4 compiler.
No network, third-party Python packages, Lake build or compiled artifacts needed.
The checker appends #print axioms and closed examples in memory, then sends
each module separately to Lean. Expressions use exact decimal fractions.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODULES = ('Thermal', 'Motion', 'Transport', 'Signals')
FOUNDATIONS = {'propext', 'Quot.sound', 'Classical.choice'}
# All inputs come from the committed CSV files and must agree with results.json.
# Column index starts at zero, with the independent variable in column zero.
SWEEPS = {
    'Thermal': ('period', 120, [(1, 'sleeved {x}'), (2, 'exposed {x}')]),
    'Motion': ('coils', 101, [(2, 'switchedNet {x}')]),
    'Transport': ('tubes', 81, [(1, '1 / {x}^2'), (2, '{x}^4')]),
}


def text(name):
    return (ROOT / name).read_text(encoding='utf-8-sig')


def digest(name):
    # Normalize line endings so Git's Windows line ending setting is immaterial.
    return hashlib.sha256(text(name).encode('utf-8')).hexdigest()


def rat(q):
    return f'(({q.numerator} : Rat) / {q.denominator})'


def examples(module):
    if module not in SWEEPS:
        return [], []
    key, size, cols = SWEEPS[module]
    table = list(csv.reader(io.StringIO(text(key + '.csv'))))
    saved = json.loads(text('results.json'), parse_float=Fraction)['charts'][key]
    rows = [[Fraction(x) for x in row] for row in table[1:]]
    if len(rows) != size or rows != saved['rows'] or table[0] != saved['fields']:
        raise ValueError(f'{key}: CSV and dashboard data disagree or grid size changed')
    goals = []
    eps = Fraction(1, 10**7)
    for i, row in enumerate(rows):
        expected = {'period': 30*(i+1), 'coils': Fraction(i, 100),
                    'tubes': 1+Fraction(i, 100)}[key]
        if row[0] != expected:
            raise ValueError(f'{key}: unexpected grid at row {i+2}')
        for col, formula in cols:
            v = formula.format(x=rat(row[0]))
            goals.append(f'example : {rat(row[col]-eps)} < ({v}) ∧ ({v}) < '
                         f'{rat(row[col]+eps)} := by decide +kernel')
    return goals, [f'{key}.{table[0][i]}' for i, _ in cols]


def run(lean, args, source=None):
    result = subprocess.run([lean, *args], cwd=ROOT, input=source, encoding='utf8',
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise SystemExit(result.stdout[:4000] or f'Lean exited with {result.returncode}')
    return result.stdout


def check(lean, module):
    fname = module + '.lean'
    source = text(fname)
    namespace = 'Electricity.' + module
    names = re.findall(r'^theorem (\w+)\b', source, re.M)
    if not names or len(set(names)) != len(names):
        raise ValueError(f'{fname}: empty or duplicate public theorem inventory')
    audit = '\n'.join(f'#print axioms {namespace}.{n}' for n in names)
    goals, columns = examples(module)
    payload = '\n'.join([source, audit, f'open {namespace}', *goals, ''])
    out = run(lean, ['-j1', '-DwarningAsError=true', '--stdin'], payload)
    seen = set()
    for n in names:
        prefix = re.escape(f"'{namespace}.{n}'")
        match = re.search(prefix + r' depends on axioms:\s*\[([^\]]*)\]', out)
        if match:
            seen.update(x.strip() for x in match[1].split(',') if x.strip())
        elif not re.search(prefix + r' does not depend on any axioms', out):
            raise ValueError(f'{fname}: missing audit for {n}')
    if seen - FOUNDATIONS:
        raise ValueError(f'{fname}: unapproved axiom dependencies {seen - FOUNDATIONS}')
    print(f'{fname}: {len(names)} public theorems, {len(goals)} table checks, axiom audit passed',
          flush=True)
    return dict(theorems=names, dependencies=sorted(seen), table_checks=len(goals), columns=columns)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--lean', default='lean', help='Path to lean or lean.exe')
    cli.add_argument('--write', action='store_true', help='Refresh lean-checks.json after success')
    args = cli.parse_args()
    pinned = text('lean-toolchain').strip().split(':v')[-1]
    version = run(args.lean, ['--short-version']).strip()
    if version != pinned:
        raise SystemExit(f'Expected Lean {pinned}, got {version}')
    results = {m: check(args.lean, m) for m in MODULES}
    inputs = ['lean-toolchain', 'check_lean.py', 'simulate.py', 'results.json',
              *(m+'.lean' for m in MODULES), *(v[0]+'.csv' for v in SWEEPS.values())]
    report = dict(lean=version, modules=results, absolute_tolerance='1/10000000',
                  sha256={f:digest(f) for f in inputs})
    if args.write:
        (ROOT / 'lean-checks.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf8')
    elif report != json.loads(text('lean-checks.json')):
        raise SystemExit('Proofs passed but the saved report differs. Review inputs before using --write.')
    print('All Lean checks passed.')


if __name__ == '__main__':
    main()
