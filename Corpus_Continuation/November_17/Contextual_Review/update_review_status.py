"""Consolidate caption-review coverage without conflating it with eligibility."""

import csv
import json
import sqlite3
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent.parent


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


corpus = read_csv(root / 'corpus_status.csv')
coverage = {}
for rank in ('140', '150', '209'):
    coverage[rank] = [('Initial contextual pass', 'Full available captions', True)]
for path in sorted(root.glob('Contextual_Review*/Review_Coverage.csv')):
    imported = path.parent.name == 'Contextual_Review' or (path.parent / 'Import_Verification.json').exists()
    for record in read_csv(path):
        coverage.setdefault(record['shortlist_no'], []).append(
            (path.parent.name, record['review_scope'], imported)
        )

project = root / 'Nuclear_Sustainability_Scientists_300.mqda'
connection = sqlite3.connect(project.as_uri() + '?mode=ro&immutable=1', uri=True)
names = {identifier: name for identifier, _, name in connection.execute(
    'SELECT ID,TID,Name FROM Texts ORDER BY TID'
)}
counts = Counter(document for (document,) in connection.execute('SELECT TextID FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)'))
connection.close()
earlier_passages = {record['video_id'] for record in read_csv(root / 'contextual_passages.csv')}
results = []
for record in corpus:
    matches = [(identifier, name) for identifier, name in names.items() if record['video_id'] in name]
    assert len(matches) <= 1, record['video_id']
    reviewed = coverage.get(record['shortlist_no'], [])
    scope = reviewed[-1][1] if reviewed else 'Full caption review not recorded'
    if not reviewed and record['video_id'] in earlier_passages:
        scope = 'Earlier passage assessment; full caption review not recorded'
    results.append(dict(
        shortlist_no=record['shortlist_no'],
        video_id=record['video_id'],
        title=record['title'],
        collection_state=record['collection_state'],
        native_document=matches[0][1] if matches else '',
        native_assignments=counts[matches[0][0]] if matches else 0,
        caption_review_scope=scope,
        contextual_batches=' | '.join(item[0] for item in reviewed),
        contextual_import_status=(
            'Verified applied' if all(item[2] for item in reviewed)
            else 'Prepared work includes pending import'
        ) if reviewed else 'No new full-caption contextual pass recorded',
        speaker_and_audio_status='Audio, speaker turns and scientific eligibility verification pending',
    ))

assert sum(bool(row['native_document']) for row in results) == len(names)
assert sum(row['native_assignments'] for row in results) == counts.total()
with (root / 'Contextual_Review_Status.csv').open('w', encoding='utf-8-sig', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=list(results[0]))
    writer.writeheader()
    writer.writerows(results)
summary = dict(
    native_documents=len(names),
    native_assignments=counts.total(),
    full_caption_reviews=sum(row['caption_review_scope'].startswith('Full available') for row in results),
    selected_section_reviews=sum(row['caption_review_scope'] == 'Selected sections' for row in results),
    prepared_imports=sum(row['contextual_import_status'].startswith('Prepared') for row in results),
)
print(json.dumps(summary, indent=2))
