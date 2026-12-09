"""Discipline analysis for the continuation corpus (read-only on the MAXQDA project).

Run from Corpus_Continuation/November_17:  python3 Speaker_Discipline_Sources/discipline_analysis.py
Writes Position_Speaker_Attribution.csv, Discipline_Document_Variables.txt/.xlsx and Discipline_Analysis.md.
"""
import collections, csv, re, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape
sys.path.insert(0, str(Path(__file__).parent))
import effective_stream as es

docs_by_id, doc_rec, native = es.project()
docs = {i: n for i, n in docs_by_id.items()}
cod_all = [(x['doc'], x['code'], x['start'], x['end']) for x in native]           # saved inventory
cod = [(x['doc'], x['code'], x['start'], x['end']) for x in es.analytic(native)]  # contextual results only
c = es.connect()
docgroup = {}
for n, g in c.execute('SELECT t.Name, g.Name FROM (SELECT ID,GroupID,Name,max(TID) FROM Texts GROUP BY ID) t '
                      'LEFT JOIN (SELECT ID,Name FROM Textgroups GROUP BY ID) g ON g.ID=t.GroupID'):
    docgroup[n] = g
spk = list(csv.DictReader(open('Speaker_Disciplines.csv')))
name_rec = {docs[i]: r for i, r in doc_rec.items()}
def rec(name):
    return name_rec[name]
rec2doc = {r: n for n, r in name_rec.items()}
byrec = collections.defaultdict(list)
for o in spk: byrec[o['shortlist_no']].append(o)
grp = collections.defaultdict(set)
for o in spk: grp[o['shortlist_no']].add(o['discipline_group'])

POS = ['Sustainable', 'Unsustainable', 'Conditional sustainability', 'Unclear or mixed']
SCI = ['Physical/nuclear', 'Climate', 'Biological/ecological', 'Interdisciplinary', 'Other field']
GROUPS = SCI + ['Non-science field', 'Field not stated']
REPORT = SCI + ['Field not stated']   # law, ethics and history speakers are not scientists and are left out of the tables
AFF = {'Academic or research institution', 'Advocacy group, NGO or think tank', 'Industry or commercial organisation',
       'Unidentified or affiliation not stated', 'Government agency or regulator', 'Independent communicator',
       'Media or journalist', 'Politician or party official'}
OTHER = sorted({cn for _, cn, _, _ in cod if cn not in POS and cn not in AFF})
records = sorted({rec(n) for n in docs.values()}, key=int)   # documents in the project only
def key(r): return '; '.join(x for x in SCI if x in grp[r]) or 'None'

# ---- document variables
K = [('Physical/nuclear', 'spk_physical_nuclear'), ('Climate', 'spk_climate'), ('Biological/ecological', 'spk_biological_ecological'),
     ('Interdisciplinary', 'spk_interdisciplinary'), ('Other field', 'spk_other_field'), ('Non-science field', 'spk_non_science_field'), ('Field not stated', 'spk_field_not_stated')]
per = collections.defaultdict(lambda: collections.defaultdict(set))
for o in spk: per[o['shortlist_no']][o['discipline_group']].add(o['person_key'])
var_rows = [['Document group', 'Document name'] + [k for _, k in K] + ['scientist_groups_present']]
for n in sorted(docs.values()):
    r = rec(n); d = per[r]
    var_rows.append([docgroup[n], n] + [len(d.get(g, ())) for g, _ in K] + [key(r)])
with open('Discipline_Document_Variables.txt', 'w', newline='') as f:
    csv.writer(f, delimiter='\t', lineterminator='\r\n').writerows(var_rows)
def col(i):
    s = ''; i += 1
    while i: i, m = divmod(i - 1, 26); s = chr(65 + m) + s
    return s
xml = []
for ri, row in enumerate(var_rows, 1):
    cells = [f'<c r="{col(ci)}{ri}"><v>{v}</v></c>' if isinstance(v, int) else
             f'<c r="{col(ci)}{ri}" t="inlineStr"><is><t xml:space="preserve">{escape(str(v))}</t></is></c>' for ci, v in enumerate(row)]
    xml.append(f'<row r="{ri}">{"".join(cells)}</row>')
