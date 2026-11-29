import csv
import json
import re
import shutil
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
dest = root / 'browser_exports'
dest.mkdir(exist_ok=True)
source = Path(sys.argv[1])
if not source.is_dir():
    raise FileNotFoundError(source)
for file in source.glob('youtube-*.txt'):
    text = file.read_text(encoding='utf-8')
    match = re.search(r'^Video ID: (.+)$', text, re.M)
    if match and re.fullmatch(r'[\w-]{11}', match[1].strip()):
        shutil.copyfile(file, dest / (match[1].strip() + '.txt'))
with (root/'Ready_to_import/remaining_queue.csv').open(encoding='utf-8-sig') as file:
    records = list(csv.DictReader(file))
exceptions_path = root/'browser_exceptions.json'
exceptions = json.loads(exceptions_path.read_text(encoding='utf-8')) if exceptions_path.exists() else {}
remaining = [r['video_id'] for r in records if not (dest/(r['video_id']+'.txt')).exists() and r['video_id'] != 'DSNtNqfCxeM' and r['video_id'] not in exceptions]
(root/'browser_remaining_ids.json').write_text(json.dumps(remaining), encoding='utf-8')
print(json.dumps({'saved':len(list(dest.glob('*.txt'))), 'next':remaining[:10], 'remaining':len(remaining)}))
