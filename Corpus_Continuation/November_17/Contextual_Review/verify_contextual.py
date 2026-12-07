"""Read-only checks of contextual coding transferred through MAXQDA Teamwork."""

import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def read_project(path):
    connection = sqlite3.connect(path.as_uri() + '?mode=ro&immutable=1', uri=True)
    with connection:
        documents = {
            identifier: name
            for identifier, _, name in connection.execute('SELECT ID,TID,Name FROM Texts ORDER BY TID')
        }
        codes = {
            identifier: name
            for identifier, _, name in connection.execute('SELECT ID,TID,Name FROM Codewords ORDER BY TID')
        }
        assignments = Counter(
            (' '.join(documents[document].split()), codes[code], start, end)  # MAXQDA collapses repeated spaces in document names
            for document, code, start, end in connection.execute(
                'SELECT TextID,WordID,SegPos1X,SegPos2X FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)'
            )
        )
    connection.close()
    return len(documents), assignments


batch = Path(sys.argv[2]).resolve()
root = batch.parent
project = root / 'Nuclear_Sustainability_Scientists_300.mqda'
snapshot = batch / 'Before_Import.json'
document_count, current = read_project(project)

if sys.argv[1] == 'snapshot':
    snapshot.write_text(json.dumps(list(current.elements())), encoding='utf-8')
    print(f'Saved {document_count} documents and {current.total()} assignments')
    sys.exit(0)

before = Counter((' '.join(d.split()), c, x, y) for d, c, x, y in json.loads(snapshot.read_text(encoding='utf-8')))
assert not before - current, 'Earlier assignments were removed'
added = current - before
suffix = batch.name.removeprefix('Contextual_Review_')
stem = batch / f'Contextual_Coding_Batch_{suffix}'
batch_documents, native = read_project(stem.with_suffix('.mqda'))
assert added == native, 'Transferred assignments differ from the native batch'

namespace = {'q': 'urn:QDA-XML:project:1.0'}
trimmed = 0
with ZipFile(stem.with_suffix('.qdpx')) as archive:
    xml = ET.fromstring(archive.read('project.qde'))
    code_names = {code.get('guid'): code.get('name') for code in xml.findall('.//q:Code', namespace)}
    for source in xml.findall('q:Sources/q:TextSource', namespace):
        document = ' '.join(source.get('name').split())
        source_path = 'Sources/' + source.get('plainTextPath').removeprefix('internal://')
        text = archive.read(source_path).decode('utf-8').encode('utf-16-le')
        for selection in source.findall('q:PlainTextSelection', namespace):
            start = int(selection.get('startPosition'))
            end = int(selection.get('endPosition'))
            for reference in selection.findall('q:Coding/q:CodeRef', namespace):
                code = code_names[reference.get('targetGUID')]
                actual = set()
                for (name, label, lower, upper), count in added.items():
                    if name == document and label == code:
                        actual.update(range(lower, upper))
                missing = set(range(start, end)) - actual
                substantive = [
                    position for position in missing
                    if not text[position * 2:position * 2 + 2].decode(
                        'utf-16-le', errors='surrogatepass'
                    ).isspace()
                ]
                assert not substantive, (document, code, substantive[:10])
                trimmed += len(missing)

result = dict(
    documents=document_count,
    assignments=current.total(),
    new_assignments=added.total(),
    reviewed_documents=batch_documents,
    all_code_text_verified=True,
    whitespace_positions_trimmed=trimmed,
)
(batch / 'Import_Verification.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
