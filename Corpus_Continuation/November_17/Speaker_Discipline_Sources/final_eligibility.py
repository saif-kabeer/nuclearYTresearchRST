"""Final eligibility manifest for the 300 documents in the scientist-only project, rebuilt from the recorded decisions.

Run from Corpus_Continuation/November_17:  python3 Speaker_Discipline_Sources/final_eligibility.py

Sources (read only):
- Eligibility_300.csv: the historical screening of the first 300 documents (226 Eligible, 74 Not eligible). Kept as it is;
  eligibility.py now writes its re-screens to Eligibility_Rescreen.csv instead.
- Replacement_Import/replacement_selection.csv: the reviewed decision for each of the 74 replacements.
- The effective decision stream (effective_stream.py) and Speaker_Disciplines.csv.

A person counts as a scientist in a video when their field is stated or verified there, or when it is verified in
another video and this video names the same person (canonical_group; checks in identity_review.csv).

Writes
- Credential_Review.csv: credential URLs that did not load in the 7 Dec 2026 access check, with the records that use them.
- Eligibility_Final_300.csv: one row per final video, joined by video ID, with the qualifying cue and the scientist who makes it.
- Evidence_Ledger.csv: one row per person per final video: the claimant of the qualifying cue, then other verified scientists.
- Eligibility_Final_Review.csv: rows whose evidence needs a human check. Corpus membership is never changed here.
Stops if the manifest is not 300 unique videos (226 retained, 74 replacements) or does not match the project.
"""
import collections, csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import effective_stream as es

SCI = {'Physical/nuclear', 'Climate', 'Biological/ecological', 'Interdisciplinary', 'Other field'}
docs, doc_rec, _ = es.project()
project = {r: n for i, r in doc_rec.items() for n in [docs[i]]}
status = {r['shortlist_no']: r for r in csv.DictReader(open('corpus_status.csv', encoding='utf-8-sig'))}
hist = {r['shortlist_no']: r for r in csv.DictReader(open('Eligibility_300.csv', encoding='utf-8-sig'))}
repl = {r['shortlist_no']: r for r in csv.DictReader(open('Replacement_Import/replacement_selection.csv', encoding='utf-8-sig'))}
spk = collections.defaultdict(list)
for o in csv.DictReader(open('Speaker_Disciplines.csv')): spk[o['shortlist_no']].append(o)
dec = collections.defaultdict(list)
for d in es.decisions(set(project)): dec[d['record']].append(d)
snap = {r[0]: r for r in json.load(open('../speakers_snapshot.json'))['values'][1:] if r}
# Verified in the live-source check (7 Dec 2026): sources that tie the person to this video.
VIDEO_SOURCE = {('1', 'SP001'): 'Earlier verified profile SP001 (speakers_snapshot.json); ANS names Tyler Folse as a nuclear engineer but does not name the channel',
                ('360', 'SP006'): 'https://startalkmedia.com/show/solving-ais-energy-problem-with-kathryn-huff/ (names Kathryn Huff as the guest, a nuclear engineer)',
                ('332', 'ialenti'): "Captions give a social scientist at DOE's Office of Integrated Waste Management; https://www.humboldt.edu/environmental-studies/vincent-ialenti gives the same DOE consent-based siting work"}
CREDENTIAL = {('332', 'ialenti'): 'https://www.humboldt.edu/environmental-studies/vincent-ialenti'}
# Claimant settled by matching the role in the cue passage to one listed scientist's stated role (checked 7 Dec 2026).
ROLE_MATCH = {'52': ('spencer wheatley', "'risk researcher' = risk researcher at ETH Zurich"),
              '69': ('amory lovins', "'the physicist' = physicist, RMI co-founder"),
              '132': ('grace stanky', "'Stanke' = Grace Stanky (caption wording)"),
              '137': ("kieran o'brien", "first speaker on system adequacy and grid alerts = former grid operator managing director"),
              '138': ('fahid majidi', "'laboratory director' = director of an EM national laboratory"),
              '171': ('douglas bowen', "presenter on criticality safety work at Paducah, Los Alamos and ORNL = ORNL speaker; Krahn chairs"),
              '191': ('magwood', "'NEA director general' = Bill Magwood, Director-General of the OECD NEA"),
              '193': ('row347:patricia', "'national laboratory speaker' = national laboratory programme director"),
              '198': ('martin king; paul roberts', "'guests' = both start-up engineers (shared passage)"),
              '236': ('jennifer yule', "'industry institute vice president' = Jennifer Yule"),
              '237': ('kevin quinlan', "'NRC meteorologist' = Kevin Quinlan"),
              '238': ('lyman', "'advocacy panellist' = director at a science advocacy organisation"),
              '264': ('franovich', "'NRC risk director' = NRC director of risk assessment")}
