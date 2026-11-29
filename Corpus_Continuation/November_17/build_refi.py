import csv
import re
from collections import defaultdict
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

folder = Path(__file__).resolve().parent
namespace = 'urn:QDA-XML:project:1.0'
ET.register_namespace('', namespace)

def element(parent, tag, **attrs):
    return ET.SubElement(parent, f'{{{namespace}}}{tag}', attrs)

def guid(key):
    return str(uuid5(NAMESPACE_URL, 'rst-nuclear-continuation:' + key))

def read_csv(name):
    with (folder / name).open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))

project = ET.Element(f'{{{namespace}}}Project', {'name': 'Nuclear Sustainability New Transcripts',
    'origin': 'RST research continuation'})
user = guid('review')
element(element(project, 'Users'), 'User', guid=user, name='Contextual review')
codes = element(element(project, 'CodeBook'), 'Codes')
codebook = ET.parse(folder.parent.parent / 'Nuclear_Sustainability_Codebook_v01.qdc')
code_namespace = {'q': 'urn:QDA-XML:codebook:1.0'}
valid_codes = set()

def copy_code(original, parent):
    identifier = original.attrib['guid']
    valid_codes.add(identifier)
    code = element(parent, 'Code', guid=identifier, name=original.attrib['name'],
                   isCodable=original.get('isCodable', 'true'))
    if original.get('color'):
        code.set('color', original.attrib['color'])
    for child in original.findall('q:Code', code_namespace):
        copy_code(child, code)

for original in codebook.findall('q:Codes/q:Code', code_namespace):
    copy_code(original, codes)
new_records = [r for r in read_csv('corpus_status.csv') if r['collection_state']=='New English caption track']
new_ids = {r['video_id'] for r in new_records}
review = defaultdict(list)
for row in read_csv('contextual_passages.csv'):
    if row['video_id'] in new_ids and row['code_guid']:
        review[row['video_id']].append(row)
sources = element(project, 'Sources')
files = {}
expected_segments = {}
for row in new_records:
    vid = row['video_id']
    file = folder / row['raw_path']
    raw = file.read_text(encoding='utf-8-sig')
    cues = list(re.finditer(r'^\[((?:\d+:)?\d+:\d+(?:\.\d+)?)\]\s?', raw, re.M))
    assert len(cues)==int(row['cue_count'])
    # Keep the provenance header and exact archived caption wording.
    content = f"{row['title']}\n{row['video_url']}\n\n" + raw
    prefix_length = len(content)-len(raw)
    source_guid = guid(vid)
    name = source_guid + '.txt'
    transcript = element(sources, 'TextSource', guid=source_guid, name=row['document_name'],
                         plainTextPath='internal://' + name, creatingUser=user)
    files['Sources/' + name] = content
    selections = {}
    for record in review[vid]:
        first, last = record['first_cue_start'], record['last_cue_start']
        segment_key = (first, last)
        if segment_key not in selections:
            start, = [i for i, c in enumerate(cues) if c[1]==first]
            end, = [i for i, c in enumerate(cues) if c[1]==last]
            assert start <= end
            a = prefix_length + cues[start].end()
            b = prefix_length + (cues[end+1].start() if end+1 < len(cues) else len(raw))
            b = a + len(content[a:b].rstrip())
            excerpt = re.sub(r'^\[(?:\d+:)?\d+:\d+(?:\.\d+)?\]\s?', '', content[a:b], flags=re.M)
            assert ' '.join(excerpt.split()) == record['text']
            selection_guid = guid(f'{vid}:{first}:{last}')
            # Measure positions in UTF-16 code units, as used by MAXQDA on Windows.
            positions = [str(len(content[:p].encode('utf-16-le'))//2) for p in (a,b)]
            selections[segment_key] = element(transcript,'PlainTextSelection',
                guid=selection_guid, startPosition=positions[0], endPosition=positions[1], creatingUser=user)
            expected_segments[selection_guid] = (content[a:b], name)
        assert record['code_guid'] in valid_codes
        coding = element(selections[segment_key], 'Coding',
            guid=guid(f"{vid}:{first}:{last}:{record['code_guid']}"), creatingUser=user)
        element(coding, 'CodeRef', targetGUID=record['code_guid'])

output = folder / 'Nuclear_Sustainability_New_Transcripts_Coded.qdpx'
with ZipFile(output, 'w', compression=ZIP_DEFLATED) as archive:
    archive.writestr('project.qde', ET.tostring(project, encoding='utf-8', xml_declaration=True))
    for name, content in files.items():
        archive.writestr(name, content)
ns = {'p': namespace}
with ZipFile(output) as archive:
    assert archive.testzip() is None
    root = ET.fromstring(archive.read('project.qde'))
    docs = root.findall('p:Sources/p:TextSource', ns)
    assert len(docs) == len(new_ids) == 158
    assert len({d.attrib['guid'] for d in docs}) == 158
    assert len(root.findall('.//p:PlainTextSelection', ns)) == 11
    assert len(root.findall('.//p:CodeRef', ns)) == 28
    for doc in docs:
        file = doc.attrib['plainTextPath'].removeprefix('internal://')
        plain = archive.read('Sources/' + file).decode('utf-8').encode('utf-16-le')
        for el in doc.findall('p:PlainTextSelection', ns):
            a, b = int(el.attrib['startPosition']), int(el.attrib['endPosition'])
            assert (plain[a*2:b*2].decode('utf-16-le'), file) == expected_segments[el.attrib['guid']]
print(f'{output.name}: 158 transcripts, 11 selections, 28 code assignments')

