"""Collect the numbers behind the Figma infographics (final 300) into Figure_Data_300.json.

Run from Corpus_Continuation/November_17. Reuses discipline_analysis.py (read-only on the project).
"""
import collections, csv, json, runpy, sqlite3, sys, zipfile, re
from xml.etree import ElementTree as ET
G = runpy.run_path('Speaker_Discipline_Sources/discipline_analysis.py')
POS, OTHER, records, grp, docc, ov, seg, segs, rec, cod = (G[k] for k in ('POS', 'OTHER', 'records', 'grp', 'docc', 'ov', 'seg', 'segs', 'rec', 'cod'))
SCI = ['Physical/nuclear', 'Climate', 'Biological/ecological', 'Interdisciplinary', 'Other field']
out = {}
# segment-level overlaps (position passages x other codes)
out['seg'] = dict(seg); out['ov'] = {p: dict(ov[p]) for p in POS}
# document shares by group (+ all 300)
cols = {'Physical/nuclear': lambda r: 'Physical/nuclear' in grp[r], 'Climate or bio/eco': lambda r: bool(grp[r] & {'Climate', 'Biological/ecological'}),
        'Interdisciplinary': lambda r: 'Interdisciplinary' in grp[r], 'Other field': lambda r: 'Other field' in grp[r], 'All 300': lambda r: True}
out['docshare'] = {}
for n, f in cols.items():
    R = [r for r in records if f(r)]
    out['docshare'][n] = {'n': len(R), **{cn: round(100 * sum(1 for r in R if cn in docc[r]) / len(R)) for cn in OTHER}}
# attributed statements
S = [s for s in segs]
def per_group(g):
    c = collections.Counter(); ppl = collections.defaultdict(set)
    for s in S:
        ks, gs = s['person_key'].split('; '), s['discipline_group'].split('; ')
        mine = [k for i, k in enumerate(ks) if (gs[i] if len(gs) == len(ks) else gs[0]) == g]
        if mine: c[s['position']] += 1; ppl[s['position']].update(mine)   # a shared statement counts once per group
    return {p: [c[p], len(ppl[p])] for p in POS}
out['table4'] = {g: per_group(g) for g in SCI + ['Non-science field', 'Field not stated']}
out['table4']['Unresolved'] = {p: [sum(1 for s in S if s['method'] == 'unresolved' and s['position'] == p), 0] for p in POS}
role = collections.defaultdict(collections.Counter)
for s in S:
    if s['method'] in ('unresolved', 'multi'): continue
    role[s['role_type']][s['position']] += 1
out['role'] = {r: dict(c) for r, c in role.items()}
# per-speaker dots for scientist groups
spk = list(csv.DictReader(open('Speaker_Disciplines.csv')))
inproj = {rec(n) for n in G['docs'].values()}
vids = collections.defaultdict(set); rolek = {}; name = {}
for o in spk:
    if o['shortlist_no'] in inproj and o['discipline_group'] in SCI:
        vids[(o['person_key'], o['discipline_group'])].add(o['shortlist_no'])
dots = collections.defaultdict(list)
for s in S:
    ks, gs = s['person_key'].split('; '), s['discipline_group'].split('; ')
    sp = s['speaker'].split('; '); rl = s['role_type'].split('; ')
    for i, k in enumerate(ks):
        g = gs[i] if len(gs) == len(ks) else gs[0]
        if g not in SCI or not k: continue
        key = (k, g); name.setdefault(key, sp[i] if len(sp) == len(ks) else sp[0]); rolek.setdefault(key, rl[i] if len(rl) == len(ks) else rl[0])
        dots[key].append([s['position'], 'direct' if s['method'] in ('single', 'named') else 'proposed'])
out['dots'] = [{'key': k, 'group': g, 'name': name[(k, g)], 'role': rolek[(k, g)], 'videos': len(vids.get((k, g), ())), 'dots': d} for (k, g), d in dots.items()]
# corpus profile
con = sqlite3.connect('file:Nuclear_Sustainability_Scientists_300.mqda?mode=ro&immutable=1', uri=True)
words = {n: w for _, n, w, _ in con.execute('SELECT ID, Name, Words, max(TID) FROM Texts GROUP BY ID')}
status = {r['shortlist_no']: r for r in csv.DictReader(open('corpus_status.csv', encoding='utf-8-sig'))}
nspk = collections.Counter(o['shortlist_no'] for o in spk if o['shortlist_no'] in inproj)
codn = collections.Counter(rec(d) for d, *_ in cod); posn = collections.Counter(rec(d) for d, cn, *_ in cod if cn in POS)
recw = {rec(n): w for n, w in words.items()}
def band(w): return 'under 1,000' if w < 1000 else '1,000–3,000' if w < 3000 else '3,000–6,000' if w < 6000 else '6,000–10,000' if w <= 10000 else 'more than 10,000'
def sb(n): return '1 speaker' if n == 1 else '2 speakers' if n == 2 else '3–4 speakers' if n <= 4 else '5 or more'
prof = {}
for dim, f in (('year', lambda r: status[r]['published_date'][:4]), ('length', lambda r: band(recw[r])), ('speakers', lambda r: sb(nspk[r]))):
    c = collections.defaultdict(lambda: [0, 0, 0])
    for r in records:
        k = f(r); c[k][0] += 1; c[k][1] += codn[r]; c[k][2] += posn[r]
    prof[dim] = dict(c)
out['profile'] = prof; out['totals'] = {'videos': len(records), 'codings': sum(codn.values()), 'positions': sum(posn.values())}
# heatmap from the v2 Code Relations export
ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z = zipfile.ZipFile('MAXQDA_Analysis_Exports_v2/MAXQDA_Code_Relations_All_Codes_300.xlsx')
ss = [''.join(t.text or '' for t in si.iter('{%s}t' % ns['m'])) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', ns)] if 'xl/sharedStrings.xml' in z.namelist() else []
rows = []
for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter('{%s}row' % ns['m']):
    vals = []
    for c in r.findall('m:c', ns):
        v = c.find('m:v', ns); t = c.get('t')
        vals.append(ss[int(v.text)] if t == 's' else ''.join(x.text or '' for x in c.iter('{%s}t' % ns['m'])) if t == 'inlineStr' else (v.text if v is not None else ''))
    rows.append(vals)
hdr = rows[0][1:]; mat = {}
for r in rows[1:]:
    rn = r[0].split(' > ')[-1]
    for i, v in enumerate(r[1:]):
        if v not in ('', None): mat[(rn, hdr[i])] = int(float(v))
out['heat'] = {f'{a}|{b}': v for (a, b), v in mat.items() if a in OTHER + POS and b in OTHER + POS}
json.dump(out, open('Figure_Data_300.json', 'w'), indent=1, ensure_ascii=False)
print('ok', out['totals'], out['seg'])
