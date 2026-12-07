"""Rebuild the plain text MAXQDA holds for the 122 originally imported transcripts and the 20 extension transcripts (301-320).

The originals were imported as MAXQDA structured text from three RTF files. The
project stores document text encrypted, so the text is rebuilt from those files:
each document starts with a paragraph break, paragraph edges lose their spaces,
runs of spaces collapse, `#CODE`/`#ENDCODE` directive lines are dropped, and the
text ends with a paragraph break. `python original_text.py` checks the result
against the start preview (MAXQDA shows paragraph breaks there as spaces), length and end of every coding on those documents.
"""

import csv
import re
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent.parent
continuation = root.parent
sources = [
    continuation / 'Ready_to_import' / 'batch_002_058.rtf',
    continuation / 'Browser_batch' / 'browser_transcripts_coded.rtf',
    continuation.parent / 'First_Transcript_Pilot' / 'Ready_to_import' / 'uXVuhLJQpLg_coded_transcript.rtf',
    root / 'Extension_Import' / 'Extension_Transcripts.rtf',  # records 301-320 (extension draw)
    root / 'Replacement_Import' / 'Replacement_Transcripts_109.rtf',  # replacement batch 109 (23 records)
    root / 'Replacement_Import' / 'Replacement_Transcripts.rtf',  # replacement batch 110 (51 records)
]
token = re.compile(r'\\par\n?|\\u(-?\d+)\?|\\([\\{}])|([{}\r\n])|(.)', re.S)
block_header = re.compile(r'^\[(?:\d\d:\d\d:\d\d\.\d{3} - \d\d:\d\d:\d\d\.\d{3}|[\d:]+; last cue starts [\d:]+)\] \S+_B(\d{4}) \| Caption cues \d+-\d+$', re.M)


def unrtf(source):
    body = source[source.index('\\fs22') + 5:]
    units = bytearray()
    for match in token.finditer(body):
        if match.group(0).startswith('\\par'):
            units += '\n'.encode('utf-16-le')
        elif match.group(1) is not None:
            number = int(match.group(1))
            units += (number + 65536 if number < 0 else number).to_bytes(2, 'little')
        elif match.group(2):
            units += match.group(2).encode('utf-16-le')
        elif match.group(4):
            units += match.group(4).encode('utf-16-le')
    return units.decode('utf-16-le')


def documents():
    found = {}
    for path in sources:
        name = None
        for line in unrtf(path.read_text(encoding='latin-1')).split('\n'):
            if line.lstrip(' ').startswith('#'):
                line = line.lstrip(' ')
            if line.startswith('#TEXT'):
                name = line[5:]
                found[name] = []
            elif name is not None and not line.startswith('#CODE') and line != '#ENDCODE':
                found[name].append(re.sub(' {2,}', ' ', line.strip(' ')))
    return {name: '\n' + '\n'.join(lines).rstrip('\n') + '\n' for name, lines in found.items()}


def original_texts():
    """Map shortlist number to (project document name, video id, text)."""
    by_video = {}
    for name, text in documents().items():
        video = 'uXVuhLJQpLg' if name.startswith('uXVuhLJQpLg') else name.split('_', 1)[1][:11]
        by_video[video] = text
    with (root / 'Contextual_Review_Status.csv').open(encoding='utf-8-sig', newline='') as handle:
        rows = [r for r in csv.DictReader(handle) if r['collection_state'] in ('Previously imported', 'Extension import', 'Replacement import')]
    return {r['shortlist_no']: (r['native_document'], r['video_id'], by_video[r['video_id']]) for r in rows}


def units(text):
    """Block units: (number, start of caption text, end of caption text)."""
    headers = list(block_header.finditer(text))
    if headers:
        spans = []
        for index, header in enumerate(headers):
            start = header.end() + 1
            end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
            spans.append((int(header.group(1)), start, start + len(text[start:end].rstrip())))
        return spans
    # The pilot document has no timed blocks; each transcript paragraph is a unit.
    body = text.split('timestamps unavailable):\n', 1)
    offset = len(body[0]) + len('timestamps unavailable):\n')
    spans = []
    for number, match in enumerate(re.finditer(r'[^\n]+', body[1]), 1):
        spans.append((number, offset + match.start(), offset + match.end()))
    return spans


if __name__ == '__main__':
    texts = {name: text for name, _, text in original_texts().values()}
    connection = sqlite3.connect((root / 'Nuclear_Sustainability_Scientists_300.mqda').as_uri() + '?mode=ro&immutable=1', uri=True)
    names = dict(connection.execute('SELECT ID,Name FROM Texts'))
    matched = mismatched = 0
    for document, start, end, length, preview in connection.execute('SELECT TextID,SegPos1X,SegPos2X,Area,Preview FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)'):
        text = texts.get(names.get(document))
        if text is None:
            continue
        preview = (preview or '').strip()
        units16 = text.encode('utf-16-le')  # MAXQDA positions count UTF-16 units
        shown = units16[start * 2:].decode('utf-16-le')[:len(preview)].replace('\n', ' ')
        if shown == preview and end - start == length and end * 2 <= len(units16):
            matched += 1
        else:
            mismatched += 1
    connection.close()
    print(f'{len(texts)} documents; {matched} codings match, {mismatched} do not')
    assert len(texts) == len(original_texts()) and mismatched == 0
