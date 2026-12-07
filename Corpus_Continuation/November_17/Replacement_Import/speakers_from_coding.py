"""Rebuild the replacement rows (records 321+) of Speaker_Affiliations.csv from the
'Speaker affiliation.' entries in the replacement batches' decisions.psv files.
Run from November_17: python3 Replacement_Import/speakers_from_coding.py
"""
import csv, glob, re
AFF = {'ACAD': 'Academic or research institution', 'IND': 'Industry or commercial organisation', 'GOV': 'Government agency or regulator',
       'NGO': 'Advocacy group, NGO or think tank', 'MEDIA': 'Media or journalist', 'INDEP': 'Independent communicator',
       'POL': 'Politician or party official', 'UNID': 'Unidentified or affiliation not stated'}
names = {r['shortlist_no']: r['native_document'] for r in csv.DictReader(open('Contextual_Review_Status.csv', encoding='utf-8-sig'))}
vids = {r['shortlist_no']: r['video_id'] for r in csv.DictReader(open('Contextual_Review_Status.csv', encoding='utf-8-sig'))}
with open('Speaker_Affiliations.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f); fields = reader.fieldnames
    rows = [r for r in reader if int(r['shortlist_no']) < 321]
# Speaker lines that share a block range were merged into one decision row; where two of them also share an
# affiliation code the row carries the code once, so each part's own code is taken from the coding file.
part_code = {}
for cf in glob.glob('Replacement_Import/coding/*.psv'):
    for line in open(cf, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        n, a, b, codes, why = line.rstrip('\n').split('|', 4)
        if why.startswith('Speaker affiliation. '):
            part_code[(n, why[len('Speaker affiliation. '):])] = [c for c in codes.split() if c in AFF][0]
new = []
for path in sorted(glob.glob('Contextual_Review_1[0-9][0-9]/decisions.psv')):
    if int(path.split('_')[-1].split('/')[0]) < 109:
        continue
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        n, a, b, codes, why = line.rstrip('\n').split('|', 4)
        affs = [c for c in codes.split() if c in AFF]
        parts = [p[len('Speaker affiliation. '):] for p in why.split(' / ') if p.startswith('Speaker affiliation. ')]
        if len(parts) > len(affs) and int(path.split('_')[-1].split('/')[0]) >= 110:
            affs = [part_code[(n, part)] for part in parts]
        for code, part in zip(affs, parts):
            m = re.match(r'(.+?): (.*) \(([^()]*)\)\s*$', part)
            speaker, role, basis = (m.group(1), m.group(2), m.group(3)) if m else (part.split(':')[0], part, '')
            new.append(dict(shortlist_no=n, video_id=vids[n], document_name=names[n], location=a, speaker=speaker.strip(),
                            stated_role_or_affiliation=role.strip(), affiliation_code=code, affiliation_type=AFF[code], basis=basis))
for line in open('Replacement_Import/speaker_supplement.psv', encoding='utf-8'):
    if line.strip() and not line.startswith('#'):
        n, a, speaker, role, code, basis = line.rstrip('\n').split('|')
        new.append(dict(shortlist_no=n, video_id=vids[n], document_name=names[n], location=a, speaker=speaker, stated_role_or_affiliation=role,
                        affiliation_code=code, affiliation_type=AFF[code], basis=basis + ' (no affiliation coding in MAXQDA)'))
with open('Speaker_Affiliations.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n'); w.writeheader(); w.writerows(rows + new)
print(len(rows), 'existing rows;', len(new), 'replacement rows; first replacement index', len(rows))
