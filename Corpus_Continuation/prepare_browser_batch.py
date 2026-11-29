import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'Browser_batch'
OUT.mkdir(exist_ok=True)
table = json.loads((ROOT/'source_snapshot.json').read_text(encoding='utf-8'))['shortlist']['values']
rows = [dict(zip(table[0], r)) for r in table[1:] if len(r) > 1]
with (ROOT/'Ready_to_import/corpus_status.csv').open(encoding='utf-8-sig') as f:
    prior = {r['video_id']:r for r in csv.DictReader(f)}
exceptions = json.loads((ROOT/'browser_exceptions.json').read_text(encoding='utf-8'))
patterns = {name:re.compile(pattern,re.I) for name,pattern in json.loads((ROOT/'Ready_to_import/topic_rules.json').read_text()).items()}
assessed = json.loads((ROOT/'browser_assessed_ranges.json').read_text(encoding='utf-8'))
ns = {'q':'urn:QDA-XML:codebook:1.0'}
code_map = {}
for parent in ET.parse(r'D:\RST research\Nuclear_Sustainability_Codebook_v01.qdc').findall('q:Codes/q:Code',ns):
    for code in parent.findall('q:Code',ns):
        code_map[code.get('name')] = (parent.get('name')+'\\'+code.get('name'),code.get('guid'))

def csvfile(name, rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)

def escape(text):
    result=[]
    for char in text:
        if char in '\\{}': result.append('\\'+char)
        elif char=='\n': result.append('\\par\n')
        elif 32<=ord(char)<127: result.append(char)
        else:
            data=char.encode('utf-16-le')
            for n in range(0,len(data),2):
                unit=int.from_bytes(data[n:n+2],'little')
                result.append(f'\\u{unit if unit<32768 else unit-65536}?')
    return ''.join(result)

def parse(file):
    raw=file.read_text(encoding='utf-8')
    meta={}
    for key in ['Video ID','Language','Captions']:
        m=re.search(r'^'+re.escape(key)+r': (.+)$',raw,re.M)
        meta[key]=m[1].strip() if m else ''
    cues=[]
    for line in raw.splitlines():
        match=re.match(r'^\[((?:\d+:)?\d+:\d+(?:\.\d+)?)\]\s?(.*)$',line)
        if match:
            seconds=0
            for part in match[1].split(':'): seconds=seconds*60+float(part)
            cues.append({'start_seconds':seconds,'timestamp':match[1],'text':match[2]})
        elif cues and line.strip(): cues[-1]['text']+='\n'+line
    if not cues or meta['Video ID']!=file.stem: raise ValueError(f'Unusable export: {file}')
    return meta,cues

def groups(cues, vid):
    if vid in assessed:
        boundaries={0,len(cues)}
        for a,b,_,_ in assessed[vid]:
            if b>=len(cues):raise ValueError(f'Assessed cue boundary exceeds source: {vid}')
            boundaries.update((a,b+1))
        edges=sorted(boundaries)
        return [(a,b-1) for a,b in zip(edges,edges[1:])]
    a=0;words=0;result=[]
    for i,cue in enumerate(cues):
        text=re.sub(r'\s+',' ',cue['text']).strip()
        if i>a and text.startswith('>>'):
            result.append((a,i-1));a=i;words=0
        words+=len(text.split())
        if (words>=55 and re.search(r'[.!?]["\u201d\u2019]*$',text)) or words>=150:
            result.append((a,i));a=i+1;words=0
    if a<len(cues):result.append((a,len(cues)-1))
    return result

