"""Shared read-only loaders for the reporting scripts. Never writes to the MAXQDA project or the ledgers.

Run from Corpus_Continuation/November_17. Three rules live here so every script applies them the same way:

1. Native codings: the latest version row of each coding (max TID), minus codings deleted in MAXQDA (undo_Marker).
   Group moves write extra version rows, so reading Codings without max(TID) double-counts.
2. Analytic codings: native codings minus the initial keyword pass. Native coding IDs 1-1711 are the first import,
   in the order of RST_Review/Coding_ledger_all_imported.csv (row n = coding ID n). Each match is checked by video
   ID and code name; a mismatch stops the run. Rows with method explicit_topic_expression are the keyword pass and
   are left out; passage_assessed rows stay.
3. Effective decision stream: the unnumbered first batch (Contextual_Review/) first, then the numbered batches in
   numeric order. A correction batch replaces its source batches for the records it covers (REPLACES). Records join
   to the project by video ID, so the pilot document named without a record number (record 1) is included.
"""
import collections, csv, glob, sqlite3
from pathlib import Path

PROJECT = 'Nuclear_Sustainability_Scientists_300.mqda'
LEDGER = Path('../../RST_Review/Coding_ledger_all_imported.csv')
KEYWORD_METHOD = 'explicit_topic_expression'
# Batch 106 re-coded records 316-320 from batches 92-96; those codings were removed in MAXQDA before re-import.
REPLACES = {'Contextual_Review_106': ['Contextual_Review_92', 'Contextual_Review_93', 'Contextual_Review_94',
                                      'Contextual_Review_95', 'Contextual_Review_96']}
NATIVE_SQL = ('SELECT ID, TextID, WordID, SegPos1X, SegPos2X FROM (SELECT *, max(TID) FROM Codings GROUP BY ID) '
              'WHERE ID NOT IN (SELECT RowID FROM undo_Marker WHERE TopicID=10 AND FieldID=0 AND Exist=0)')


def connect():
    return sqlite3.connect(Path(PROJECT).resolve().as_uri() + '?mode=ro&immutable=1', uri=True)


def project():
    """Documents, code names and native codings, with each document's record number (joined by video ID)."""
    c = connect()
    docs = {i: n for i, n, _ in c.execute('SELECT ID, Name, max(TID) FROM Texts GROUP BY ID')}
    words = {i: n for i, n, _ in c.execute('SELECT ID, Name, max(TID) FROM Codewords GROUP BY ID')}
    status = {r['video_id']: r['shortlist_no'] for r in csv.DictReader(open('corpus_status.csv', encoding='utf-8-sig'))}
    doc_rec = {}
    for i, n in docs.items():
        hit = [r for v, r in status.items() if v in n]
        if len(hit) != 1: raise SystemExit(f'document {n!r} matches {len(hit)} video IDs')
        doc_rec[i] = hit[0]
    native = [dict(id=i, doc=docs[t], record=doc_rec[t], code=words[w], start=a, end=b)
              for i, t, w, a, b in c.execute(NATIVE_SQL)]
    return docs, doc_rec, native


def keyword_ids(native):
    """IDs of native codings from the initial keyword pass, checked row by row against the ledger."""
    led = list(csv.DictReader(open(LEDGER, encoding='utf-8-sig')))
    vid = {r['video_id'] for r in led}
    out, bad = set(), []
    for x in native:
        if x['id'] > len(led): continue
        r = led[x['id'] - 1]
        if r['video_id'] not in x['doc'] or r['code_path'].split('\\')[-1] != x['code']:
            bad.append(x['id'])
        elif r['method'] == KEYWORD_METHOD:
            out.add(x['id'])
    if bad: raise SystemExit(f'{len(bad)} early codings do not match the ledger row of the same number: {bad[:10]}')
    return out


def analytic(native):
    k = keyword_ids(native)
    return [x for x in native if x['id'] not in k]


def decision_files():
    num = sorted(glob.glob('Contextual_Review_*/decisions.psv'), key=lambda x: int(x.split('_')[-1].split('/')[0]))
    return ['Contextual_Review/decisions.psv'] + num


def decisions(records=None):
    """Effective decision rows: dict(batch, record, first, last, codes, rationale), in batch order.

    records: optional set of record numbers to keep (for example the project's records)."""
    raw = []
    for f in decision_files():
        b = f.split('/')[0]
        for l in open(f):
            if l.startswith('#') or not l.strip(): continue
            p = l.rstrip('\n').split('|')
            raw.append(dict(batch=b, record=p[0], first=p[1], last=p[2], codes=set(p[3].split()), rationale=p[4]))
    covered = collections.defaultdict(set)   # replaced batch -> records re-coded by its correction batch
    for new, olds in REPLACES.items():
        recs = {d['record'] for d in raw if d['batch'] == new}
        for o in olds: covered[o] |= recs
    return [d for d in raw if d['record'] not in covered[d['batch']] and (records is None or d['record'] in records)]


if __name__ == '__main__':
    docs, doc_rec, native = project()
    k = keyword_ids(native)
    recs = set(doc_rec.values())
    d = decisions(recs)
    print(f'documents {len(docs)}; native codings {len(native)}; keyword-pass codings {len(k)}; analytic codings {len(native) - len(k)}')
    print(f'effective decision rows in project records {len(d)}; from the unnumbered batch {sum(x["batch"] == "Contextual_Review" for x in d)}'
          f'; record 1 rows {sum(x["record"] == "1" for x in d)}; batches 92-96 rows for 316-320 '
          f'{sum(x["record"] in {"316","317","318","319","320"} and x["batch"] in REPLACES["Contextual_Review_106"] for x in d)}')
