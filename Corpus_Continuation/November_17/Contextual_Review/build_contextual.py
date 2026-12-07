import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

builder_dir = Path(__file__).resolve().parent
root = builder_dir.parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else builder_dir
is_continuation = out != builder_dir
scope_file = out / 'review_scopes.json'
review_scopes = json.loads(scope_file.read_text(encoding='utf-8')) if scope_file.exists() else {}
namespace = 'urn:QDA-XML:project:1.0'
ET.register_namespace('', namespace)
ns = {'q': namespace}
def tag(name):
    return f'{{{namespace}}}{name}'
def guid(key):
    return str(uuid5(NAMESPACE_URL, 'rst-contextual-review:' + out.name + ':' + key))
def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))
def span_index(cues, stamp):
    timestamp, _, ordinal = stamp.partition('#')
    found = [i for i,c in enumerate(cues) if c[1] == timestamp]
    if not ordinal and len(found) != 1:
        raise ValueError(f'Ambiguous or missing time {stamp}: {len(found)} matches')
    return found[int(ordinal or 1)-1]

labels = {
 'CARB':'Low-carbon electricity','REL':'Reliability','WASTE':'Radioactive waste',
 'SAFE':'Safety and health','BIO':'Biodiversity and ecosystems','LAND':'Water and resource use',
 'ECON':'Economic viability','SEC':'Energy security and resilience','JUST':'Justice and intergenerational impacts',
 'EMP':'Empirical observations and experiments','MOD':'Models and scenarios','NUM':'Statistics and quantitative comparisons',
 'PUB':'Published studies and assessments','EXP':'Professional experience','UNC':'Uncertainty and limitations',
 'STD':'Standards of evidence and disciplinary boundaries','AUTH':'Authorization','RAT':'Rationalization',
 'MORAL':'Moral evaluation','MYTH':'Mythopoesis','SUST':'Sustainable','COND':'Conditional sustainability',
 'UNSUST':'Unsustainable','MIX':'Unclear or mixed',
}
# 05 Speaker affiliation: added to the codebook below when the baseline lacks it.
speaker_labels = {
 'ACAD':'Academic or research institution','IND':'Industry or commercial organisation',
 'GOV':'Government agency or regulator','NGO':'Advocacy group, NGO or think tank',
 'MEDIA':'Media or journalist','INDEP':'Independent communicator',
 'POL':'Politician or party official','UNID':'Unidentified or affiliation not stated',
}
labels.update(speaker_labels)
entries = {}
for line in (out/'decisions.psv').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip() or line.startswith('#'):
        continue
    rank, first, last, codes, rationale = line.split('|',4)
    entries.setdefault(rank, []).append((first,last,codes.split(),rationale))
rows = {r['shortlist_no']:r for r in read_csv(root/'corpus_status.csv')}

project = ET.Element(tag('Project'), {'name':'Nuclear Sustainability Contextual Review', 'origin':'RST research continuation'})
users = ET.SubElement(project,tag('Users'))
user_guid = guid('reviewer')
ET.SubElement(users,tag('User'),guid=user_guid,name='Contextual review ' + out.name)
ledger = []
sources = []
bodies = {}
selections = {}
coverage = []
sys.path.insert(0, str(builder_dir))
from original_text import original_texts, units
originals = None
skipped = []
_project_spans = None
def existing_spans(document, code):
    """Same-code spans already in the continuation project (read-only)."""
    global _project_spans
    if _project_spans is None:
        import sqlite3
        connection = sqlite3.connect((root / 'Nuclear_Sustainability_Scientists_300.mqda').as_uri() + '?mode=ro&immutable=1', uri=True)
        names = dict(connection.execute('SELECT ID,Name FROM Texts'))
        words = dict(connection.execute('SELECT ID,Name FROM Codewords'))
        _project_spans = {}
        for text, word, start, end in connection.execute('SELECT TextID,WordID,SegPos1X,SegPos2X FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)'):
            _project_spans.setdefault((names[text], words[word]), []).append((start, end))
        connection.close()
    return _project_spans.get((document, code), [])
