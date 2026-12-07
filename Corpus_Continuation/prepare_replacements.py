"""Prepare replacement records (shortlist numbers from 321) for the scientist-only corpus.

Input: November_17/Replacement_Import/replacement_selection.csv with columns
  shortlist_no, video_id, reason   (one row per selected replacement video)
Captions come from browser_exports_extension/<id>.txt (collect_extension.py).

Writes to November_17/Replacement_Import/:
  Replacement_Transcripts.rtf   structured text for MAXQDA (Import > Structured Text), in the
                                same layout as Extension_Transcripts.rtf
  blocks/<number>_<id>.txt      the caption blocks with their B numbers, for coding
The block rule is the one in prepare_extension.py: split at '>>' speaker changes, after 55+
words ending a sentence, or at 150 words.
"""
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'November_17' / 'Replacement_Import'
(OUT / 'blocks').mkdir(parents=True, exist_ok=True)

src = (ROOT / 'prepare_extension.py').read_text(encoding='utf-8')
ns = {}
exec(src[src.index('def escape'):src.index('SELECTION = [')], {'re': re, '__builtins__': __builtins__}, ns)
escape, parse, groups = ns['escape'], ns['parse'], ns['groups']

pool = json.loads((ROOT / 'source_pool_snapshot.json').read_text(encoding='utf-8'))
cols = pool['columns']
source = {r[cols.index('Video ID')].lstrip("'"): dict(zip(cols, r)) for r in pool['rows']}

paras = []
import sys
BLOCKS_ONLY = len(sys.argv) > 2 and sys.argv[1] == '--blocks-only'   # candidates.csv: write block files only, for coding
rows = list(csv.DictReader(open(sys.argv[2] if BLOCKS_ONLY else OUT / 'replacement_selection.csv', encoding='utf-8')))
NOV = ROOT / 'November_17'
def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        r = csv.DictReader(f); return r.fieldnames, list(r)
def write(path, fields, data):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore', restval=''); w.writeheader(); w.writerows(data)
review_fields, review = read(NOV / 'Contextual_Review_Status.csv')
status_fields, status = read(NOV / 'corpus_status.csv')
old_review = {r['shortlist_no']: r for r in review if int(r['shortlist_no']) >= 321}   # replacement rows already written keep their state
old_status = {r['shortlist_no']: r for r in status if int(r['shortlist_no']) >= 321}
review = [r for r in review if int(r['shortlist_no']) < 321]   # replacement rows are rebuilt from the selection
status = [r for r in status if int(r['shortlist_no']) < 321]
for row in rows:
    number, vid = int(row['shortlist_no']), row['video_id']
    meta_row = source[vid]
    file = ROOT / 'browser_exports_extension' / f'{vid}.txt'
    meta, cues = parse(file)
    if not BLOCKS_ONLY and str(number) in old_review:   # already prepared (and possibly imported): keep its rows, leave it out of the new RTF
        review.append(old_review[str(number)]); status.append(old_status[str(number)]); continue
    m = re.search(r'^Retrieved with: (.+?)(?: \(.*)?$', file.read_text(encoding='utf-8'), re.M)
    retrieved = m[1] if m else 'youtube-transcript-api'
    title = meta_row['Title']
    name = re.sub(' {2,}', ' ', f"{number:03}_{vid}_{re.sub(r'[^A-Za-z0-9 _-]', '', title)[:42].strip()}"[:63])  # MAXQDA collapses repeated spaces in names
    paras.extend([
        '#TEXT' + name, title,
        f"Source: {meta_row['Video URL']} | Shortlist: {number}",
        f"Channel: {meta_row['Channel']} | Publication date in source sheet: {meta_row['Published at (UTC)']}",
        'Contributor listed in source sheet: Not recorded (replacement record). This metadata does not identify every passage speaker.',
        f"Caption source: YouTube captions retrieved with {retrieved}. Language: {meta['Language']}. Captions: {meta['Captions']}.",
        'Timing: source cue start times only, rounded down to the second. End times and subsecond timing are not supplied. Whitespace normalized; wording retained.',
        'Coding pass: contextual review only (no keyword pass). Caption wording retained. Selected as a replacement with a verified scientist (eligibility rules, 6 December 2026).',
    ])
    view = [f'{number} {vid} | {title} | {meta_row["Channel"]}']
    for n, (a, b) in enumerate(groups(cues, vid), 1):
        text = ' '.join(re.sub(r'\s+', ' ', c['text']).strip() for c in cues[a:b + 1])
        paras.append(f"[{cues[a]['timestamp']}; last cue starts {cues[b]['timestamp']}] {vid}_B{n:04} | Caption cues {a + 1}-{b + 1}")
        paras.append(text)
        view.append(f'B{n} [{cues[a]["timestamp"]}] {text}')
    (OUT / 'blocks' / f'{number}_{vid}.txt').write_text('\n'.join(view) + '\n', encoding='utf-8')
    if BLOCKS_ONLY:
        continue
    common = dict(shortlist_no=str(number), video_id=vid, title=title)
    review.append(dict(common, collection_state='Replacement import', native_document=name, native_assignments='0',
        caption_review_scope='Full available captions', contextual_batches='Replacement_Import/coding',
        contextual_import_status='Pending', speaker_and_audio_status='Speaker verified against profiles; audio not checked'))
    status.append(dict(common, channel=meta_row['Channel'], video_url=meta_row['Video URL'], published_date=meta_row['Published at (UTC)'],
        screening_stage='Description screen and full caption review (replacement draw)', selection_reason_and_limits=row['reason'],
        work_status='Caption file collected', import_status='Prepared for structured-text import', document_name=name,
        coding_method='Contextual review', language=meta['Language'], caption_type=meta['Captions'], cue_count=str(len(cues)),
        eligibility_status='Eligible (verified scientist, own-words claim)', collection_state='Replacement import',
        raw_path=f'browser_exports_extension/{vid}.txt', first_cue_start=cues[0]['timestamp'], last_cue_start=cues[-1]['timestamp']))

if BLOCKS_ONLY:
    print(len(rows), 'block files written'); sys.exit(0)
(OUT / 'Replacement_Transcripts.rtf').write_text(
    '{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0 Calibri;}}\\f0\\fs22\n' + escape('\n'.join(paras)) + '\\par\n}', encoding='ascii')
write(NOV / 'Contextual_Review_Status.csv', review_fields, review)
write(NOV / 'corpus_status.csv', status_fields, status)
print(len(rows), 'replacement records prepared;', len(review), 'review rows;', len(status), 'status rows')
