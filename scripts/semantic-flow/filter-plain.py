#!/usr/bin/env python3
"""Align plain-language summaries with a graph, marking stale entries.

Input plain store: {source: {"sha256", "it": {"evento","testo"}, "en": {...}}}
Output: {"it": {source: {"evento","testo","stale"}}, "en": {...}}
Nothing is dropped: a summary that no longer matches is flagged, never hidden.
"""
import argparse
import hashlib
import json
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--graph', type=Path, required=True)
ap.add_argument('--plain', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
a = ap.parse_args()

g = json.loads(a.graph.read_text(encoding='utf-8'))
store = json.loads(a.plain.read_text(encoding='utf-8'))
docs = {}
for n in g['nodes']:
    for d in n.get('documents', []):
        docs.setdefault(d['source'], hashlib.sha256(d['text'].encode('utf-8')).hexdigest())

out = {'it': {}, 'en': {}}
for src, digest in docs.items():
    e = store.get(src)
    if not e:
        continue
    stale = e.get('sha256') != digest
    for lang in ('it', 'en'):
        loc = e.get(lang) or {}
        out[lang][src] = {'evento': loc.get('evento'), 'testo': loc.get('testo', []), 'stale': stale}
a.out.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
print(f"plain: {len(out['it'])} voci · {sum(1 for v in out['it'].values() if not v['stale'])} valide · {sum(1 for v in out['it'].values() if v['stale'])} non aggiornate")
