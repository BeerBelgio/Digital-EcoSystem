#!/usr/bin/env python3
"""Conservative local structural check, not a privacy or legal clearance."""
from pathlib import Path
import os
import json
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import identity_source

ALLOWED_DIRS = {"FOUNDATION", "SYSTEM", "PROJECTS", "ARCHITECTURE", "RESEARCH", "SKILLS", "SEMANTIC-FLOW", "scripts", "tests"}
AUTHORIZED_IDENTITIES = 'SYSTEM/ATTRIBUTION/authorized-identities.json'
# Optional workflow path; no general .github allowlist. The draft stays outside
# the publishable tree until explicitly activated.
CI_DIRS = {'.github', '.github/workflows'}
CI_FILES = {
    '.github/workflows/document-validation.yml',
    '.github/workflows/attribution-probe.yml',
    '.github/workflows/recovery-notification.yml',
    '.github/workflows/recovery-source.yml',
    '.github/workflows/mc01-attribution-v1.yml',
    '.github/workflows/mc01-controlled-receipt-v1.yml',
    '.github/workflows/mc01-controlled-receipt.yml',
    '.github/workflows/semantic-flow-pages.yml',
    '.github/workflows/des-premerge.yml',
    '.github/workflows/attribution-identity.yml',
    '.github/workflows/attribution-identity-caller.yml',
}
MC01_SOFTWARE = {'SYSTEM/ATTRIBUTION/MC01/v1/mc01_probe.py'}
SF_SITE_FILES = {'SEMANTIC-FLOW/index.html'}
MC01_FRONTIER = 'SYSTEM/ATTRIBUTION/MC01/commits-frontier.json'
MANDATE_DIR = 'SYSTEM/ATTRIBUTION/mandates'
MANDATE_FILE = re.compile(r'SYSTEM/ATTRIBUTION/mandates/pr-[1-9][0-9]*\.json')
OPTIONAL_ROOT = {"LICENSE.md", "LICENSE-MIT.txt", ".nojekyll", "index.html"}
BRAND_DIRS = {"assets", "assets/brand"}
BRAND_FILES = {"assets/brand/des-wordmark-light.svg", "assets/brand/des-wordmark-dark.svg"}
REQUIRED_ROOT = {"README.md", "AGENTS.md", "CHANGELOG.md", "NOTICE.md"}
PLAIN_BEGIN = '<!-- plain:begin -->'
PLAIN_END = '<!-- plain:end -->'
PLAIN_HEAD = re.compile(r'^> \*\*In plain words\*\* \(English, non-normative\) · revised \d{4}-\d{2}-\d{2}$')
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^\s()]+)(?:\s+\"[^\n]*?\")?\)")
# Deliberately limited scanner: known token-like patterns only; never prints match values.
TOKEN = re.compile(r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|gh[osru]_[A-Za-z0-9]{30,})\b|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")

def passive_svg(s):
    # The only authorized assets are simple original wordmark derivatives.
    body=re.sub(r'^\s*<\?xml\s+[^?]*\?>','',s,count=1)
    if re.search(r'<!DOCTYPE|<!ENTITY|<\?',body,re.I): return False
    try: svg=ET.fromstring(s)
    except ET.ParseError: return False
    ns='{http://www.w3.org/2000/svg}'
    allowed={'svg':{'viewBox'}, 'title':set(), 'g':{'transform'},
             'path':{'d','transform'}, 'line':{'x1','x2','y1','y2','transform'},
             'circle':{'cx','cy','r','transform'}}
    paint={'fill','stroke','stroke-width','stroke-linecap','stroke-linejoin'}
    if svg.tag != ns+'svg': return False
    for e in svg.iter():
        if not e.tag.startswith(ns): return False
        tag=e.tag[len(ns):]
        if tag not in allowed or set(e.attrib)- (allowed[tag] | (paint if tag in {'path','line','circle','g'} else set())): return False
        if any(re.search(r'url\s*\(|javascript:|https?:|data:',v,re.I) for v in e.attrib.values()): return False
        if any(e.get(k) not in {None,'none','#000000','#ffffff'} for k in ('fill','stroke')): return False
    return True

def valid_authorized_identities(raw):
    try:
        identity_source.parse(raw)
    except (ValueError, UnicodeError, RecursionError):
        return False
    return True


