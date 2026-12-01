"""Prepare the 20 extension records (shortlist numbers 301-320) drawn from the source pool.

The 20 shortlisted records without a usable transcript (15 unresolved exports, 5 held
language tracks) stay in the status tables unchanged. These 20 replacements come from the
non-shortlisted records of the source sheet (Videos tab: Uncertain or Unreviewed), chosen
by title/description screening for long-form talks, lectures, panels and webinars on
nuclear sustainability, safety, waste or energy comparison with identifiable scientific or
technical contributors. Speaker identity, credentials and eligibility remain unverified.

Outputs (in November_17/Extension_Import):
  Extension_Transcripts.rtf  structured text for MAXQDA (Import > Structured Text), the same
                             layout as the original browser batch; no keyword-pass #CODE
                             blocks, so all coding comes from the contextual review
  extension_selection.csv    selection record with the source-sheet decision and reason
and appends rows 301-320 to corpus_status.csv and Contextual_Review_Status.csv.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOV = ROOT / 'November_17'
OUT = NOV / 'Extension_Import'
OUT.mkdir(exist_ok=True)
# escape, parse and groups are copied from prepare_browser_batch.py (importing it would rerun
# that script); the block rule is unchanged: split at '>>' speaker changes, after 55+ words
# ending a sentence, or at 150 words.
def escape(text):
    result = []
    for char in text:
        if char in '\\{}': result.append('\\' + char)
        elif char == '\n': result.append('\\par\n')
        elif 32 <= ord(char) < 127: result.append(char)
        else:
            data = char.encode('utf-16-le')
            for n in range(0, len(data), 2):
                unit = int.from_bytes(data[n:n + 2], 'little')
                result.append(f'\\u{unit if unit < 32768 else unit - 65536}?')
    return ''.join(result)

def parse(file):
    raw = file.read_text(encoding='utf-8')
    meta = {}
    for key in ['Video ID', 'Language', 'Captions']:
        m = re.search(r'^' + re.escape(key) + r': (.+)$', raw, re.M)
        meta[key] = m[1].strip() if m else ''
    cues = []
    for line in raw.splitlines():
        match = re.match(r'^\[((?:\d+:)?\d+:\d+(?:\.\d+)?)\]\s?(.*)$', line)
        if match:
            cues.append({'timestamp': match[1], 'text': match[2]})
        elif cues and line.strip(): cues[-1]['text'] += '\n' + line
    if not cues or meta['Video ID'] != file.stem: raise ValueError(f'Unusable export: {file}')
    return meta, cues

def groups(cues, vid):
    a = 0; words = 0; result = []
    for i, cue in enumerate(cues):
        text = re.sub(r'\s+', ' ', cue['text']).strip()
        if i > a and text.startswith('>>'):
            result.append((a, i - 1)); a = i; words = 0
        words += len(text.split())
        if (words >= 55 and re.search(r'[.!?]["\u201d\u2019]*$', text)) or words >= 150:
            result.append((a, i)); a = i + 1; words = 0
    if a < len(cues): result.append((a, len(cues) - 1))
    return result

SELECTION = [
    ('wshSZiAdWZ4', 'Nuclear engineer (T. Folse) reacts at length to a nuclear power explainer; energy, safety and waste claims.'),
    ('NGlABqLP8rA', 'Geologist Ian Plimer on electric cars and nuclear energy; earth-science contributor on energy and climate claims.'),
    ('cJCWuNOLwKo', 'Nuclear Europe 2021 panel on public opinion of nuclear; industry and expert panellists.'),
    ('KLKie_vWfxE', 'University law-institute webinar on nuclear energy, climate change and sustainable development in Europe.'),
    ('qdEsUWw36PA', 'Indian Nuclear Society webinar on tsunami hazard assessment for coastal nuclear plants; safety science.'),
    ('Ini3tXWM3Jo', 'Community webinar opposing a nuclear waste repository near the Great Lakes; waste and environment claims.'),
    ('Hm0z5ubPUeo', 'Webinar on nuclear waste burial and community consent; waste, environment and justice claims.'),
    ('2h1K_WYLIr0', 'MIT OpenCourseWare lecture on public scepticism about nuclear power.'),
    ('3_2KvmfdUAw', 'University of Waterloo lecture on nuclear energy for a sustainable future with small modular and advanced reactors.'),
    ('kuuKRRozDHc', 'Indian regulator (AERB) webinar on public risk perceptions of nuclear energy and radiation.'),
    ('dXqRVPbbiVg', 'Nuclear expert webinar hosted by a Utah health and environment group: can nuclear address the climate crisis.'),
    ('DwawZtcUZ80', 'Montana environmental group panel on the risks and realities of nuclear power.'),
    ('0g0_sg98J8o', 'Technical webinar on environmental monitoring at nuclear licensed sites.'),
    ('c1QmB5bW_WQ', 'Live university lecture by an energy professor dispelling myths about nuclear energy.'),
    ('PZncrOwiTZg', 'Webinar on the economics of deep borehole disposal of nuclear waste.'),
    ('-4upY461OrM', 'River conservation webinar on wastewater discharges from the Indian Point plant.'),
    ('xKX9mFtBuew', 'Canadian Nuclear Safety Commission webinar on regulatory review of a disposal facility and demonstration reactor.'),
    ('Bo-JTg9-CDo', 'Nuclear physicist (Elina Charatsidou) ranks common nuclear energy myths.'),
    ('6c_H69pj26s', 'Scientist presenter (Dr Ben Miles) argues small modular reactors face fundamental economic and physical limits.'),
    ('afjYFxL9118', 'Panel discussion on how nuclear energy helps preserve nature.'),
]

pool = json.loads((ROOT / 'source_pool_snapshot.json').read_text(encoding='utf-8'))
cols = pool['columns']
source = {r[cols.index('Video ID')].lstrip("'"): dict(zip(cols, r)) for r in pool['rows']}

def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    return rows

def write(path, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator='\n'); w.writeheader(); w.writerows(rows)

status = read(NOV / 'corpus_status.csv')
review = read(NOV / 'Contextual_Review_Status.csv')
known = {r['video_id'] for r in status}
status = [r for r in status if int(r['shortlist_no']) <= 300]
review = [r for r in review if int(r['shortlist_no']) <= 300]

paras, selection = [], []
for number, (vid, reason) in enumerate(SELECTION, 301):
    assert vid not in known, vid
    meta_row = source[vid]
    file = ROOT / 'browser_exports_extension' / f'{vid}.txt'
    meta, cues = parse(file)
    raw = file.read_text(encoding='utf-8')
    tracks = re.search(r'^Tracks: (.*)$', raw, re.M)[1]
    title = meta_row['Title']
    name = f"{number:03}_{vid}_{re.sub(r'[^A-Za-z0-9 _-]', '', title)[:42].strip()}"[:63]
    paras.extend([
        '#TEXT' + name, title,
        f"Source: {meta_row['Video URL']} | Shortlist: {number}",
        f"Channel: {meta_row['Channel']} | Publication date in source sheet: {meta_row['Published at (UTC)']}",
        'Contributor listed in source sheet: Not recorded (extension record). This metadata does not identify every passage speaker.',
        f"Caption source: YouTube caption track retrieved with youtube-transcript-api. Language: {meta['Language']}. Captions: {meta['Captions']}.",
        'Timing: source cue start times only, rounded down to the second. End times and subsecond timing are not supplied. Whitespace normalized; wording retained.',
        'Coding pass: contextual review only (no keyword pass). Caption wording retained. Audio alignment, speaker attribution and final eligibility remain unfinished.',
    ])
    for n, (a, b) in enumerate(groups(cues, vid), 1):
        text = ' '.join(re.sub(r'\s+', ' ', c['text']).strip() for c in cues[a:b + 1])
        paras.append(f"[{cues[a]['timestamp']}; last cue starts {cues[b]['timestamp']}] {vid}_B{n:04} | Caption cues {a + 1}-{b + 1}")
        paras.append(text)
    common = dict(shortlist_no=str(number), video_id=vid, title=title)
    status.append(dict(common, channel=meta_row['Channel'], video_url=meta_row['Video URL'],
        published_date=meta_row['Published at (UTC)'], screening_stage='Title/description screen (extension draw)',
        scientific_contributor='Not recorded', credential_status='Not independently verified', credential_source='',
        selection_reason_and_limits=reason + ' Drawn from the source pool (sheet decision: ' + meta_row['Decision'] + ') to replace the 20 shortlisted records without a usable transcript.',
        full_content_status='Not reviewed', source_review_rank='', work_status='Caption file collected',
        import_status='Prepared for structured-text import; pending confirmation', document_name=name, assignments='0',
        coding_method='Contextual review', language=meta['Language'], caption_type=meta['Captions'], cue_count=str(len(cues)),
        raw_sha256=hashlib.sha256(file.read_bytes()).hexdigest(), eligibility_status='Pending full content and speaker screening',
        audio_alignment='Pending', collection_state='Extension import', raw_path=f'browser_exports_extension/{vid}.txt',
        latest_export_result='Caption file saved (' + tracks + ')', first_cue_start=cues[0]['timestamp'], last_cue_start=cues[-1]['timestamp']))
    review.append(dict(common, collection_state='Extension import', native_document=name, native_assignments='0',
        caption_review_scope='Not yet reviewed', contextual_batches='', contextual_import_status='Not started',
        speaker_and_audio_status='Audio, speaker turns and scientific eligibility verification pending'))
    selection.append(dict(common, shortlist_no=str(number), sheet_decision=meta_row['Decision'], channel=meta_row['Channel'],
        duration_minutes=meta_row['Duration (minutes)'], selection_reason=reason, caption_language=meta['Language'],
        caption_type=meta['Captions'], caption_tracks=tracks, cues=str(len(cues))))

(OUT / 'Extension_Transcripts.rtf').write_text(
    '{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0 Calibri;}}\\f0\\fs22\n' + escape('\n'.join(paras)) + '\\par\n}', encoding='ascii')
write(OUT / 'extension_selection.csv', selection)
write(NOV / 'corpus_status.csv', status)
write(NOV / 'Contextual_Review_Status.csv', review)
print(len(selection), 'records;', len(status), 'status rows;', len(review), 'review rows')
