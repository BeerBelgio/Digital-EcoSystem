#!/usr/bin/env python3
"""Derive source-lock.json from a generated graph.json. Read-only on the graph."""
import argparse
import json
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--graph', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
a = ap.parse_args()
g = json.loads(a.graph.read_text(encoding='utf-8'))
ids = [n['id'] for n in g['nodes']]
p = g['provenance']
lock = {
    'schema': 'sf-public-source-lock-0.1',
    'repository': p['repository'],
    'repository_id': p['repository_id'],
    'commit': p['commit'],
    'tree': p['tree'],
    'parser_blob': p['parser_blob'],
    'project_slugs': sorted(i[len('project:'):] for i in ids if i.startswith('project:')),
    'task_ids': sorted(i[len('task:'):] for i in ids if i.startswith('task:')),
}
a.out.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
