#!/usr/bin/env python3
"""Exact count source shared with Control Room, no writes."""
import contextlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
import build_dashboard as dashboard

projects, ids, dated = [], set(), 0
for folder in sorted((root / "PROJECTS").iterdir()):
    if not folder.is_dir() or folder.name.startswith("_"):
        continue
    status_file = folder / "STATUS.md"
    next_file = folder / "NEXT-STEPS.md"
    changelog_file = folder / "CHANGELOG.md"
    if not all(p.is_file() for p in (status_file,next_file,changelog_file)):
        raise ValueError(f"Incomplete diary: {folder}")
    status = dashboard.status_data(status_file.read_text(encoding="utf-8"), status_file)
    # Control Room emits GitHub warning annotations on stdout for diary drift.
    # Preserve warnings on stderr, keeping stdout machine-readable JSON only.
    with contextlib.redirect_stdout(sys.stderr):
        tasks = dashboard.tasks_data(next_file.read_text(encoding="utf-8"), next_file, status)
    for task in tasks:
        if task["id"] in ids:
            raise ValueError(f"Duplicate task ID: {task['id']}")
        ids.add(task["id"])
    dated += len(re.findall(r"^## \d{4}-\d{2}-\d{2}", changelog_file.read_text(encoding="utf-8"), re.M))
    projects.append(status)
if not projects:
    raise ValueError("No projects")
print(json.dumps({
    "projects":len(projects),
    "activities":len(ids),
    "projects_with_artifact":sum(p["build_ref"]!="UNVERIFIED" for p in projects),
    "projects_with_release":sum("GitHub Release" in p["final_ref"] for p in projects),
    "changelog_sections":dated
},sort_keys=True))
