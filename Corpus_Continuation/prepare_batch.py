import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'Ready_to_import'
OUT.mkdir(exist_ok=True)
source = json.loads((ROOT / 'source_snapshot.json').read_text(encoding='utf-8'))
table = source['shortlist']['values']
rows = [dict(zip(table[0], r)) for r in table[1:] if len(r) > 1]
ns = {'q': 'urn:QDA-XML:codebook:1.0'}
tree = ET.parse(r'D:\RST research\Nuclear_Sustainability_Codebook_v01.qdc')
codes = {}
for parent in tree.findall('q:Codes/q:Code', ns):
    for child in parent.findall('q:Code', ns):
        codes[child.get('name')] = {'path': parent.get('name') + '\\' + child.get('name'), 'guid': child.get('guid')}

# Explicit topic expressions, not sentiment or overall sustainability classifications.
rules = {
 'Low-carbon electricity': r'\b(?:low[ -]carbon|carbon[ -]free|carbon neutral|decarboni[sz]\w*|greenhouse gas(?:es)?|carbon emissions?|CO2 emissions?|CO2 emission|emissions? of (?:CO2|carbon dioxide)|carbon dioxide emissions?|climate (?:change|mitigation))\b',
 'Reliability': r'\b(?:baseload|base[ -]load|dispatchab\w*|intermittenc\w*|intermittent (?:power|energy|renewables?|generation)|grid (?:stability|reliability)|capacity factor|firm (?:power|energy)|reliable (?:electricity|power|energy supply)|continuous (?:electricity|power|energy supply)|(?:sun|wind) (?:doesn.t|isn.t|not) (?:shine|shining|blow|blowing))\b',
 'Radioactive waste': r'\b(?:nuclear waste|radioactive waste|spent (?:nuclear )?fuel|high[ -]level waste|low[ -]level waste|geological repositor\w*|geologic repositor\w*|deep (?:geological|geologic) disposal|waste (?:canisters?|casks?)|fuel reprocessing)\b',
 'Safety and health': r'\b(?:reactor (?:accident|safety|meltdown)|nuclear (?:accident|safety|disaster)|radiation (?:exposure|dose|risk|sickness|protection|damage)|radiological (?:risk|protection|hazard)|passive safety|loss of coolant|safety injection|core damage|core melt|health (?:effects|impacts|risks) of radiation)\b',
 'Biodiversity and ecosystems': r'\b(?:biodiversity|ecosystem (?:damage|recovery|effects|impacts)|habitat (?:loss|destruction|damage)|endangered species|effects on (?:wildlife|ecosystems)|impacts on (?:wildlife|ecosystems))\b',
 'Water and resource use': r'\b(?:cooling water|water (?:consumption|withdrawals?)|thermal pollution|land (?:use|footprint|requirements?)|uranium (?:mining|resources?|reserves?|suppl\w*|availability)|mining uranium|seawater uranium|fuel resources?|material requirements?)\b',
 'Economic viability': r'\b(?:construction costs?|capital costs?|leveli[sz]ed cost|cost overruns?|construction delays?|decommissioning costs?|cost of (?:nuclear|electricity|energy)|(?:nuclear|electricity|energy) (?:costs?|prices?)|electricity bills?|nuclear (?:financing|finance)|economic (?:viability|competitiveness)|cost competitive|cost competitiveness)\b',
 'Energy security and resilience': r'\b(?:energy (?:security|independence)|fuel[ -]supply security|import dependence|dependence on (?:foreign|russian|imported)|dependen\w* on russia|security of (?:energy|fuel) supply|attacks? on nuclear (?:power )?plants?|(?:nuclear|power) (?:plants?|facilities) (?:under attack|in war zones?))\b',
 'Justice and intergenerational impacts': r'\b(?:future generations|intergenerational|environmental justice|energy justice|indigenous (?:rights|consent)|community consent|distribution of (?:benefits|risks|harms)|disproportionate(?:ly)? (?:burdens?|impacts?|affected))\b',
}
compiled = {name: re.compile(pattern, re.I) for name, pattern in rules.items()}
(OUT / 'topic_rules.json').write_text(json.dumps(rules, indent=2), encoding='utf-8')

