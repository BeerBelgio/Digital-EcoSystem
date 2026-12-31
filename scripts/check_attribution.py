#!/usr/bin/env python3
"""AG-01 candidate: local declaration check, never an attribution receipt."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import identity_source

SCHEMA = 'DES_ATTRIBUTION_V1'
_IDENTITIES = identity_source.load()
REPOSITORY_ID = identity_source.repository(
    _IDENTITIES, _IDENTITIES['canonical_repository'])['id']
OWNER_ID = _IDENTITIES['owner']['account_id']
ROOT = 'SYSTEM/ATTRIBUTION/mandates'
MAX_BYTES = 4096
SHA = re.compile(r'[0-9a-f]{40}')
REFERENCE = re.compile(r'[A-Z0-9][A-Z0-9_-]{0,63}')
FIELDS = {'schema', 'repository_id', 'pull_request', 'mandate_ref',
          'executor_role', 'executors', 'collaboration', 'acceptance', 'scope'}
ROLES = [('OWNER', ['BeerBelgio'], 'NONE_DECLARED'),
         ('OWNER_DELEGATED', ['Echo'], 'NONE_DECLARED'),
         ('OWNER_DELEGATED', ['Codex'], 'NONE_DECLARED'),
         ('OWNER_DELEGATED', ['Codex', 'Echo'], 'INTERNAL')]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate JSON key')
        result[key] = value
    return result


def declaration(raw, number):
    require(0 < len(raw) <= MAX_BYTES, 'manifest size')
    doc = json.loads(raw.decode('utf-8'), object_pairs_hook=unique_object)
    require(isinstance(doc, dict) and set(doc) == FIELDS, 'manifest fields')
    require(doc['schema'] == SCHEMA, 'schema')
    require(type(doc['repository_id']) is int and doc['repository_id'] == REPOSITORY_ID, 'repository ID')
    require(type(doc['pull_request']) is int and doc['pull_request'] == number, 'PR number')
    ref = doc['mandate_ref']
    require(isinstance(ref, str) and REFERENCE.fullmatch(ref), 'opaque reference')
    require(doc['acceptance'] == 'OWNER_AUTHENTICATED_MERGE', 'acceptance')
    require(doc['scope'] == 'EXACT_PR_HEAD', 'scope')
    require((doc['executor_role'], doc['executors'], doc['collaboration']) in ROLES, 'executor/collaboration')
    return doc


def git(repo, *args):
    proc = subprocess.run(['git', '--no-replace-objects', '--literal-pathspecs', '-C', str(repo), *args],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, timeout=30)
    require(proc.returncode == 0, 'Git evidence unavailable or invalid')
    return proc.stdout


def check(repo, base, head, number, repository_id, head_repository_id, actor_id, initial_draft=False):
    result = {'schema': SCHEMA, 'scope': 'LOCAL_CANDIDATE_ONLY', 'credit_authorized': False,
              'metadata_authenticated': False, 'repository_id': repository_id,
              'head_repository_id': head_repository_id, 'actor_id': actor_id,
              'pull_request': number, 'base': base, 'head': head,
              'verifier_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    try:
        require(type(number) is int and number > 0, 'PR number')
        require(type(repository_id) is int and repository_id == REPOSITORY_ID, 'repository ID')
        for oid in (base, head):
            require(isinstance(oid, str) and SHA.fullmatch(oid), 'full commit SHA required')
            require(git(repo, 'rev-parse', '--verify', oid + '^{commit}').decode().strip() == oid, 'exact commit required')
        require(base != head, 'empty candidate')
        git(repo, 'merge-base', '--is-ancestor', base, head)
        path = f'{ROOT}/pr-{number}.json'
        require(not git(repo, 'ls-tree', '-z', base, '--', path), 'numbered manifest already exists in base')
        changes = git(repo, 'diff', '--no-ext-diff', '--name-status', '-z', '--no-renames', base, head, '--', ROOT)
        if changes:
            require(changes == b'A\0' + path.encode() + b'\0', 'only the numbered new manifest may change')
            entry = git(repo, 'ls-tree', '-z', head, '--', path)
            match = re.fullmatch(rb'100644 blob ([0-9a-f]{40})\t' + re.escape(path.encode()) + rb'\0', entry)
            require(match is not None, 'manifest must be a regular non-executable Git blob')
            blob = match.group(1).decode()
            require(int(git(repo, 'cat-file', '-s', blob)) <= MAX_BYTES, 'manifest size')
            raw = git(repo, 'cat-file', 'blob', blob)
            result['declaration'] = declaration(raw, number)
            result['manifest_sha256'] = hashlib.sha256(raw).hexdigest()
        messages = git(repo, 'log', '--format=%B', base + '..' + head)
        ambiguous = (type(head_repository_id) is not int or head_repository_id != REPOSITORY_ID
                     or type(actor_id) is not int or actor_id != OWNER_ID
                     or re.search(rb'^\s*co-authored-by\s*:', messages, re.I | re.M))
        if ambiguous:
            result.update(status='REVIEW', reason='fork, uncertain actor or coauthor evidence')
        elif not changes:
            require(initial_draft is True, 'missing numbered declaration')
            result.update(status='INTAKE', reason='initial draft without declaration')
        else:
            result.update(status='PASS', reason='local declaration and exact Git pair validated')
    except (ValueError, UnicodeError, RecursionError, OSError, subprocess.SubprocessError) as exc:
        # Do not echo candidate contents or Git stderr (may contain sensitive values).
        reason = str(exc) if type(exc) is ValueError else 'invalid or unavailable evidence'
        result.update(status='FAIL', reason=reason)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'head'):
        parser.add_argument('--' + name, required=True)
    for name in ('number', 'repository-id', 'head-repository-id', 'actor-id'):
        parser.add_argument('--' + name, required=True, type=int)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--initial-draft', action='store_true')
    result = check(**vars(parser.parse_args()))
    print(json.dumps(result, sort_keys=True))
    # Only local PASS exits zero; INTAKE and REVIEW never look like approval.
    return {'PASS': 0, 'FAIL': 1, 'INTAKE': 2, 'REVIEW': 3}[result['status']]


if __name__ == '__main__':
    raise SystemExit(main())
