"""Build Final_Corpus_300.csv (one row per document in the scientist-only project) and check every record.

Run from Corpus_Continuation/November_17. Fails if a record has no verified scientist, an external-profile
row lacks its URL or video link, or no evidence cue is recorded.
"""
import collections, csv, re, sqlite3, sys

con = sqlite3.connect('file:Nuclear_Sustainability_Scientists_300.mqda?mode=ro&immutable=1', uri=True)
docs = {i: n for i, n, _ in con.execute('SELECT ID, Name, max(TID) FROM Texts GROUP BY ID')}
cnt = collections.Counter(t for (t,) in con.execute(
    'SELECT TextID FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) '
    'WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)'))
status = {r['video_id']: r for r in csv.DictReader(open('corpus_status.csv', encoding='utf-8-sig'))}
elig = {r['shortlist_no']: r for r in csv.DictReader(open('Eligibility_300.csv', encoding='utf-8-sig'))}
sel = {r['shortlist_no']: r for r in csv.DictReader(open('Replacement_Import/replacement_selection.csv', encoding='utf-8-sig'))}
spk = collections.defaultdict(list)
for o in csv.DictReader(open('Speaker_Disciplines.csv')): spk[o['shortlist_no']].append(o)
SCI = {'Physical/nuclear', 'Climate', 'Biological/ecological', 'Interdisciplinary', 'Other field'}

rows, gaps = [], []
for i, name in docs.items():
    vid = next(v for v in status if v in name)
    s = status[vid]; n = s['shortlist_no']
    sci = [o for o in spk[n] if o['discipline_group'] in SCI]
    if not sci: gaps.append(f'{n}: no scientist row')
    for o in sci:
        if o['confidence'] == 'External profile' and not (o['profile_url'] and o['video_link']):
            gaps.append(f"{n}: {o['speaker_entry']} external profile without URL or video link")
    if n in sel:
        source = 'Replacement (321-455)'
        m = re.search(r'evidence (B\d+)', sel[n]['reason']); cue = m[1] if m else ''
    else:
        source = 'Extension draw (301-320)' if int(n) > 300 else 'Original shortlist'
        e = elig.get(n)
        if not e or e['decision'] != 'Eligible': gaps.append(f'{n}: not marked Eligible in Eligibility_300.csv')
        cue = e['evidence_cue'] if e else ''
    if not cue: gaps.append(f'{n}: no evidence cue')
    rows.append(dict(
        shortlist_no=n, video_id=vid, title=s['title'], channel=s['channel'], video_url=s['video_url'],
        published_date=s['published_date'], source=source,
        verified_scientists='; '.join(dict.fromkeys(o['speaker_entry'] for o in sci)),
        scientist_groups='; '.join(sorted({o['discipline_group'] for o in sci})),
        verification='; '.join(sorted({o['confidence'] for o in sci})),
        profile_urls=' '.join(dict.fromkeys(o['profile_url'] for o in sci if o['profile_url'])),
        evidence_cue=cue, maxqda_document=name, codings=cnt[i]))
rows.sort(key=lambda r: int(r['shortlist_no']))
with open('Final_Corpus_300.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'records;', collections.Counter(r['source'] for r in rows), 'codings', sum(r['codings'] for r in rows))
if gaps: sys.exit('gaps:\n' + '\n'.join(gaps))
print('gap check: none')
