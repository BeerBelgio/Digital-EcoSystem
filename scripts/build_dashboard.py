#!/usr/bin/env python3
"""Refresh the README Control Room from PROJECTS; standard library only.

Run: python3 scripts/build_dashboard.py [--check]
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "PROJECTS"
README = ROOT / "README.md"
START = "<!-- DES:DASHBOARD:START -->"
END = "<!-- DES:DASHBOARD:END -->"
STATE = {
    "TO_PREPARE": "Da preparare",
    "READY_FOR_CODEX": "Pronto per Codex",
    "IN_CODEX": "In Codex",
    "CODEX_DELIVERED_REVIEW": "Revisione Echo",
    "AWAITING_MATTE_TEST": "Test Matte",
    "FEEDBACK_READY": "Feedback pronto",
    "PAUSED": "In pausa",
    "DONE": "Concluso",
    "COMPLETED": "Completato",
}
PHASE = {"STAGING", "CANDIDATE", "PENDING", "FINAL", "UNVERIFIED"}
RANK = {"HIGH": 0, "MEDIUM": 1, "LOW": 2, "UNVERIFIED": 3}
CLOSED = {"DONE", "COMPLETED"}
HEADING = re.compile(r"^Azione (immediata|in coda|in pausa) — ([A-Z0-9]+-\d{3}) / (.+)$")
FIELDS = re.compile(
    r"\*\*Owner:\*\*[ \t]*([^\n]+?)[ \t]*·[ \t]*"
    r"\*\*Stato:\*\*[ \t]*([A-Z_]+)"
    r"(?:[ \t]*·[ \t]*\*\*Priorità:\*\*[ \t]*([A-Z]+))?[ \t]*\."
)


def clean(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def short(value, limit=62):
    value = str(value).strip()
    return clean(value if len(value) <= limit else value[:limit - 1].rstrip() + "…")


def final_summary(value):
    """Compact and accurate overview; detailed evidence stays in linked STATUS."""
    value = str(value).strip()
    if value == "NON VERIFICATA":
        return "Da verificare"
    if value.lower().startswith("nessuna release pubblica"):
        return "Nessuna release FINAL"
    match = re.search(r"GitHub Release[ /tag]*([0-9]+(?:[.][0-9]+)+)", value, re.I)
    if match:
        return clean("Release " + match.group(1))
    return clean(re.split(r"[ ]*[;—][ ]*", value, maxsplit=1)[0])


def build_summary(value):
    """Avoid cutting sentences or revealing half a long Git SHA in a table."""
    value = str(value).strip()
    value = re.split(r"[ ]*[;—][ ]*", value, maxsplit=1)[0]
    value = re.sub(r"main@[0-9a-f]{8,40}", "main", value, flags=re.I)
    value = value.replace("unreleased main", "main non rilasciata")
    return clean(value)


def status_data(text, path):
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not match:
        raise ValueError(f"{path}: missing status front matter")
    data = {}
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        k, sep, v = line.partition(":")
        if not sep:
            raise ValueError(f"{path}: invalid field {line}")
        if k in data:
            raise ValueError(f"{path}: duplicate status field {k}")
        v = v.strip()
        data[k] = json.loads(v) if v.startswith('"') else v
    required = {"project", "phase", "work_state", "next_owner", "priority", "effort", "build_ref", "observed_at"}
    if missing := required - set(data):
        raise ValueError(f"{path}: missing {sorted(missing)}")
    if any(not isinstance(data[key], str) or not data[key].strip() for key in required):
        raise ValueError(f"{path}: required status fields must be nonempty strings")
    if data["priority"] not in RANK or not str(data["next_owner"]).strip():
        raise ValueError(f"{path}: invalid priority or empty next owner")
    if data["phase"] not in PHASE or data["work_state"] not in STATE:
        raise ValueError(f"{path}: invalid phase or work state")
    # DONE closes the documented work scope, not the build. COMPLETED
    # retains the FINAL requirement for completion of the entire project.
    # tasks_data independently rejects any open declaration in either case.
    if data["work_state"] == "COMPLETED" and data["phase"] != "FINAL":
        raise ValueError(f"{path}: completed project requires FINAL phase")
    final = re.search(r"^\*\*Ultima FINAL/baseline:\*\*\s*(.+)$", text, re.M)
    data["final_ref"] = final.group(1).strip().rstrip(".") if final else "NON VERIFICATA"
    data["paused"] = data["work_state"] == "PAUSED"
    return data


def sections(text):
    """Read real Markdown headings; fenced examples are not task declarations."""
    heads = []
    offset = 0
    fence = None
    visible = []
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^[ \t]*(\x60{3,}|~{3,})", line)
        if marker:
            visible.append(re.sub(r"[^\r\n]", " ", line))
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
        elif fence is None:
            visible.append(line)
            heading = re.match(r"^(#{1,6})[ \t]+([^\r\n]+)", line)
            if heading:
                heads.append((len(heading.group(1)), heading.group(2).strip(), offset, offset + len(line)))
        else:
            visible.append(re.sub(r"[^\r\n]", " ", line))
        offset += len(line)
    prose = "".join(visible)
    if not heads or heads[0][2] > 0:
        yield 0, "preamble", prose[:heads[0][2] if heads else len(prose)]
    for index, (level, title, start, end) in enumerate(heads):
        stop = heads[index + 1][2] if index + 1 < len(heads) else len(text)
        yield level, title, prose[end:stop]


def tasks_data(text, path, status):
    """Count open declarations, never infer missing tasks from prose or STATUS."""
    declared = []
    seen = set()
    for level, title, part in sections(text):
        header = HEADING.fullmatch(title) if level == 2 else None
        action_like = re.match(r"^(?:Azione\b|In coda\b|Altre azioni\b)", title, re.I)
        historical = re.search(r"\b(?:Chiuso|Chiuse|storico|storica|cronologia)\b", title, re.I)
        task_metadata = (re.search(r"\*\*Owner:\*\*", part, re.I)
                         and re.search(r"\*\*Stato:\*\*", part, re.I))
        if header is None:
            if action_like or (task_metadata and not historical):
                raise ValueError(f"{path}: unsupported task heading: {title}")
            continue
        kind, tid, label = header.groups()
        if tid in seen:
            raise ValueError(f"{path}: duplicate task ID: {tid}")
        seen.add(tid)
        fields = list(FIELDS.finditer(part))
        if len(fields) != 1:
            raise ValueError(f"{path}: expected one owner/state/priority record for {tid}")
        owner, state, priority = fields[0].groups()
        owner = owner.strip()
        # Absence is not permission to invent or inherit a task priority.
        priority = priority or "UNVERIFIED"
        if not owner or state not in STATE or priority not in RANK:
            raise ValueError(f"{path}: invalid owner/state/priority for {tid}")
        if kind == "in pausa" and state != "PAUSED":
            raise ValueError(f"{path}: paused heading requires PAUSED for {tid}")
        declared.append({"id": tid, "label": label.strip(), "owner": owner,
                         "state": state, "priority": priority, "kind": kind})

    tasks = [t for t in declared if t["state"] not in CLOSED]
    if status["work_state"] in CLOSED:
        if tasks:
            raise ValueError(f"{path}: completed project still declares open tasks")
        return []

    primary_kind = "in pausa" if status["work_state"] == "PAUSED" else "immediata"
    primary = [t for t in tasks if t["kind"] == primary_kind]
    if len(primary) != 1:
        raise ValueError(f"{path}: must contain exactly one {primary_kind} task")
    first = primary[0]
    if first["state"] != status["work_state"] or first["priority"] != status["priority"]:
        raise ValueError(f"{path}: primary state/priority differs from STATUS")
    # Preserve composite/conditional owners verbatim; check the declared next owner.
    if not re.search(r"(?<![A-Z])" + re.escape(status["next_owner"]) + r"(?![A-Z])", first["owner"]):
        raise ValueError(f"{path}: primary owner differs from STATUS.next_owner")
    next_id = re.match(r"^([A-Z0-9]+-\d{3})(?:[ \t]|$)", status.get("next_action", ""))
    if not next_id or next_id.group(1) != first["id"]:
        raise ValueError(f"{path}: STATUS.next_action must identify the primary task")
    for task in tasks:
        task["primary"] = task is first
        task["effort"] = status["effort"] if task is first else "—"
    return tasks


def history_data(text, name, link):
    matches = list(re.finditer(r"^##[ \t]+(\d{4}-\d{2}-\d{2})(?:[ \t]+[^\r\n]*)?[ \t]*$", text, re.M))
    if not matches:
        return None
    m = matches[0]
    end = matches[1].start() if len(matches) > 1 else len(text)
    lines = re.findall(r"^-\s+(.+)$", text[m.end():end], re.M)
    return (m.group(1), name, lines[0] if lines else "Aggiornamento registrato", link)


def work_row(item):
    return (f"| {item['priority']} | {STATE[item['state']]} | "
            f"[{clean(item['id'])}]({item['url']}) | "
            f"[{clean(item['project'])}](PROJECTS/{item['slug']}/STATUS.md) | "
            f"{clean(item['owner'])} | {item['effort']} | {clean(item['label'])} |")


def source_fingerprint():
    """Content provenance, stable across bot commits and unrelated HEAD changes."""
    paths = [ROOT / "scripts" / "build_dashboard.py"]
    for directory in sorted(PROJECTS.iterdir()):
        if directory.is_dir() and not directory.name.startswith("_"):
            paths.extend(directory / name for name in ("STATUS.md", "NEXT-STEPS.md", "CHANGELOG.md"))
    digest = hashlib.sha256()
    for path in sorted(paths):
        relative = path.relative_to(ROOT).as_posix().encode("utf-8")
        content = path.read_bytes()
        digest.update(relative + b"\0" + str(len(content)).encode("ascii") + b"\0" + content)
    return digest.hexdigest()


def generate():
    projects = []
    tasks = []
    events = []
    ids = set()
    for directory in sorted(PROJECTS.iterdir()):
        if not directory.is_dir() or directory.name.startswith("_"):
            continue
        needed = [directory / n for n in ("STATUS.md", "NEXT-STEPS.md", "CHANGELOG.md")]
        if not all(p.is_file() for p in needed):
            raise ValueError(f"{directory}: incomplete project diary")
        s = status_data(needed[0].read_text(encoding="utf-8"), needed[0])
        nxt = tasks_data(needed[1].read_text(encoding="utf-8"), needed[1], s)
        name = str(s["project"])
        s["slug"] = directory.name
        projects.append(s)
        for t in nxt:
            if t["id"] in ids:
                raise ValueError(f"duplicate task ID: {t['id']}")
            ids.add(t["id"])
            t.update(project=name, slug=directory.name, project_paused=s["paused"], url=f"PROJECTS/{directory.name}/NEXT-STEPS.md")
            tasks.append(t)
        event = history_data(needed[2].read_text(encoding="utf-8"), name, f"PROJECTS/{directory.name}/CHANGELOG.md")
        if event:
            events.append(event)
    if not projects:
        raise ValueError("No project status files")
    tasks.sort(key=lambda t: (RANK[t["priority"]], t["project"].casefold(), t["id"]))
    ready = sum(t["state"] == "READY_FOR_CODEX" for t in tasks)
    review = sum(t["state"] == "CODEX_DELIVERED_REVIEW" for t in tasks)
    testing = sum(t["state"] == "AWAITING_MATTE_TEST" for t in tasks)
    paused = sum(t["state"] == "PAUSED" for t in tasks)
    lines = [
        "## 01 / WORK QUEUE", "",
        f"**Ready for Codex: {ready} · Echo review: {review} · Matte testing: {testing} · In pausa: {paused}**", "",
        "Tutte le attività aperte, ordinate per priorità, progetto e ID. UNVERIFIED indica una priorità non ancora assegnata; non viene ereditata dal progetto.",
        "**DONE riguarda il perimetro chiuso; FINAL riguarda una build. I gate tecnici rimangono distinti.**", "",
        "| Priorità | Stato | ID / scheda | Progetto | Prossimo responsabile | Effort | Prossima azione |",
        "|---|---|---|---|---|---|---|",
        *(work_row(t) for t in tasks), "",
        "## 02 / PROJECT STATUS", "",
        "Sintesi leggibile senza troncature; apri la scheda del progetto per build, evidenze e limiti completi. La fase riguarda la build corrente, non necessariamente il prodotto pubblico.", "",
        "| Progetto | Baseline / build in corso | Fase · Owner |",
        "|---|---|---|",
    ]
    for p in sorted(projects, key=lambda x: (RANK.get(x["priority"], 99), x["project"])):
        link = f"[**{clean(p['project'])}**](PROJECTS/{p['slug']}/STATUS.md)"
        if p.get("diary_warning"):
            link += " [STATO DA RICONCILIARE]"
        last = final_summary(p["final_ref"])
        build = build_summary(p["build_ref"])
        lines.append(f"| {link} | **FINAL:** {last}<br>**In corso:** {build} | {p['phase']} · {clean(p['next_owner'])} |")
    lines += ["", "## 03 / RECENT ACTIVITY", "",
              "Ultimo evento documentato per progetto; eventi dello stesso giorno non sono ordinati cronologicamente tra loro.", ""]
    for date, name, description, url in sorted(events, key=lambda x: (-int(x[0].replace("-", "")), x[1]))[:8]:
        lines.append(f"- **{date} · [{clean(name)}]({url})** — {short(description, 125)}")
    pub = sum("GitHub Release" in p["final_ref"] for p in projects)
    identified = sum(p["build_ref"] != "UNVERIFIED" for p in projects)
    lines += ["", "## 04 / DEVELOPMENT ACTIVITY", "",
              f"**{len(projects)}** progetti censiti · **{len(tasks)}** attività aperte con ID · **{identified}** schede con build_ref valorizzato · **{pub}** progetti con una GitHub Release esplicita nei diari.",
              "", "build_ref valorizzato è un indicatore documentale esistente, non un conteggio di build verificate. La definizione di artefatto identificato resta da approvare.",
              "", f"**Impronta fonti dashboard (SHA-256):** {source_fingerprint()[:12]}. Derivata dai tre diari operativi di ogni progetto e dal generatore; indipendente da HEAD e dai commit automatici.",
              "", "Cicli di feedback, tempo di sviluppo e token: **non misurati**. Nessun dato privato viene esportato su profili pubblici.",
              "", "> Dashboard derivata da PROJECTS/*/{STATUS,NEXT-STEPS,CHANGELOG}.md. Ultima data delle osservazioni: **" + max(str(p["observed_at"]) for p in projects) + "**. Una data di osservazione non è una verifica runtime.", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="Validate without writing; fail on invalid or stale input")
    args = ap.parse_args()
    try:
        source = README.read_text(encoding="utf-8")
        if source.count(START) != 1 or source.count(END) != 1 or source.index(START) > source.index(END):
            raise ValueError("README dashboard markers missing/duplicated or out of order")
        content = generate()
        begin = source.index(START) + len(START)
        end = source.index(END)
        result = source[:begin] + "\n" + content + "\n" + source[end:]
    except (ValueError, OSError) as exc:
        print(f"::error title=Control Room validation::{exc}. README unchanged.")
        raise SystemExit(1) from None
    if args.check:
        if source != result:
            raise SystemExit("README dashboard is out of sync: run scripts/build_dashboard.py")
        print("Dashboard is current")
    elif result != source:
        README.write_text(result, encoding="utf-8")
        print("Dashboard generated")
    else:
        print("Dashboard already current; no write")


if __name__ == "__main__":
    main()