AUDIO = {'1': 'Audio checked 7 Dec 2026: supports the sequence of resource-duration scenarios; the transcript garbles a reserve term and drops the unit after 90. Check before quoting.',
         '117': 'Audio checked 7 Dec 2026: 0:02-0:32 introduces Richard as host and Sanchez as a nuclear engineer in Barcelona. Turn boundaries in 7:25-8:45 and the spelling of his name need review.',
         '360': 'Audio checked 7 Dec 2026: 3:36-4:19 supports B25; the transcript garbles the mortality unit. Check before quoting.'}


def carried_url(o):
    """Profile URL from the record where a carried field was verified."""
    if o['canonical_basis'] == 'this video': return ''
    src = o['canonical_basis'].rsplit(' ', 1)[-1]
    return next((x['profile_url'] for x in spk[src] if x['person_key'] == o['person_key'] and x['profile_url']), '')


def num(c):
    m = re.fullmatch(r'([A-Z])(\d+)', c or '')
    return (m[1], int(m[2])) if m else None


def resolves(r, cue):
    """The cue names a passage in the effective decision stream for this record."""
    q = num(cue)
    for d in dec[r]:
        a, z = num(d['first']), num(d['last'])
        if d['first'] == cue or (q and a and z and a[0] == q[0] == z[0] and a[1] <= q[1] <= z[1]):
            return True
    return False


def passage(r, cue):
    q = num(cue)
    return ' '.join(d['rationale'] for d in dec[r] if d['first'] == cue or (q and num(d['first']) and num(d['last']) and num(d['first'])[0] == q[0] and num(d['first'])[1] <= q[1] <= num(d['last'])[1]))


def surname(n):
    n = re.sub(r'\(.*?\)', '', n); parts = re.findall(r"[A-Za-z][A-Za-z'\-]+", n)
    parts = [p for p in parts if p.lower() not in {'dr', 'professor', 'prof', 'mr', 'ms', 'mrs'}]
    return parts[-1].lower() if parts else ''


def canonical(o):
    """Documented name where the verified-profile snapshot holds one; otherwise the name as recorded."""
    if re.fullmatch(r'SP0\d\d', o['person_key']) and o['person_key'] in snap: return snap[o['person_key']][1]
    return o['speaker_entry']


