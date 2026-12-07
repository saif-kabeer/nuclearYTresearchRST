"""Build Final_Corpus_300.csv (one row per document in the scientist-only project) and check every record.

Run from Corpus_Continuation/November_17 after final_eligibility.py. Scientists, cues and credential URLs come from
Eligibility_Final_300.csv and Evidence_Ledger.csv (claimant of the qualifying cue first; names as documented, with the
caption wording in brackets where it differs). codings is the saved MAXQDA inventory per document.
Fails if a record has no verified scientist, a profile-based row lacks its credential URL, or no evidence cue resolves.
"""
import collections, csv, re, sqlite3, sys

con = sqlite3.connect('file:Nuclear_Sustainability_Scientists_300.mqda?mode=ro&immutable=1', uri=True)
docs = {i: n for i, n, _ in con.execute('SELECT ID, Name, max(TID) FROM Texts GROUP BY ID')}
cnt = collections.Counter(t for (t,) in con.execute(
    'SELECT TextID FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) '
    'WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)'))
status = {r['video_id']: r for r in csv.DictReader(open('corpus_status.csv', encoding='utf-8-sig'))}
elig = {r['shortlist_no']: r for r in csv.DictReader(open('Eligibility_Final_300.csv', encoding='utf-8'))}
led = collections.defaultdict(list)
for o in csv.DictReader(open('Evidence_Ledger.csv', encoding='utf-8')): led[o['shortlist_no']].append(o)
SRC = {'Retained': None, 'Replacement': 'Replacement (321-455)'}

rows, gaps = [], []
for i, name in docs.items():
    vid = next(v for v in status if v in name)
    s = status[vid]; n = s['shortlist_no']; e = elig.get(n); L = led[n]
    if not L: gaps.append(f'{n}: no scientist row')
    for o in L:
        if o['confidence'] in ('External profile', 'Verified profile') and not o['credential_url']:
            gaps.append(f"{n}: {o['name_as_captioned']} profile without credential URL")
    if not e or e['cue_resolves'] != 'yes': gaps.append(f'{n}: no resolving evidence cue')
    source = SRC[e['source']] or ('Extension draw (301-320)' if int(n) > 300 else 'Original shortlist')
    bare = lambda n: re.sub(r'^(Dr|Professor|Prof)\.? ', '', n)
    label = lambda o: o['name_as_captioned'] if bare(o['name_as_captioned']).startswith(bare(o['canonical_name'])) else f"{o['canonical_name']} (captions: {o['name_as_captioned']})"
    rows.append(dict(
        shortlist_no=n, video_id=vid, title=s['title'], channel=s['channel'], video_url=s['video_url'],
        published_date=s['published_date'], source=source,
        verified_scientists='; '.join(dict.fromkeys(label(o) for o in L)),
        scientist_groups='; '.join(sorted({o['group'] for o in L})),
        verification='; '.join(sorted({o['confidence'] for o in L})),
        profile_urls=' '.join(dict.fromkeys(o['credential_url'] for o in L if o['credential_url'])),
        evidence_cue=e['evidence_cue'], maxqda_document=name, codings=cnt[i]))
rows.sort(key=lambda r: int(r['shortlist_no']))
with open('Final_Corpus_300.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'records;', collections.Counter(r['source'] for r in rows), 'codings', sum(r['codings'] for r in rows))
if gaps: sys.exit('gaps:\n' + '\n'.join(gaps))
print('gap check: none')
