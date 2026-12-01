"""Collect captions for the 20 extension records drawn from the source pool (Videos sheet).

Writes Corpus_Continuation/browser_exports_extension/<id>.txt in the same layout as the
browser exports (one cue per line, displayed start time), plus a JSON copy with exact
starts and durations. Wording is kept as returned; nothing is repaired.
"""
import json, sys, time
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / '_packages'))
from youtube_transcript_api import YouTubeTranscriptApi

IDS = ['wshSZiAdWZ4','NGlABqLP8rA','cJCWuNOLwKo','KLKie_vWfxE','qdEsUWw36PA','Ini3tXWM3Jo','Hm0z5ubPUeo',
       '2h1K_WYLIr0','3_2KvmfdUAw','kuuKRRozDHc','dXqRVPbbiVg','DwawZtcUZ80','0g0_sg98J8o','c1QmB5bW_WQ',
       'PZncrOwiTZg','-4upY461OrM','xKX9mFtBuew','Bo-JTg9-CDo','6c_H69pj26s','afjYFxL9118']
if len(sys.argv) > 1:
    IDS = sys.argv[1:]
out = ROOT / 'browser_exports_extension'; out.mkdir(exist_ok=True)
api = YouTubeTranscriptApi()
def stamp(s):
    s = int(s); h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f'{h}:{m:02}:{sec:02}' if h else f'{m}:{sec:02}'
log = []
for vid in IDS:
    if (out / f'{vid}.txt').exists():
        continue
    try:
        listing = api.list(vid)
        tracks = [(t.language_code, t.is_generated) for t in listing]
        english = [t for t in listing if t.language_code == 'en' or t.language_code.startswith('en-')]
        manual = [t for t in english if not t.is_generated]
        chosen = (manual or english or [None])[0]
        if chosen is None:
            log.append(dict(video_id=vid, result='No English track', tracks=tracks)); continue
        fetched = chosen.fetch()
        if not chosen.is_generated and len(fetched.snippets) < 10:
            # Manual track effectively empty: fall back to the auto-generated English track.
            auto = [t for t in english if t.is_generated]
            if auto:
                chosen = auto[0]; fetched = chosen.fetch()
        lines = [f'[{stamp(s.start)}] {s.text}' for s in fetched.snippets]
        header = ['YouTube transcript', f'Video ID: {vid}', f'Language: {chosen.language_code}',
                  'Captions: ' + ('auto-generated' if chosen.is_generated else 'manual'),
                  'Retrieved with: youtube-transcript-api (caption track, not the browser transcript panel)',
                  'Tracks: ' + ', '.join(f'{c}{"(asr)" if g else ""}' for c, g in tracks), '']
        (out / f'{vid}.txt').write_text('\n'.join(header + lines) + '\n', encoding='utf-8')
        (out / f'{vid}.json').write_text(json.dumps([dict(text=s.text, start=s.start, duration=s.duration) for s in fetched.snippets], ensure_ascii=False), encoding='utf-8')
        log.append(dict(video_id=vid, result='Saved', language=chosen.language_code, generated=chosen.is_generated, cues=len(lines)))
    except Exception as exc:
        log.append(dict(video_id=vid, result=type(exc).__name__))
    time.sleep(2)
with (ROOT / 'retrieval_log_extension.jsonl').open('a', encoding='utf-8') as f:
    for entry in log:
        f.write(json.dumps(dict(entry, at=datetime.now(timezone.utc).isoformat())) + '\n')
for entry in log: print(entry)