cue_pattern = re.compile(r'^\[((?:\d+:)?\d+:\d+(?:\.\d+)?)\]\s?',re.M)
with ZipFile(root/'Nuclear_Sustainability_New_Transcripts_Coded.qdpx') as baseline:
    source_project = ET.fromstring(baseline.read('project.qde'))
    book = source_project.find('q:CodeBook',ns)
    project.append(book)
    codes = {c.get('name'):c.get('guid') for c in book.findall('.//q:Code',ns)}
    if any(name not in codes for name in speaker_labels.values()):
        def stable(key):
            return str(uuid5(NAMESPACE_URL, 'rst-speaker-affiliation:' + key))
        group = ET.SubElement(book.find('q:Codes',ns), tag('Code'), guid=stable('group'),
            name='05 Speaker affiliation', isCodable='false', color='#7A5AC8')
        for name in speaker_labels.values():
            if name not in codes:
                ET.SubElement(group, tag('Code'), guid=stable(name), name=name, isCodable='true', color='#7A5AC8')
                codes[name] = stable(name)
    code_names = {value: key for key, value in codes.items()}
    imported = {s.attrib['name']:s for s in source_project.findall('q:Sources/q:TextSource',ns)}
    project_sources = ET.SubElement(project,tag('Sources'))
    for rank, decisions in entries.items():
        row = rows[rank]
        if row['document_name'] in imported:
            old_source = imported[row['document_name']]
            doc = ET.SubElement(project_sources, tag('TextSource'), dict(old_source.attrib))
            path = 'Sources/' + doc.attrib['plainTextPath'].removeprefix('internal://')
            content = baseline.read(path).decode('utf-8')
            cues = list(cue_pattern.finditer(content))
            assert len(cues)==int(row['cue_count'])
            blocks = None
        else:
            # Originally imported transcript: text rebuilt from its import RTF.
            if originals is None:
                originals = original_texts()
            document_name, video, content = originals[rank]
            assert video == row['video_id']
            row = dict(row, document_name=document_name)
            source_guid = guid('source:' + rank)
            doc = ET.SubElement(project_sources, tag('TextSource'), {'guid': source_guid, 'name': document_name,
                'plainTextPath': f'internal://{source_guid}.txt'})
            path = f'Sources/{source_guid}.txt'
            blocks = {f'{"P" if rank == "1" else "B"}{number}': (start, end) for number, start, end in units(content)}
        doc.set('creatingUser', user_guid)
        bodies[path] = content
        for first, last, codes_to_add, rationale in decisions:
            assert len(set(codes_to_add))==len(codes_to_add)
            if blocks is not None:
                if first not in blocks or last not in blocks:
                    raise ValueError(f'Unknown block {rank} {first} {last}')
                start, end = blocks[first][0], blocks[last][1]
                assert start < end
                segment = content[start:end]
            else:
                try:
                    lower, upper = span_index(cues,first),span_index(cues,last)
                except (ValueError,IndexError) as exc:
                    raise ValueError((rank,first,last)) from exc
                assert lower <= upper
                start = cues[lower].end()
                before_next = cues[upper+1].start() if upper+1 < len(cues) else len(content)
                segment = content[start:before_next].rstrip()
                end = start + len(segment)
            segment_guid = guid(f'{rank}:{first}:{last}')
            assert segment_guid not in selections
            selections[segment_guid] = segment
            def offset(position):
                return str(len(content[:position].encode('utf-16-le'))//2)
            selection = ET.SubElement(doc,tag('PlainTextSelection'),guid=segment_guid,
                creatingUser=user_guid,startPosition=offset(start),endPosition=offset(end))
            for code in codes_to_add:
                label=labels[code]
                cg=codes[label]
                coding=ET.SubElement(selection,tag('Coding'),guid=guid(f'{segment_guid}:{code}'),creatingUser=user_guid)
                ET.SubElement(coding,tag('CodeRef'),targetGUID=cg)
                ledger.append(dict(video_id=row['video_id'],shortlist_no=rank,document_name=row['document_name'],
                    contributor_metadata=row['scientific_contributor'],attribution_status='Caption-based; audio and speaker-turn verification pending',
                    first_cue=first,last_cue=last,code=label,code_guid=cg,selection_guid=segment_guid,
                    source_url=row['video_url'],rationale=rationale,text=segment))
        if is_continuation:
            # MAXQDA drops some overlapping same-code selections on conversion.
            ranges = {}
            for selected in list(doc):
                span = tuple(int(selected.attrib[key]) for key in ('startPosition','endPosition'))
                for reference in selected.findall('q:Coding/q:CodeRef',ns):
                    ranges.setdefault(reference.attrib['targetGUID'],[]).append(span)
                doc.remove(selected)
            grouped = {}
            for code_guid, spans in ranges.items():
                union = []
                for start, end in sorted(spans):
                    if union and start <= union[-1][1]:
                        union[-1] = (union[-1][0], max(union[-1][1], end))
                    else:
                        union.append((start,end))
                if blocks is not None:
                    # Earlier coding on original documents stays as it is: text
                    # already holding this code is left out, so a Teamwork import
                    # never moves an earlier segment boundary.
                    earlier = sorted(existing_spans(row['document_name'], code_names[code_guid]))
                    remaining = []
                    for start, end in union:
                        for low, high in earlier:
                            if high <= start or low >= end:
                                continue
                            if low > start:
                                remaining.append((start, low))
                            start = max(start, high)
                            if start >= end:
                                break
                        if start < end:
                            remaining.append((start, end))
                    skipped.append(sum(e - s for s, e in union) - sum(e - s for s, e in remaining))
                    union = [(s, e) for s, e in remaining if content.encode('utf-16-le')[s*2:e*2].decode('utf-16-le').strip()]
                for span in union:
                    grouped.setdefault(span,[]).append(code_guid)
            plain = content.encode('utf-16-le')
            for (start,end), related_codes in sorted(grouped.items()):
                segment_guid = guid(f'{rank}:aligned:{start}:{end}')
                selections[segment_guid] = plain[start*2:end*2].decode('utf-16-le')
                selection = ET.SubElement(doc,tag('PlainTextSelection'),guid=segment_guid,
                    creatingUser=user_guid,startPosition=str(start),endPosition=str(end))
                for code_guid in related_codes:
                    coding=ET.SubElement(selection,tag('Coding'),guid=guid(f'{segment_guid}:{code_guid}'),creatingUser=user_guid)
                    ET.SubElement(coding,tag('CodeRef'),targetGUID=code_guid)
        coverage.append(dict(shortlist_no=rank, video_id=row['video_id'], title=row['title'],
             review_scope=review_scopes.get(rank, 'Selected sections' if rank in {'135','215'} else 'Full available captions'),
             selected_passages=len(decisions), assignments=sum(len(d[2]) for d in decisions)))

if not is_continuation:
    coverage.append(dict(shortlist_no='147',video_id=rows['147']['video_id'],title=rows['147']['title'],
    review_scope='Full available captions; referred-to quantity visible only on screen and the final claim is cut off',
    selected_passages=0,assignments=0))

def write_csv(name, data):
    with (out/name).open('w', encoding='utf-8-sig',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)

write_csv('Contextual_Assignments.csv',ledger)
write_csv('Review_Coverage.csv',sorted(coverage,key=lambda r:int(r['shortlist_no'])))
batch_suffix = out.name.removeprefix('Contextual_Review_') if is_continuation else ''
path=out/(f'Contextual_Coding_Batch_{batch_suffix}.qdpx' if is_continuation else 'Contextual_Coding_Batch.qdpx')
with ZipFile(path,'w',ZIP_DEFLATED) as archive:
    archive.writestr('project.qde',ET.tostring(project,encoding='utf-8',xml_declaration=True))
    for basename,body in bodies.items():
        archive.writestr(basename,body)
with ZipFile(path) as archive:
    assert archive.testzip() is None
    xml=ET.fromstring(archive.read('project.qde'))
    docs=xml.findall('q:Sources/q:TextSource',ns)
    assert len(docs)==len(entries)
    archive_assignments = len(xml.findall('.//q:CodeRef',ns))
    assert 0 < archive_assignments  # uncovered pieces can outnumber decisions on original documents
    for doc in docs:
        plain=archive.read('Sources/'+doc.attrib['plainTextPath'].removeprefix('internal://')).decode('utf-8').encode('utf-16-le')
        for selection in doc.findall('q:PlainTextSelection',ns):
            a,b=(int(selection.attrib[key])*2 for key in ['startPosition','endPosition'])
            assert plain[a:b].decode('utf-16-le')==selections[selection.attrib['guid']]
print(json.dumps(dict(reviewed=len(coverage),coded=len(entries),passages=len({r['selection_guid'] for r in ledger}),native_expected=archive_assignments,
    assignments=len(ledger),already_coded_characters=sum(skipped),counts=Counter(r['code'] for r in ledger)),indent=2))