def valid_frontier(raw):
    # Only the canonical public marker is admitted, never the private seal or approval.
    try:
        d = json.loads(raw)
    except (ValueError, UnicodeError):
        return False
    return (isinstance(d, dict)
            and set(d) == {'challenge', 'repository', 'schema', 'scope', 'seal_sha256'}
            and d['repository'] == '1478953693'
            and d['schema'] == 'mc01-commits-frontier-marker/1'
            and d['scope'] == 'TRANSITION_ONLY_NO_CREDIT'
            and all(isinstance(d[k], str) and re.fullmatch(r'[a-f0-9]{64}', d[k])
                    for k in ('challenge', 'seal_sha256'))
            and raw == (json.dumps(d, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8'))

def check(root):
    root = Path(root).resolve()
    errors, files, links = [], 0, 0
    for name in sorted(REQUIRED_ROOT):
        if not (root / name).is_file(): errors.append(f"missing root: {name}")
    for name in sorted(ALLOWED_DIRS):
        if not (root / name).is_dir(): errors.append(f"missing directory: {name}")
    for parent, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(dirs)
        for name in list(dirs):
            p = Path(parent) / name
            rel = p.relative_to(root)
            if rel.as_posix() == '.git' and not p.is_symlink():
                dirs.remove(name); continue
            if p.is_symlink():
                errors.append(f"symlink: {rel}"); dirs.remove(name); continue
            if rel.as_posix().startswith(MANDATE_DIR + '/'):
                errors.append(f"unexpected mandate directory: {rel}"); dirs.remove(name); continue
            if rel.parts[0] not in ALLOWED_DIRS and rel.as_posix() not in CI_DIRS | BRAND_DIRS | {'LICENSING'}:
                errors.append(f"unexpected directory: {rel}"); dirs.remove(name)
        for name in sorted(names):
            p = Path(parent) / name; rel = p.relative_to(root)
            if p.is_symlink() or not p.is_file(): errors.append(f"nonregular file: {rel}"); continue
            if len(rel.parts)==1 and name not in REQUIRED_ROOT | OPTIONAL_ROOT:
                errors.append(f"unexpected root file: {rel}"); continue
            if len(rel.parts)>1 and rel.parts[0] not in ALLOWED_DIRS and rel.as_posix() not in CI_FILES | BRAND_FILES | {'LICENSING/README.md'}:
                errors.append(f"unexpected file: {rel}"); continue
            mandate = MANDATE_FILE.fullmatch(rel.as_posix())
            if rel.as_posix().startswith(MANDATE_DIR + '/') and not mandate:
                errors.append(f"unexpected mandate file: {rel}"); continue
            if not mandate and rel.as_posix() not in CI_FILES | {'LICENSE-MIT.txt', 'SYSTEM/RECOVERY-SOURCES.json', AUTHORIZED_IDENTITIES} | BRAND_FILES | MC01_SOFTWARE | SF_SITE_FILES | {MC01_FRONTIER, '.nojekyll', 'index.html'} and p.suffix not in (({'.py'} if rel.parts[0] in {'scripts','tests'} else {'.md', '.json'} if rel.parts[0]=='SKILLS' else {'.md'})):
                errors.append(f"unexpected extension: {rel}"); continue
            try: s = p.read_text(encoding='utf-8')
            except UnicodeError: errors.append(f"not UTF-8: {rel}"); continue
            files += 1
            if TOKEN.search(s): errors.append(f"token-like pattern: {rel}")
            if rel.as_posix() == AUTHORIZED_IDENTITIES:
                if not valid_authorized_identities(p.read_bytes()): errors.append(f"invalid authorized identities: {rel}")
                continue
            if rel.as_posix() == MC01_FRONTIER:
                if not valid_frontier(p.read_bytes()): errors.append(f"invalid MC01 frontier marker: {rel}")
                continue
            if rel.as_posix() in BRAND_FILES:
                if not passive_svg(s): errors.append(f"nonpassive SVG: {rel}")
                continue
            if p.suffix != '.md': continue
            plain_view = re.sub(r'(?ms)^[ \t]*(?:```|~~~).*?^[ \t]*(?:```|~~~)[^\n]*$', '', s)
            begins, ends = plain_view.count(PLAIN_BEGIN), plain_view.count(PLAIN_END)
            if begins != ends or begins > 1:
                errors.append(f"plain block markers: {rel}")
            elif begins == 1:
                block = plain_view.split(PLAIN_BEGIN, 1)[1].split(PLAIN_END, 1)[0].splitlines()
                quoted = [l.rstrip() for l in block if l.strip()]
                if not quoted or not PLAIN_HEAD.match(quoted[0]):
                    errors.append(f"plain block header: {rel}")
                elif not any(l.startswith('>') and l.strip('> ').strip() for l in quoted[1:]):
                    errors.append(f"plain block empty: {rel}")
            fenced = False
            for line in s.splitlines():
                if re.match(r'^\s*(```|~~~)',line): fenced=not fenced; continue
                if fenced: continue
                destinations = [m.group(1).strip('<>') for m in LINK.finditer(line)]
                destinations += re.findall(r'\b(?:src|srcset)="([^"\s]+)"', line) if re.search(r'<(?:img|source)\b',line) else []
                for dest in destinations:
                    u=urlsplit(dest)
                    if u.scheme or u.netloc or not u.path: continue
                    links += 1
                    path=unquote(u.path)
                    target=(p.parent / path).resolve()
                    if path.startswith('/') or not target.is_relative_to(root):
                        errors.append(f"link escapes root: {rel}")
                    elif not target.exists(): errors.append(f"missing link target: {rel}: {path}")
    return errors, files, links

if __name__ == '__main__':
    root=Path(__file__).resolve().parents[1]
    errors,files,links=check(root)
    for err in errors: print(err,file=sys.stderr)
    print(f"{'FAIL' if errors else 'PASS'} docs structure: files={files}, relative_links={links}, errors={len(errors)}")
    raise SystemExit(bool(errors))