rows, ledger, review = [], [], []
for r in sorted(project, key=int):
    vid = status[r]['video_id']
    if vid not in project[r]: sys.exit(f'{r}: video ID {vid} not in document name {project[r]}')
    sci = [o for o in spk[r] if o['canonical_group'] in SCI]   # person's field; evidence in this video kept in the ledger
    if r in repl:
        source = 'Replacement'
        m = re.search(r'evidence (\S+)$', repl[r]['reason']); cue = m[1] if m else ''
        names = re.search(r'\((.*?)\)', repl[r]['reason'])[1].split('; ')
        basis = 'replacement_selection.csv: ' + repl[r]['reason']
    else:
        h = hist.get(r)
        if not h or h['decision'] != 'Eligible': sys.exit(f'{r}: retained document is not Eligible in Eligibility_300.csv')
        source = 'Retained'
        cue, names, basis = h['evidence_cue'], h['scientists'].split('; '), f"Eligibility_300.csv: {h['method']}; {h['reason']}"
    text = passage(r, cue)
    named_in_cue = [o for o in sci if surname(o['speaker_entry']) and re.search(r'\b' + re.escape(surname(o['speaker_entry'])) + r'\b', text, re.I)]
    listed = [o for o in sci if any(surname(n) == surname(o['speaker_entry']) or n == o['speaker_entry'] for n in names)]
    if r in ROLE_MATCH:
        ks = ROLE_MATCH[r][0].split('; '); claim, how = [o for o in sci if o['person_key'] in ks], 'role in the cue passage: ' + ROLE_MATCH[r][1]
        assert len(claim) == len(ks), r
    elif len(sci) == 1: claim, how = sci, 'only verified scientist in the video'
    elif len(named_in_cue) == 1: claim, how = named_in_cue, 'named in the cue passage'
    elif len(listed) == 1: claim, how = listed, 'named in the eligibility decision'
    else: claim, how = (named_in_cue or listed), 'several candidates; needs a check'
    flags = []
    if not cue: flags.append('no evidence cue')
    elif not resolves(r, cue): flags.append(f'cue {cue} not found in the effective decision stream')
    if not claim: flags.append('no verified scientist matches the decision')
    if how.startswith('several'): flags.append('claimant not settled: ' + '; '.join(o['speaker_entry'] for o in claim))
    for o in claim:
        if o['confidence'] in ('External profile', 'Verified profile') and not (o['profile_url'] or CREDENTIAL.get((r, o['person_key']))):
            flags.append(f"{o['speaker_entry']}: no credential URL")
    if r in AUDIO: flags.append('audio: ' + AUDIO[r])
    rows.append(dict(shortlist_no=r, video_id=vid, source=source, evidence_cue=cue, cue_resolves='yes' if cue and resolves(r, cue) else 'no',
                     claimant='; '.join(canonical(o) for o in claim), claimant_basis=how,
                     claimant_groups='; '.join(dict.fromkeys(o['canonical_group'] for o in claim)),
                     other_verified_scientists='; '.join(dict.fromkeys(canonical(o) for o in sci if o not in claim)),
                     decision_basis=basis, review='; '.join(flags)))
    for role, os_ in (('claimant', claim), ('other verified scientist', [o for o in sci if o not in claim])):
        for o in os_:
            ledger.append(dict(shortlist_no=r, video_id=vid, role=role, cue=cue if role == 'claimant' else '', person_key=o['person_key'],
                               canonical_name=canonical(o), name_as_captioned=o['speaker_entry'], group=o['canonical_group'],
                               evidence_in_video=o['discipline_group'],
                               confidence=o['confidence'] if o['canonical_basis'] == 'this video' else o['canonical_basis'].capitalize(),
                               credential_url=CREDENTIAL.get((r, o['person_key'])) or o['profile_url'] or carried_url(o),
                               video_link=VIDEO_SOURCE.get((r, o['person_key'])) or o['video_link'] or o['basis'],
                               degree_or_role=o['degree_or_role'] or o['field_evidence']))
    if flags: review.append(dict(shortlist_no=r, video_id=vid, cue=cue, issue='; '.join(flags)))

c = collections.Counter(x['source'] for x in rows)
assert len(rows) == 300 and len({x['video_id'] for x in rows}) == 300, len(rows)
assert c == {'Retained': 226, 'Replacement': 74}, c
for f, data in (('Eligibility_Final_300.csv', rows), ('Evidence_Ledger.csv', ledger), ('Eligibility_Final_Review.csv', review)):
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(data[0]), lineterminator='\n'); w.writeheader(); w.writerows(data)
TSV = Path(__file__).parent / 'credential_access_check.tsv'   # HTTP access check of recorded credential URLs, 7 Dec 2026
if TSV.exists():
    chk = {r['Recorded credential URL']: r['HTTP result'] for r in csv.DictReader(open(TSV), delimiter='\t')}
    bad = collections.defaultdict(set)
    for o in ledger:
        if chk.get(o['credential_url'], '200') != '200': bad[(o['credential_url'], chk[o['credential_url']], o['canonical_name'])].add(o['shortlist_no'])
    with open('Credential_Review.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(['credential_url', 'access_check', 'person', 'records', 'note'])
        for (u, h, n), rs in sorted(bad.items(), key=lambda x: x[0][2]):
            w.writerow([u, h, n, ' '.join(sorted(rs, key=int)), 'Reachability only; the credential is not in doubt until its institution is checked'])
    print(len(bad), 'credential URLs to recheck')
print(len(rows), 'videos', dict(c), '|', len(ledger), 'evidence rows |', len(review), 'for review')
print(collections.Counter(x['claimant_basis'].split(':')[0] for x in rows))
