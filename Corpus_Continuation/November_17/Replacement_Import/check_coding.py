"""Check the replacement coding files in coding/ against CODING_BRIEF.md and summarise eligibility.

Run from Replacement_Import: python3 check_coding.py
"""
import collections, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODES = set('CARB REL WASTE SAFE BIO LAND ECON SEC JUST EMP MOD NUM PUB EXP UNC STD AUTH RAT MORAL MYTH SUST COND UNSUST MIX'.split())
AFF = set('ACAD IND GOV NGO MEDIA INDEP POL UNID'.split())
problems, summary = [], []
for psv in sorted((HERE / 'coding').glob('*.psv')):
    number, vid = psv.stem.split('_', 1)
    blocks = HERE / 'blocks' / f'{psv.stem}.txt'
    nblocks = sum(1 for l in open(blocks, encoding='utf-8') if re.match(r'B\d+ ', l)) if blocks.exists() else 0
    coded = aff = 0; pos = collections.Counter()
    for i, line in enumerate(open(psv, encoding='utf-8'), 1):
        if not line.strip() or line.startswith('#'):
            continue
        f = line.rstrip('\n').split('|')
        if len(f) != 5:
            problems.append(f'{psv.name}:{i} has {len(f)} fields'); continue
        n, a, b, codes, why = f
        if n != number: problems.append(f'{psv.name}:{i} number {n}')
        try:
            ia, ib = int(a[1:]), int(b[1:])
            if not (a[0] == b[0] == 'B' and 1 <= ia <= ib <= nblocks): raise ValueError
        except ValueError:
            problems.append(f'{psv.name}:{i} bad block range {a}-{b} (file has {nblocks})')
        cs = codes.split()
        if why.startswith('Speaker affiliation'):
            aff += 1
            if len(cs) != 1 or cs[0] not in AFF: problems.append(f'{psv.name}:{i} bad affiliation code {codes}')
        else:
            coded += 1
            bad = [c for c in cs if c not in CODES]
            if bad or not cs: problems.append(f'{psv.name}:{i} bad codes {bad or "none"}')
            pos.update(c for c in cs if c in {'SUST', 'COND', 'UNSUST', 'MIX'})
    el = psv.with_suffix('.eligibility.txt')
    fields = dict(l.split(':', 1) for l in open(el, encoding='utf-8') if ':' in l) if el.exists() else {}
    if not el.exists(): problems.append(f'{el.name} missing')
    summary.append((number, vid, fields.get('decision', '?').strip(), fields.get('scientist', '').strip()[:40], coded, aff, dict(pos)))
for s in summary:
    print(*s, sep=' | ')
print('problems:', len(problems))
for p in problems:
    print('  ', p)
