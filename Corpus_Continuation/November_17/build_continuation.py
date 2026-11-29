import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent
batch = root.parent / 'Browser_batch'
prior_caption_dir = root.parent / 'browser_exports'
raw = root / 'raw'
old = list(csv.DictReader((batch / 'corpus_status.csv').open(encoding='utf-8-sig')))
queue = {r['video_id'] for r in csv.DictReader((batch / 'remaining_queue.csv').open(encoding='utf-8-sig'))}
missing_without_panel = {'3HRciGdnGAc','u6Vz7lEVGC0','AGBBftQ_UZ8','2xq1jJsC1Gg'}
original_held = {'IM3NmVHpxOo','uTpw_msRH7o','FlKTsWZqqaE'}
cue_line = re.compile(r'^\[((?:\d+:)?\d+:\d+(?:\.\d+)?)\]\s?(.*)$')

def parse(path):
    metadata = {}
    cues = []
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        match = cue_line.fullmatch(line)
        if match:
            cues.append([match[1], match[2]])
        elif cues and line.strip():
            cues[-1][1] += '\n' + line
        elif ': ' in line:
            key, value = line.split(': ', 1)
            metadata[key] = value
    assert cues and metadata['Video ID'] == path.stem, path
    return metadata, cues

def seconds(time):
    total = 0
    for part in time.split(':'):
        total = total * 60 + float(part)
    return total

def write_csv(name, rows):
    with (root / name).open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(dict.fromkeys(key for row in rows for key in row)))
        writer.writeheader()
        writer.writerows(rows)

def rtf_escape(text):
    parts = []
    for char in text:
        if char in r'\{}':
            parts.append('\\' + char)
        elif char == '\n':
            parts.append('\\par\n')
        elif 32 <= ord(char) < 127:
            parts.append(char)
        else:
            encoded = char.encode('utf-16-le')
            for offset in range(0, len(encoded), 2):
                value = int.from_bytes(encoded[offset:offset + 2], 'little', signed=True)
                parts.append(f'\\u{value}?')
    return ''.join(parts)

assert len(old) == len({r['video_id'] for r in old}) == 300
assert len(queue) == 178 and {p.stem for p in raw.glob('*.txt')} <= queue
codebook = ET.parse(root.parent.parent / 'Nuclear_Sustainability_Codebook_v01.qdc')
ns = {'q': 'urn:QDA-XML:codebook:1.0'}
codes = {code.get('name'): (parent.get('name') + '\\' + code.get('name'), code.get('guid'))
         for parent in codebook.findall('q:Codes/q:Code', ns) for code in parent.findall('q:Code', ns)}
review = json.loads((root / 'passage_decisions.json').read_text(encoding='utf-8'))
sources = {r['video_id']:r for r in old}
passages = []
ranges = defaultdict(dict)
for item in review:
    vid = item['video_id']
    path = raw / (vid + '.txt')
    if not path.exists():
        path = prior_caption_dir / (vid + '.txt')
    meta, cues = parse(path)
    for first, last, labels, rationale in item['passages']:
        start, = [i for i, c in enumerate(cues) if c[0] == first]
        end, = [i for i, c in enumerate(cues) if c[0] == last]
        assert start <= end
        active_labels = [label for label in labels if label in codes]
        if path.parent == raw and active_labels:
            assert all(end < low or start > high for low, (high, _) in ranges[vid].items())
            ranges[vid][start] = (end, active_labels)
        for label in labels:
            code, guid = codes.get(label, ('Analytic memo / ' + label, ''))
            passages.append(dict(video_id=vid, speaker_candidate=item['speaker_candidate'],
                credential_url=item['credential_url'], attribution_status=item['attribution_status'],
                provisional_group=item['group'], first_cue_start=first, last_cue_start=last,
                source_url=f"{sources[vid]['video_url']}&t={int(seconds(first))}s",
                code_path=code, code_guid=guid, rationale=rationale,
                text=' '.join(' '.join(text.split()) for _, text in cues[start:end+1])))
write_csv('contextual_passages.csv', passages)

rows = []
paras = []
english_word_count = 0
for source in old:
    row = dict(source)
    vid = row['video_id']
    path = raw / f'{vid}.txt'
    row['eligibility_status'] = 'Pending full content and speaker screening'
    row['audio_alignment'] = 'Pending'
    if vid not in queue:
        row['collection_state'] = 'Previously imported'
    elif not path.exists():
        row['collection_state'] = 'Unresolved export'
        row['latest_export_result'] = 'Browser did not return a transcript' if vid in missing_without_panel else 'Caption export timed out'
    else:
        meta, cues = parse(path)
        row.update(language=meta['Language'], caption_type=meta['Captions'], cue_count=len(cues),
                   raw_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), raw_path=f'raw/{vid}.txt',
                   latest_export_result='Caption file saved',
                   first_cue_start=cues[0][0], last_cue_start=cues[-1][0])
        if not re.fullmatch(r'en(?:-[A-Za-z]+)?', row['language']):
            row['collection_state'] = 'Held caption track'
            row['eligibility_status'] = 'Pending language, recognition and speaker review'
            row['work_status'] = 'Non-English caption language tag'
            row['import_status'] = 'Held outside import'
        else:
            assert vid not in original_held
            row['collection_state'] = 'New English caption track'
            row['work_status'] = 'Contextual passages assessed' if vid in ranges else 'English caption file indexed'
            row['import_status'] = 'Prepared for import; pending confirmation'
            title = re.sub(r'[^A-Za-z0-9 _-]', '', row['title'])[:39].strip()
            name = f"{int(row['shortlist_no']):03}_{vid}_{title}"
            row['document_name'] = name
            row['assignments'] = sum(len(labels) for _, labels in ranges[vid].values())
            row['coding_method'] = 'Contextual passages' if ranges[vid] else 'Transcript only'
            paras.extend(['#TEXT' + name, row['title'], 'Source: ' + row['video_url'],
                          f"Caption language: {row['language']}. Caption type: {row['caption_type']}.",
                          'Source cue starts shown in brackets. Speaker attribution and audio verification pending.'])
            english_word_count += sum(len(line.split()) for _, line in cues)
            index = 0
            while index < len(cues):
                next_coded = min((start for start in ranges[vid] if start > index), default=len(cues))
                end, labels = ranges[vid].get(index, (min(index + 19, next_coded - 1), []))
                if labels:
                    paras.append('#CODE' + '&&'.join(codes[label][0] for label in labels))
                paras.append(' '.join(f'[{ts}] {line}' for ts, line in cues[index:end+1]))
                if labels:
                    paras.append('#ENDCODE')
                index = end + 1
    rows.append(row)
write_csv('corpus_status.csv', rows)
write_csv('unresolved_sources.csv', [r for r in rows if r['collection_state'] in {'Held caption track', 'Unresolved export'}])
(root / 'New_English_Transcripts.rtf').write_text(
    '{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0 Calibri;}}\\f0\\fs22\n' +
    rtf_escape('\n'.join(paras)) + '\\par\n}', encoding='ascii')
states = Counter(r['collection_state'] for r in rows)
assert len(paras) and sum(p.startswith('#TEXT') for p in paras) == states['New English caption track']
assert len({r['document_name'] for r in rows if r['collection_state']=='New English caption track'}) == states['New English caption track']
summary = dict(states=states, english_caption_words=english_word_count,
    new_assignments=sum(int(r['assignments']) for r in rows if r['collection_state']=='New English caption track'),
    contextual_passages=sum(len(r['passages']) for r in review),
    contextual_videos=len(review), contextual_rows=len(passages))
(root / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
print(json.dumps(summary, indent=2))

