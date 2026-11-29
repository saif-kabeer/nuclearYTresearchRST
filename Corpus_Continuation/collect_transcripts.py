import csv, json, sys, time
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / '_packages'))
from youtube_transcript_api import YouTubeTranscriptApi
import requests

class TimedSession(requests.Session):
    def request(self, *args, **kwargs):
        kwargs.setdefault('timeout', 25)
        return super().request(*args, **kwargs)

source = json.loads((ROOT / 'source_snapshot.json').read_text(encoding='utf-8'))
table = source['shortlist']['values']
rows = [dict(zip(table[0], r)) for r in table[1:] if len(r)>1]
dest = ROOT / 'transcripts'
dest.mkdir(exist_ok=True)
api = YouTubeTranscriptApi(http_client=TimedSession())
logpath = ROOT / 'retrieval_log.jsonl'
systemic = 0
previous = {}
if logpath.exists():
    for line in logpath.read_text(encoding='utf-8').splitlines():
        entry = json.loads(line)
        previous[entry['video_id']] = entry
for r in rows:
    vid = r['video_id']
    if vid == 'uXVuhLJQpLg' or (dest / f'{vid}.json').exists():
        continue
    if previous.get(vid, {}).get('status') == 'NO_ENGLISH_CAPTION_TRACK':
        continue
    result = {'video_id':vid, 'shortlist_no':r['shortlist_no'], 'source_url':r['video_url'], 'attempted_at':datetime.now(timezone.utc).isoformat()}
    try:
        tracks = list(api.list(vid))
        en = [t for t in tracks if t.language_code == 'en' or t.language_code.startswith('en-')]
        if not en:
            result.update(status='NO_ENGLISH_CAPTION_TRACK', available_languages=[t.language_code for t in tracks])
        else:
            track = sorted(en, key=lambda t: (t.is_generated, t.language_code != 'en'))[0]
            fetched = track.fetch()
            payload = {**result, 'language':track.language, 'language_code':track.language_code, 'is_generated':track.is_generated, 'segments':fetched.to_raw_data(), 'audio_verified':False}
            (dest / f'{vid}.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2),encoding='utf-8')
            (dest / f'{vid}.txt').write_text('\n'.join(s['text'] for s in payload['segments']),encoding='utf-8')
            result.update(status='CAPTIONS_RETRIEVED', segments=len(payload['segments']), characters=sum(len(s['text']) for s in payload['segments']))
        systemic = 0
    except Exception as e:
        result.update(status='RETRIEVAL_FAILED', error_type=type(e).__name__, error=str(e)[:1400])
        systemic = systemic+1 if type(e).__name__ in ('IpBlocked','RequestBlocked','ConnectionError','YouTubeRequestFailed') else 0
    with logpath.open('a',encoding='utf-8') as f:
        f.write(json.dumps(result,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('error','source_url','attempted_at')},ensure_ascii=True),flush=True)
    if systemic >= 3:
        print('STOPPED: three consecutive service/network blocks; remaining records not attempted.',flush=True)
        break
    time.sleep(5)
