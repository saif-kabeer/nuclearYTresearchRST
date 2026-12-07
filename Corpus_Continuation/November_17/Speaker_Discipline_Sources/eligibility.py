"""Eligibility of each document for the scientist-only corpus (rules in agents.md, Eligibility).

A document is eligible when at least one verified scientist discusses nuclear sustainability
in their own words. Reads Speaker_Disciplines.csv, Position_Speaker_Attribution.csv, every
Contextual_Review*/decisions.psv and manual decisions in eligibility_manual.psv
(shortlist_no|decision|scientist|cue|reason). Writes Eligibility_Rescreen.csv and
Eligibility_Rescreen_Review_Queue.csv (documents that need a caption check). Eligibility_300.csv is the historical
screening of the first 300 documents (226 / 74) and is never overwritten; the final manifest is final_eligibility.py.

Run from November_17: python3 Speaker_Discipline_Sources/eligibility.py
"""
import csv, collections, glob, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
SCI = {'Physical/nuclear', 'Climate', 'Biological/ecological', 'Interdisciplinary', 'Other field'}
# Other-field people whose field is not a science: law and the humanities.
NOT_SCIENCE = re.compile(r'(?i)\b(law|legal|counsel|philosoph|ethics|history)\b')


def qualifies(r):
    if r['discipline_group'] not in SCI:
        return False
    if r['discipline_group'] == 'Other field' and NOT_SCIENCE.search(r['field_evidence'] or ''):
        return False
    return True


def surname(name):
    name = re.sub(r"\(.*?\)", '', name)
    name = re.sub(r"(?i)^(dr|professor|prof|mr|ms|mrs|commissioner|governor|ambassador)\.? ", '', name.strip())
    parts = [p for p in re.split(r'[\s,;]+', name) if p]
    return parts[-1].lower() if parts and not re.match(r'(?i)unnamed|unidentified|host', name) else ''


speakers = collections.defaultdict(list)
for r in csv.DictReader(open(BASE / 'Speaker_Disciplines.csv', encoding='utf-8')):
    speakers[r['shortlist_no'].lstrip('0')].append(r)

passages = collections.defaultdict(list)          # doc -> [(first, last, codes, rationale)]
for f in sorted(glob.glob(str(BASE / 'Contextual_Review*' / 'decisions.psv'))):
    for line in open(f, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('|')
        if len(p) >= 5 and not p[4].startswith('Speaker affiliation'):   # affiliation codings name every speaker
            passages[p[0].lstrip('0')].append((p[1], p[2], p[3], p[4]))

attrib = collections.defaultdict(list)
for r in csv.DictReader(open(BASE / 'Position_Speaker_Attribution.csv', encoding='utf-8')):
    attrib[r['shortlist_no'].lstrip('0')].append(r)

manual = {}
mpath = HERE / 'eligibility_manual.psv'
if mpath.exists():
    for line in open(mpath, encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            d, dec, sci, cue, why = line.rstrip('\n').split('|', 4)
            manual[d.lstrip('0')] = (dec, sci, cue, why)

rows, queue = [], []
for doc in sorted(speakers, key=int):
    sp = speakers[doc]
    sci = [r for r in sp if qualifies(r)]
    names = '; '.join(sorted({r['speaker_entry'] for r in sci}))
    groups = '; '.join(sorted({r['discipline_group'] for r in sci}))
    base = dict(shortlist_no=doc, video_id=sp[0]['video_id'], scientists=names, groups=groups)
    if doc in manual:
        dec, who, cue, why = manual[doc]
        rows.append(dict(base, decision=dec, method='caption check', evidence_cue=cue, reason=why))
        continue
    if not sci:
        rows.append(dict(base, decision='Not eligible', method='speaker verification', evidence_cue='',
                         reason='no speaker verified as a scientist'))
        continue
    coded = passages.get(doc, [])
    if not coded:
        rows.append(dict(base, decision='Not eligible', method='coding', evidence_cue='',
                         reason='no contextual passage coded in this document'))
        continue
    found = None
    if len(sp) == 1:                                  # the scientist is the only speaker
        found = ('sole speaker', coded[0][0], 'every coded passage is by the only speaker')
    if not found:
        sci_names = {r['speaker_entry'] for r in sci}
        for a in attrib.get(doc, []):
            if a['speaker'] in sci_names and a['method'] in ('named', 'single'):
                found = ('position attribution', a['first'], f"position passage attributed to {a['speaker']}")
                break
    if not found:
        keys = {surname(r['speaker_entry']) for r in sci} - {''}
        for first, last, codes, why in coded:
            if re.search(r'(?i)introduc', why):          # introductions by others are not the scientist's own words
                continue
            hit = [k for k in keys if re.match(rf'(?:\w+ ){{0,2}}{re.escape(k)}\b', why, re.I)]   # the scientist is the subject
            if hit:
                found = ('named in coded passage', first, f'coding rationale names {hit[0]}')
                break
    if found:
        rows.append(dict(base, decision='Eligible', method=found[0], evidence_cue=found[1], reason=found[2]))
    else:
        rows.append(dict(base, decision='Review', method='', evidence_cue='', reason='scientist present; own-words passage not yet confirmed'))
        queue.append(dict(base, speakers='; '.join(r['speaker_entry'] for r in sp), coded_passages=len(coded)))

cols = ['shortlist_no', 'video_id', 'decision', 'method', 'evidence_cue', 'scientists', 'groups', 'reason']
with open(BASE / 'Eligibility_Rescreen.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
with open(BASE / 'Eligibility_Rescreen_Review_Queue.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['shortlist_no', 'video_id', 'scientists', 'groups', 'speakers', 'coded_passages'], lineterminator='\n')
    w.writeheader(); w.writerows(queue)
c = collections.Counter(r['decision'] for r in rows)
print(len(rows), 'documents:', dict(c))
print('eligible by method:', dict(collections.Counter(r['method'] for r in rows if r['decision'] == 'Eligible')))
print('not eligible by reason:', dict(collections.Counter(r['reason'] for r in rows if r['decision'] == 'Not eligible')))