# Inclusive caption indexes; these ranges were read with their surrounding context.
# For these documents the assessed ranges replace the lexical pass entirely.
manual = {
 'Ud_E5YD5D38': [
  (0, 24, ['Low-carbon electricity', 'Rationalization'], 'Explains condensable versus persistent gases and uses the fossil-fuel feedback mechanism to justify nuclear as clean.'),
 ],
 'Ptrdh1waEzU': [
  (0, 7, ['Safety and health', 'Authorization'], 'Invokes an international institution definition as the basis for passive-safety categories; caption institution wording retained.'),
  (8, 24, ['Safety and health', 'Rationalization'], 'Examples explain how passive systems mitigate hazards. Final caption ends mid-sentence; no completion supplied.'),
 ],
 'HqelV0ewakE': [
  (16, 20, ['Safety and health'], 'Material failure and improvement of nuclear safety; material reliability is not electricity-supply reliability.'),
  (25, 34, ['Low-carbon electricity', 'Reliability', 'Safety and health', 'Rationalization'], 'Dependable carbon-free power and practical applications justify development; confidence in material safety is required.'),
  (54, 58, ['Energy security and resilience'], 'Explicitly connects the research to energy security. General open questions are not treated as a specific evidence limitation.'),
 ],
 'Mby5oFWK3w8': [
  (0, 10, ['Water and resource use', 'Statistics and quantitative comparisons', 'Rationalization'], 'A less-than-0.1-percent land estimate and technology comparison justify choosing nuclear when land use is the priority.'),
 ],
 'j7f-K73aMW8': [
  (15, 52, ['Economic viability', 'Rationalization'], 'Funding and technological development are used to explain comparative construction costs.'),
  (55, 94, ['Statistics and quantitative comparisons', 'Rationalization'], 'Numerical conversion efficiencies are compared to justify a nuclear advantage under stated geography. Efficiency is not grid reliability.'),
  (95, 121, ['Low-carbon electricity', 'Water and resource use', 'Uncertainty and limitations', 'Rationalization'], 'Operational zero-emission comparison is qualified by mining and fuel preparation boundaries.'),
  (122, 138, ['Water and resource use', 'Statistics and quantitative comparisons', 'Rationalization'], 'Land requirements for equal production, including 360-fold and 75-fold comparisons, justify nuclear land advantage.'),
  (139, 175, ['Economic viability', 'Statistics and quantitative comparisons', 'Rationalization'], 'Longer plant lifetime is used to qualify the upfront cost comparison.'),
  (176, 239, ['Radioactive waste', 'Safety and health', 'Rationalization'], 'Compares containment, waste volume, toxicity and radioactive decay to assess waste trade-offs. Spoken claims are retained without factual endorsement.'),
  (240, 298, ['Reliability', 'Rationalization'], 'Contrasts stable nuclear generation with weather and time dependence and storage constraints.'),
  (299, 324, ['Water and resource use', 'Statistics and quantitative comparisons', 'Rationalization'], 'Defines sustainability as fuel duration; acknowledges reactor extensions to hundreds of thousands of years but awards the comparison to renewables. No binary overall position is inferred.'),
  (325, 363, ['Low-carbon electricity', 'Rationalization'], 'A geographically adapted generation mix is justified by decarbonization and differing resource capabilities.'),
 ],
 'pDfhcR8YWS0': [
  (0, 14, ['Radioactive waste', 'Safety and health', 'Justice and intergenerational impacts', 'Statistics and quantitative comparisons', 'Rationalization'], 'A future-warning question is answered with containment mass and radiation detection; multiple voices are not attributed.'),
  (15, 27, ['Radioactive waste', 'Justice and intergenerational impacts', 'Rationalization'], 'Preserving hazard-location knowledge is debated; the response argues for engineer access. Mention of myths alone does not establish Mythopoesis.'),
 ],
 'vib-WK_rib0': [],
 'MZ7fIyJ0fOw': [
  (21, 26, ['Statistics and quantitative comparisons'], 'Quoted scientist compares proposed thermal load with statewide electricity demand; surrounding narration is not attributed to him.'),
  (33, 38, ['Statistics and quantitative comparisons', 'Rationalization'], 'Quoted scientist uses efficiency and power requirements to explain rejected heat in the valley.'),
  (52, 55, ['Uncertainty and limitations'], 'Quoted scientist explicitly identifies supply-chain questions and lack of demonstration at the proposed scale.'),
 ],
 'qlbAof7-RLo': [
  (0, 81, ['Safety and health', 'Statistics and quantitative comparisons'], 'Narrates reactor accident mechanisms, quantified consequences and resulting shutdown rule. Empirical verification of the historical account has not been performed.'),
  (20, 83, ['Mythopoesis'], 'Accident narrative culminates in a stated warning about control of reactors; not treated as an overall sustainability judgment.'),
 ],
}
(OUT / 'assessed_ranges.json').write_text(json.dumps(manual, indent=2), encoding='utf-8')

