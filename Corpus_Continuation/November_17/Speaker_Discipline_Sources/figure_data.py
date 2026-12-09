"""Collect the numbers behind the Figma infographics (final 300) into Figure_Data_300.json.

Run from Corpus_Continuation/November_17. Reuses discipline_analysis.py (read-only on the project).
"""
import collections, csv, json, runpy, sqlite3
G = runpy.run_path('Speaker_Discipline_Sources/discipline_analysis.py')
POS, OTHER, records, grp, docc, ov, seg, segs, rec, cod = (G[k] for k in ('POS', 'OTHER', 'records', 'grp', 'docc', 'ov', 'seg', 'segs', 'rec', 'cod'))
SCI = ['Physical/nuclear', 'Climate', 'Biological/ecological', 'Interdisciplinary', 'Other field']
out = {}
# segment-level overlaps (position passages x other codes)
out['seg'] = dict(seg); out['ov'] = {p: dict(ov[p]) for p in POS}   # passages by scientists only
out['seg_all'] = dict(G['seg_all']); out['ov_all'] = {p: dict(G['ov_all'][p]) for p in POS}   # every speaker, kept for reference
# document shares by group (+ all 300)
cols = {'Physical/nuclear': lambda r: 'Physical/nuclear' in grp[r], 'Climate or bio/eco': lambda r: bool(grp[r] & {'Climate', 'Biological/ecological'}),
        'Interdisciplinary': lambda r: 'Interdisciplinary' in grp[r], 'Other field': lambda r: 'Other field' in grp[r], 'All 300': lambda r: True}
out['docshare'] = {}
for n, f in cols.items():
    R = [r for r in records if f(r)]
    out['docshare'][n] = {'n': len(R), **{cn: round(100 * sum(1 for r in R if cn in docc[r]) / len(R)) for cn in OTHER}}
# attributed statements: one row per statement and speaker (Statement_Speakers.csv), grouped by each person's canonical group
LONG = G['long']
stmt = lambda x: (x['batch'], x['shortlist_no'], x['first'], x['last'], x['position'])
def per_group(g):
    c = collections.defaultdict(set); ppl = collections.defaultdict(set)
    for x in LONG:
        if x['canonical_group'] == g and x['person_key']:
            c[x['position']].add(stmt(x)); ppl[x['position']].add(x['person_key'])   # a shared statement counts once per group
    return {p: [len(c[p]), len(ppl[p])] for p in POS}
out['table4'] = {g: per_group(g) for g in SCI}
out['table4_not_shown'] = {'Field not stated': per_group('Field not stated'),
                           'Unresolved': {p: [sum(1 for s in segs if s['method'] == 'unresolved' and s['position'] == p), 0] for p in POS}}
role = collections.defaultdict(collections.Counter)
for x in LONG:   # statements with one attributed speaker who is a scientist
    if x['method'] in ('unresolved', 'multi') or x['canonical_group'] not in SCI: continue
    role[x['role_type']][x['position']] += 1
out['role'] = {r: dict(c) for r, c in role.items()}
# per-speaker dots for scientist groups
spk = list(csv.DictReader(open('Speaker_Disciplines.csv')))
inproj = set(records)
vids = collections.defaultdict(set)
for o in spk:
    if o['shortlist_no'] in inproj and o['canonical_group'] in SCI:
        vids[o['person_key']].add(o['shortlist_no'])
dots = collections.defaultdict(list); info = {}
METHOD = {'single': 'only speaker', 'named': 'named in passage', 'role': 'role stated', 'context': 'introduced before passage', 'multi': 'shared statement'}
for x in LONG:
    if x['canonical_group'] not in SCI or not x['person_key']: continue
    k = x['person_key']
    info.setdefault(k, (x['canonical_group'], x['speaker'], x['role_type'], x['shortlist_no']))
    dots[k].append([x['position'], METHOD[x['method']], x['shortlist_no']])
out['dots'] = [{'key': k, 'group': info[k][0], 'name': info[k][1], 'role': info[k][2], 'first_record': info[k][3],
                'videos': len(vids.get(k, ())), 'dots': d} for k, d in dots.items()]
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
codn_all = collections.Counter(rec(d) for d, *_ in G['cod_all'])
prof_inv = {}
for dim, f in (('year', lambda r: status[r]['published_date'][:4]), ('length', lambda r: band(recw[r])), ('speakers', lambda r: sb(nspk[r]))):
    c = collections.defaultdict(lambda: [0, 0, 0])
    for r in records:
        k = f(r); c[k][0] += 1; c[k][1] += codn_all[r]; c[k][2] += posn[r]
    prof_inv[dim] = dict(c)
out['profile_inventory'] = prof_inv   # what the Figma corpus profile shows (all 15,644 saved codings)
out['profile'] = prof; out['totals'] = {'videos': len(records), 'codings_inventory': len(G['cod_all']), 'codings_analytic': sum(codn.values()), 'positions': sum(posn.values())}
out['units'] = {'profile': 'codings counts analytic codings (keyword pass left out); positions counts MAXQDA position segments', 'heat': 'overlapping segment pairs between two codes in the same document, analytic codings only', 'docshare': 'percent of documents in the group with the code at least once (analytic codings)', 'seg/ov': 'MAXQDA position segments by scientists and the codes overlapping them (analytic codings); seg_all/ov_all are the same for every speaker', 'table4': '[statements, different people] by scientist group; a shared statement counts once per group; table4_not_shown holds the groups left out', 'role': 'position decisions with one attributed speaker who is a scientist'}
# heatmap: overlapping segment pairs between two codes in a document (the MAXQDA Code Relations rule, checked equal on the
# full inventory), computed on analytic codings so the keyword pass is left out
by = collections.defaultdict(list)
for d, cn, x0, x1 in cod: by[d].append((cn, x0, x1))
heat = collections.Counter()
for L in by.values():
    for i, (ca, a0, a1) in enumerate(L):
        for j, (cb, b0, b1) in enumerate(L):
            if i != j and ca != cb and a0 < b1 and b0 < a1: heat[(ca, cb)] += 1
K = OTHER + POS
out['heat'] = {f'{a}|{b}': heat[(a, b)] for a in K for b in K}
json.dump(out, open('Figure_Data_300.json', 'w'), indent=1, ensure_ascii=False)
print('ok', out['totals'], out['seg'])