H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
with zipfile.ZipFile('Discipline_Document_Variables.xlsx', 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', H + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>')
    z.writestr('_rels/.rels', H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    z.writestr('xl/workbook.xml', H + '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Variables" sheetId="1" r:id="rId1"/></sheets></workbook>')
    z.writestr('xl/_rels/workbook.xml.rels', H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
    z.writestr('xl/worksheets/sheet1.xml', H + '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>' + ''.join(xml) + '</sheetData></worksheet>')

# ---- position attribution
PC = {'SUST': 'Sustainable', 'UNSUST': 'Unsustainable', 'COND': 'Conditional sustainability', 'MIX': 'Unclear or mixed'}
STOP = {'dr', 'professor', 'prof', 'mr', 'ms', 'the', 'caption', 'wording', 'captions', 'unnamed', 'unidentified', 'host', 'first',
        'name', 'only', 'speaker', 'speakers', 'moderator', 'chair', 'presenter', 'narrator', 'and', 'of', 'a', 'for', 'commentator', 'reporter'}
def toks(n):
    return [t for t in re.findall(r"[A-Za-z][A-Za-z'\-]+", re.sub(r"\(.*?\)", "", n)) if t.lower() not in STOP and len(t) > 2]
manual = {}
for l in open('Speaker_Discipline_Sources/position_attribution.txt'):
    if l.startswith('#') or not l.strip(): continue
    r, first, idx, method, note = l.rstrip('\n').split('|')
    manual[(r, first)] = (idx, method, note)
segs = []; unattributed = []; long = []
DEC = es.decisions(set(rec2doc))
latest = {}   # a correction batch can repeat a passage and position; count it once, from the latest batch
for d in DEC:
    for k in PC:
        if k in d['codes']: latest[(d['record'], d['first'], d['last'], k)] = d['batch']
for d in DEC:
        f, p = d['batch'], [d['record'], d['first'], d['last'], ' '.join(sorted(d['codes'])), d['rationale']]
        for k, v in PC.items():
            if k not in d['codes'] or latest[(p[0], p[1], p[2], k)] != f: continue
            r = p[0]; cands = byrec[r]
            if r not in rec2doc: continue   # record not in the scientist-only project
            hits = [o for o in cands if any(re.search(r'\b' + re.escape(t) + r'\b', p[4]) for t in toks(o['speaker_entry']))]
            if (r, p[1]) in manual:
                idx, method, note = manual[(r, p[1])]
                who = [] if idx == '-' else [cands[int(i)] for i in idx.split('+')]
            elif len(cands) == 1:
                who, method, note = cands, 'single', 'only speaker listed for the record'
            elif len(hits) == 1:
                who, method, note = hits, 'named', 'speaker named in the coding rationale'
            else:
                unattributed.append(f'{r}|{p[1]}|{p[4][:110]}'); continue
            segs.append(dict(batch=f, shortlist_no=r, document_name=rec2doc[r], first=p[1], last=p[2], position=v,
                             speaker='; '.join(o['speaker_entry'] for o in who) or 'Unresolved',
                             discipline_group='; '.join(o['discipline_group'] for o in who) or 'Unresolved',
                             role_type='; '.join(o['role_type'] for o in who),
                             person_key='; '.join(o['person_key'] for o in who), method=method, note=note, rationale=p[4]))
            for o in who or [dict(person_key='', speaker_entry='Unresolved', discipline_group='Unresolved', role_type='')]:
                long.append(dict(batch=f, shortlist_no=r, first=p[1], last=p[2], position=v, shared=len(who), person_key=o['person_key'],
                                 speaker=o['speaker_entry'], discipline_group=o['discipline_group'], canonical_group=o.get('canonical_group', 'Unresolved'), role_type=o['role_type'], method=method))
if unattributed:
    raise SystemExit('unattributed position segments:\n' + '\n'.join(unattributed))
with open('Position_Speaker_Attribution.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(segs[0]), lineterminator='\n'); w.writeheader(); w.writerows(segs)
# One row per statement and speaker, so each person keeps their own group and role. Consumers read this file.
with open('Statement_Speakers.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(long[0]), lineterminator='\n'); w.writeheader(); w.writerows(long)
for r_, n_, g_, ro_ in [('117', 'row225:richard', 'Field not stated', 'Host/journalist/presenter'), ('117', 'gillam sanchez', 'Physical/nuclear', 'Advocate/activist'),
                         ('116', 'ram prasad prajapati', 'Physical/nuclear', 'Academic/researcher'), ('116', 'suraj kumar sinha', 'Physical/nuclear', 'Academic/researcher')]:
    assert any(x['shortlist_no'] == r_ and x['person_key'] == n_ and x['discipline_group'] == g_ and x['role_type'] == ro_ for x in long), (r_, n_)

# ---- report
out = []
def table(head, rows):
    out.append('| ' + ' | '.join(head) + ' |'); out.append('|' + '---|' * len(head))
    for r in rows: out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    out.append('')
posdoc = collections.defaultdict(set)
for d, cn, a, b in cod:
    if cn in POS: posdoc[rec(d)].add(cn)
out.append('# Discipline analysis: continuation corpus\n')
out.append('Generated by `Speaker_Discipline_Sources/discipline_analysis.py` from the MAXQDA project (read-only), `Speaker_Disciplines.csv` and the coding decision files. Counts are documents or segments as labelled; no statistical tests are applied because the scientist groups are very small.\n')
out.append(f'**Coding base.** The saved project holds {len(cod_all):,} codings (inventory). Keyword-pass codings (matched one by one to `RST_Review/Coding_ledger_all_imported.csv`) stay where they lie inside a contextual passage of the same code; the {len(cod_all) - len(cod):,} that no contextual passage confirmed are left out of every table below, which use the {len(cod):,} contextually assessed codings. Position decisions come from the effective decision stream: the first, unnumbered batch, then the numbered batches, with batch 106 replacing batches 92 to 96 for records 316 to 320.\n')
out.append('## 1. Position by discipline group (documents)\n')
out.append('A document counts in a group if at least one speaker in it belongs to that group. A document can count in several groups, and its position codes may come from a different speaker; section 4 attributes positions to speakers.\n')
rows = []
for g in REPORT + ['All documents']:
    R = [r for r in records if g == 'All documents' or g in grp[r]]
    rows.append([g, len(R), sum(1 for r in R if posdoc[r])] + [sum(1 for r in R if p in posdoc[r]) for p in POS])
table(['Group', 'Documents', 'With any position'] + POS, rows)
out.append('By `scientist_groups_present` (the MAXQDA document variable):\n')
kk = collections.Counter(key(r) for r in records)
table(['scientist_groups_present', 'Documents', 'With any position'] + POS,
      [[k, n, sum(1 for r in records if key(r) == k and posdoc[r])] + [sum(1 for r in records if key(r) == k and p in posdoc[r]) for p in POS]
       for k, n in kk.most_common()])
out.append('## 2. Reason, evidence and legitimation codes by group\n')
docc = collections.defaultdict(set)
for d, cn, a, b in cod: docc[rec(d)].add(cn)
cols = [('Physical/nuclear', lambda r: 'Physical/nuclear' in grp[r]), ('Climate or Biological/ecological', lambda r: bool(grp[r] & {'Climate', 'Biological/ecological'})),
        ('Interdisciplinary', lambda r: 'Interdisciplinary' in grp[r]), ('Other field', lambda r: 'Other field' in grp[r])]
sets = [(n, [r for r in records if f(r)]) for n, f in cols]
out.append('Unit: documents. Each cell is the percentage of documents in the group (n in the header) that contain the code at least once; a document counts in every group present among its speakers, and any speaker in it can contribute the code.\n')
table(['Code'] + [f'{n} (n={len(s)})' for n, s in sets], [[cn] + [f'{100 * sum(1 for r in s if cn in docc[r]) / len(s):.0f}%' for _, s in sets] for cn in OTHER])
bydoc = collections.defaultdict(list)
for d, cn, a, b in cod: bydoc[d].append((cn, a, b))
# Each position coding belongs to one statement: the decision whose passage text begins with the coding's text.
# A passage is a scientist's when at least one speaker of its statement is in a scientist group.
import glob
preview = {i: (t or '') for i, t, _ in c.execute('SELECT ID, Preview, max(TID) FROM Codings GROUP BY ID')}
replaced = {o for olds in es.REPLACES.values() for o in olds}
asg = collections.defaultdict(list)
for fn in glob.glob('Contextual_Review*/Contextual_Assignments.csv'):
    if fn.split('/')[0] in replaced: continue
    for a_ in csv.DictReader(open(fn, encoding='utf-8-sig')):
        if a_['code'] in POS: asg[(a_['shortlist_no'], a_['code'])].append((fn.split('/')[0], a_['first_cue'], a_['last_cue'], es._norm(a_['text'])))
stmt_speakers = collections.defaultdict(list)
for x in long: stmt_speakers[(x['batch'], x['shortlist_no'], x['first'], x['last'], x['position'])].append(x)
analytic_ids = {x['id'] for x in es.analytic(native)}
sci_passage = set(); passage_stmt = {}
for x in native:
    if x['code'] not in POS or x['id'] not in analytic_ids: continue
    t = es._norm(preview[x['id']])
    hits = [k for k in ((b_, x['record'], f_, l_, x['code']) for b_, f_, l_, tx in asg[(x['record'], x['code'])] if t[:60] in tx or tx[:60] in t) if k in stmt_speakers]
    if len(hits) != 1: raise SystemExit(f"position coding {x['id']} (record {x['record']}) matches {len(hits)} statements")
    passage_stmt[(x['doc'], x['code'], x['start'], x['end'])] = hits[0]
    if any(s_['canonical_group'] in SCI for s_ in stmt_speakers[hits[0]]): sci_passage.add((x['doc'], x['code'], x['start'], x['end']))
def overlaps(keep):
    ov_ = collections.defaultdict(collections.Counter); seg_ = collections.Counter()
    for d, L in bydoc.items():
        for p, a, b in L:
            if p not in POS or not keep((d, p, a, b)): continue
            seg_[p] += 1
            for cn in {cn for cn, x, y in L if cn in OTHER and x < b and y > a}: ov_[p][cn] += 1
    return ov_, seg_
ov_all, seg_all = overlaps(lambda k: True)            # every position passage, any speaker
ov, seg = overlaps(lambda k: k in sci_passage)        # reported: passages by scientists only
out.append(f'Unit: MAXQDA position segments by scientists ({sum(seg.values())} of the {sum(seg_all.values())} position segments; the rest are by speakers with no stated field, in law, ethics or history, or not resolved). Each cell is the percentage of these segments (n in the header) whose text range overlaps the code at least once.\n')
table(['Code'] + [f'{p} (n={seg[p]})' for p in POS], [[cn] + [f'{100 * ov[p][cn] / seg[p]:.0f}%' for p in POS] for cn in OTHER])
out.append('## 3. Speaker discipline review\n')
inproj = [o for o in spk if o['shortlist_no'] in rec2doc]   # speakers in documents of the project only
pk = {o['person_key']: o['canonical_group'] for o in inproj}
cnt = collections.Counter(pk.values())
out.append(f'Unit: people (person_key), each counted once under their canonical group: the field stated or verified for that person, carried to videos where it is not stated (`canonical_basis` in `Speaker_Disciplines.csv`; checks in `Speaker_Discipline_Sources/identity_review.csv`). Records: documents with at least one speaker in the group. {len(pk)} distinct people; the groups sum to {sum(cnt.values())}.\n')
table(['Group', 'Unique persons', 'Records'], [[g, cnt[g], len({o['shortlist_no'] for o in inproj if o['canonical_group'] == g})] for g in REPORT])
out.append(f"{cnt['Non-science field']} people in law, ethics or history are not scientists and are not listed.\n")
rev = [o for o in spk if o['needs_review']]
if rev: out.append(f'{len(rev)} rows still need review: ' + '; '.join(f"record {o['shortlist_no']} {o['speaker_entry']} ({o['field_evidence']})" for o in rev) + '.\n')
out.append('## 4. Position segments attributed to speakers\n')
mc = collections.Counter(s['method'] for s in segs)
out.append(f"{len(segs)} position decisions (from the coding decision files) were attributed: " + ', '.join(f'{k} {v}' for k, v in mc.most_common()) +
           '. Methods: single = the only listed speaker; named = the rationale names the speaker; role = the rationale describes the speaker by a role that matches one listed speaker; context = the captions before the segment introduce or address the speaker; multi = several speakers share the segment; unresolved = not settled from captions.\n')
rows = []
for g in SCI:
    mine = [x for x in long if x['canonical_group'] == g]   # one row per statement and speaker, person's canonical group
    st = lambda p: {(x['batch'], x['shortlist_no'], x['first'], x['last']) for x in mine if x['position'] == p}
    ppl = lambda p: len({x['person_key'] for x in mine if x['position'] == p and x['person_key']})
    rows.append([g, len({(x['batch'], x['shortlist_no'], x['first'], x['last'], x['position']) for x in mine})] + [f"{len(st(p))} ({ppl(p)})" for p in POS])
out.append('Unit: position decisions (statements), by each attributed speaker\'s canonical group, with the number of different speakers in brackets. A statement shared by two speakers counts once in each of their groups.\n')
table(['Speaker group', 'Segments'] + POS, rows)
nst = lambda g: len({(x['batch'], x['shortlist_no'], x['first'], x['last'], x['position']) for x in long if x['canonical_group'] == g})
out.append(f"Not listed: {nst('Field not stated')} statements by speakers with no stated field, {nst('Unresolved')} with no resolved speaker and {nst('Non-science field')} by speakers in law, ethics or history.\n")
sci = [s for s in segs if set(s['discipline_group'].split('; ')) & set(SCI)]
out.append('Segments attributed to speakers in the scientist groups:\n')
table(['Record', 'Stamp', 'Position', 'Speaker', 'Group', 'Method'], [[s['shortlist_no'], s['first'], s['position'], s['speaker'], s['discipline_group'], s['method']] for s in sci])
dbpos = collections.Counter((rec(d), cn) for d, cn, a, b in cod if cn in POS)
dec = collections.Counter((s['shortlist_no'], s['position']) for s in segs)
diff = sorted(((k, dec[k], dbpos[k]) for k in set(dec) | set(dbpos) if dec[k] != dbpos[k]), key=lambda x: int(x[0][0]))
out.append('Decision rows and MAXQDA position codings differ for these record and code pairs (decision rows, codings), usually because adjacent decisions were merged into one coding or a coding came from an earlier route: ' +
           '; '.join(f'{k[0]} {k[1]} ({a}, {b})' for k, a, b in diff) + '.\n')
Path('Discipline_Analysis.md').write_text('\n'.join(out))
print(len(segs), 'segments;', dict(mc))