def clean(text):
    return re.sub(r'\s+', ' ', text).strip()

def timestamp(seconds):
    milliseconds = round(seconds * 1000)
    return f'{milliseconds//3600000:02}:{milliseconds//60000%60:02}:{milliseconds//1000%60:02}.{milliseconds%1000:03}'

def blocks(segments, video):
    if video in manual:
        boundaries = {0, len(segments)}
        for a, b, _, _ in manual[video]:
            if b >= len(segments):
                raise ValueError(f'Caption range exceeds source: {video} {b}')
            boundaries.update([a, b + 1])
        edges = sorted(boundaries)
        return [(a, b - 1) for a, b in zip(edges, edges[1:])]
    result, start, words = [], 0, 0
    for i, segment in enumerate(segments):
        text = clean(segment['text'])
        # A visible speaker-turn marker starts a separate block.
        if i > start and text.startswith('>>'):
            result.append((start, i - 1))
            start, words = i, 0
        words += len(text.split())
        sentence_end = bool(re.search(r'[.!?]["\u201d\u2019]*$', text))
        if (words >= 55 and sentence_end) or words >= 150:
            result.append((start, i))
            start, words = i + 1, 0
    if start < len(segments):
        result.append((start, len(segments) - 1))
    return result

def rtf_escape(text):
    out = []
    for char in text:
        n = ord(char)
        if char in '\\{}':
            out.append('\\' + char)
        elif char == '\n':
            out.append('\\par\n')
        elif 32 <= n < 127:
            out.append(char)
        else:
            encoded = char.encode('utf-16-le')
            for i in range(0, len(encoded), 2):
                unit = int.from_bytes(encoded[i:i+2], 'little')
                out.append(f'\\u{unit if unit < 32768 else unit - 65536}?')
    return ''.join(out)

paragraphs, ledger, manifest, block_index = [], [], [], []
latest = {}
for line in (ROOT / 'retrieval_log.jsonl').read_text(encoding='utf-8').splitlines():
    record = json.loads(line)
    latest[record['video_id']] = record

