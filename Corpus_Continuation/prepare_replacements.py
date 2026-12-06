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
rows = list(csv.DictReader(open(OUT / 'replacement_selection.csv', encoding='utf-8')))
for row in rows:
    number, vid = int(row['shortlist_no']), row['video_id']
    meta_row = source[vid]
    file = ROOT / 'browser_exports_extension' / f'{vid}.txt'
    meta, cues = parse(file)
    title = meta_row['Title']
    name = f"{number:03}_{vid}_{re.sub(r'[^A-Za-z0-9 _-]', '', title)[:42].strip()}"[:63]
    paras.extend([
        '#TEXT' + name, title,
        f"Source: {meta_row['Video URL']} | Shortlist: {number}",
        f"Channel: {meta_row['Channel']} | Publication date in source sheet: {meta_row['Published at (UTC)']}",
        'Contributor listed in source sheet: Not recorded (replacement record). This metadata does not identify every passage speaker.',
        f"Caption source: YouTube caption track retrieved with youtube-transcript-api. Language: {meta['Language']}. Captions: {meta['Captions']}.",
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

(OUT / 'Replacement_Transcripts.rtf').write_text(
    '{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0 Calibri;}}\\f0\\fs22\n' + escape('\n'.join(paras)) + '\\par\n}', encoding='ascii')
print(len(rows), 'replacement records prepared')