paras=[];ledger=[];blocks=[];manifest=[];documents=[]
for row in rows:
    vid=row['video_id'];file=ROOT/'browser_exports'/f'{vid}.txt';item=dict(row)
    if prior[vid]['import_status']!='Not imported':
        item.update(work_status='Previously imported',import_status=prior[vid]['import_status']);manifest.append(item);continue
    if not file.exists():
        item.update(work_status=exceptions.get(vid,'No English track in earlier retrieval' if vid=='DSNtNqfCxeM' else 'Browser retrieval pending'),import_status='Not imported');manifest.append(item);continue
    meta,cues=parse(file)
    title=re.sub(r'[^A-Za-z0-9 _-]','',row['title'])[:42].strip()
    name=f"{int(row['shortlist_no']):03}_{vid}_{title}"[:63]
    english=meta['Language']=='en' or meta['Language'].startswith('en-')
    if not english:
        item.update(work_status='Caption language or recognition issue; retained outside coded import',import_status='Held outside import',language=meta['Language'],caption_type=meta['Captions'],cue_count=len(cues),raw_sha256=hashlib.sha256(file.read_bytes()).hexdigest())
        manifest.append(item)
        continue
    paras.extend([
        '#TEXT'+name,row['title'],
        'Source: '+row['video_url']+' | Shortlist: '+row['shortlist_no'],
        'Channel: '+row.get('channel','')+' | Publication date in source sheet: '+row.get('published_date',''),
        'Contributor listed in source sheet: '+row.get('scientific_contributor','')+'. This metadata does not identify every passage speaker.',
        'Caption source: YouTube transcript exported through the PC browser. Language: '+meta['Language']+'. Captions: '+meta['Captions']+'.',
        'Timing: source cue start times only, as displayed in the export. End times and subsecond timing are not supplied. Whitespace normalized; wording retained.',
        'Coding pass: '+('assessed passages' if vid in assessed else 'explicit topic expressions')+'. Caption wording retained. Audio alignment, speaker attribution and final eligibility remain unfinished.',
    ])
    count=0
    for n,(a,b) in enumerate(groups(cues,vid),1):
        text=' '.join(re.sub(r'\s+',' ',c['text']).strip() for c in cues[a:b+1])
        bid=f'{vid}_B{n:04}'
        found={label:list(dict.fromkeys(m.group(0) for m in pat.finditer(text))) for label,pat in patterns.items()} if english else {}
        found={label:matches for label,matches in found.items() if matches}
        rationales={label:'Topic expression(s): '+'; '.join(matches)+'. Context and speaker attribution remain to be assessed.' for label,matches in found.items()}
        method='explicit_topic_expression'
        if vid in assessed:
            found={};rationales={};method='passage_assessed'
            for low,high,labels,rationale in assessed[vid]:
                if low<=a and b<=high:
                    for label in labels:found[label]=[];rationales[label]=rationale
        paras.append(f"[{cues[a]['timestamp']}; last cue starts {cues[b]['timestamp']}] {bid} | Caption cues {a+1}-{b+1}")
        if found:paras.append('#CODE'+'&&'.join(code_map[label][0] for label in found))
        paras.append(text)
        if found:paras.append('#ENDCODE')
        block=dict(video_id=vid,document_name=name,block_id=bid,first_cue_start_seconds=cues[a]['start_seconds'],last_cue_start_seconds=cues[b]['start_seconds'],segment_end_seconds='',caption_first=a+1,caption_last=b+1,text=text)
        blocks.append(block)
        for label,matches in found.items():
            ledger.append({**block,'code_path':code_map[label][0],'code_guid':code_map[label][1],'method':method,'rationale':rationales[label]});count+=1
    item.update(work_status='Transcript and coding pass prepared',import_status='Ready; not yet confirmed',document_name=name,assignments=count,coding_method='Assessed passages' if vid in assessed else 'Explicit topic expressions',language=meta['Language'],caption_type=meta['Captions'],cue_count=len(cues),raw_sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    manifest.append(item);documents.append(item)
csvfile('coding_ledger.csv',ledger);csvfile('transcript_blocks.csv',blocks);csvfile('corpus_status.csv',manifest)
csvfile('remaining_queue.csv',[r for r in manifest if r['import_status'] in ('Not imported','Held outside import')])
if documents:
    (OUT/'browser_transcripts_coded.rtf').write_text('{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0 Calibri;}}\\f0\\fs22\n'+escape('\n'.join(paras))+'\\par\n}',encoding='ascii')
summary=dict(prepared_at=datetime.now(timezone.utc).isoformat(),documents=len(documents),assignments=len(ledger),blocks=len(blocks),words=sum(len(b['text'].split()) for b in blocks),language_counts=dict(Counter(d['language'] for d in documents)),caption_type_counts=dict(Counter(d['caption_type'] for d in documents)),remaining_without_import_file=sum(r['import_status']=='Not imported' for r in manifest),import_status='Ready; not yet confirmed')
summary.update(method_counts=dict(Counter(r['method'] for r in ledger)),held_caption_tracks=sum(r['import_status']=='Held outside import' for r in manifest),assessment_document_count=sum(r.get('coding_method')=='Assessed passages' for r in manifest))
(OUT/'batch_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