for row in rows:
    vid = row['video_id']
    path = ROOT / 'transcripts' / f'{vid}.json'
    item = dict(row)
    item.update(audio_alignment='Not checked', speaker_attribution='Not established per passage', eligibility='Not finalized')
    if vid == 'uXVuhLJQpLg':
        item.update(work_status='Previously imported; excluded from this batch', import_status='Previously confirmed', assignments='7')
        manifest.append(item)
        continue
    if not path.exists():
        event = latest.get(vid, {})
        item.update(work_status=event.get('status', 'NOT_ATTEMPTED_AFTER_SERVICE_BLOCK'), error_type=event.get('error_type', ''), available_languages=';'.join(event.get('available_languages', [])), import_status='Not imported', assignments='0')
        manifest.append(item)
        continue
    payload = json.loads(path.read_text(encoding='utf-8'))
    segments = payload['segments']
    title = re.sub(r'[^A-Za-z0-9 _-]', '', row['title'])[:42].strip()
    docname = f"{int(row['shortlist_no']):03}_{vid}_{title}"[:63]
    mode = 'Assessed passages' if vid in manual else 'Explicit topic expressions'
    header = [
        '#TEXT' + docname,
        row['title'],
        'Source: ' + row['video_url'] + ' | Shortlist: ' + row['shortlist_no'],
        'Channel: ' + row.get('channel', '') + ' | Publication date in source sheet: ' + row.get('published_date', ''),
        'Contributor listed in source sheet: ' + row.get('scientific_contributor', '') + '. Passage speakers are not established by this metadata.',
        'Captions: ' + payload['language_code'] + (' automatic' if payload['is_generated'] else ' publisher-supplied') + ' | Retrieved: ' + payload['attempted_at'],
        'Coding pass: ' + mode + '. Caption wording retained; whitespace normalized. Timing comes from caption cues; audio alignment and final eligibility remain unchecked.',
    ]
    if vid == 'Ptrdh1waEzU':
        header.append('Source boundary: final caption stops mid-sentence at "loss of off-site".')
    paragraphs.extend(header)
    count = 0
    for number, (a, b) in enumerate(blocks(segments, vid), 1):
        selected = segments[a:b+1]
        text = ' '.join(clean(s['text']) for s in selected)
        begin, end = min(s['start'] for s in selected), max(s['start'] + s['duration'] for s in selected)
        block_id = f'{vid}_B{number:04}'
        choices = {}
        if vid in manual:
            for lo, hi, labels, rationale in manual[vid]:
                if lo <= a and b <= hi:
                    for label in labels:
                        choices[label] = ('passage_assessed', rationale)
        else:
            for label, pattern in compiled.items():
                hits = list(dict.fromkeys(m.group(0) for m in pattern.finditer(text)))
                if hits:
                    choices[label] = ('explicit_topic_expression', 'Topic expression(s): ' + '; '.join(hits) + '. Context and attribution remain to be assessed.')
        paragraphs.append(f'[{timestamp(begin)} - {timestamp(end)}] {block_id} | Caption cues {a + 1}-{b + 1}')
        if choices:
            paragraphs.append('#CODE' + '&&'.join(codes[label]['path'] for label in choices))
        paragraphs.append(text)
        if choices:
            paragraphs.append('#ENDCODE')
        block_index.append(dict(video_id=vid, document_name=docname, block_id=block_id, caption_first=a+1, caption_last=b+1, start_seconds=round(begin,3), end_seconds=round(end,3), text=text))
        for label, (method, rationale) in choices.items():
            ledger.append(dict(video_id=vid, document_name=docname, block_id=block_id, start_seconds=round(begin,3), end_seconds=round(end,3), code_path=codes[label]['path'], code_guid=codes[label]['guid'], method=method, rationale=rationale, text=text))
            count += 1
    item.update(work_status='Transcript and coding pass prepared', import_status='Ready; not yet confirmed', document_name=docname, coding_method=mode, assignments=count, caption_type='Automatic' if payload['is_generated'] else 'Publisher supplied', caption_cues=len(segments), caption_end_seconds=round(max(s['start']+s['duration'] for s in segments),3), raw_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    manifest.append(item)

def write_csv(name, data):
    fields = list(dict.fromkeys(k for row in data for k in row))
    with (OUT/name).open('w', newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(data)

write_csv('coding_ledger.csv', ledger)
write_csv('transcript_blocks.csv', block_index)
write_csv('corpus_status.csv', manifest)
write_csv('remaining_queue.csv', [r for r in manifest if r['import_status']=='Not imported'])
(OUT/'batch_002_058.rtf').write_text('{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0 Calibri;}}\\f0\\fs22\n' + rtf_escape('\n'.join(paragraphs)) + '\\par\n}', encoding='ascii')
counts = dict(Counter(r['method'] for r in ledger))
summary = dict(documents=sum(r['work_status']=='Transcript and coding pass prepared' for r in manifest), assignments=len(ledger), method_counts=counts, remaining=sum(r['import_status']=='Not imported' for r in manifest), blocks=len(block_index), code_counts=dict(Counter(r['code_path'] for r in ledger)), import_status='Ready; not yet confirmed')
(OUT/'batch_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
print(json.dumps(summary, indent=2))
