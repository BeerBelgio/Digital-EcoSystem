"""Canonical authorized-identity source for the governed DES repositories.

Read-only and dependency-free. The trusted checkout of Digital-EcoSystem owns
this file and the verifier; a candidate repository never supplies either.
"""
import hashlib
import json
from pathlib import Path
import re

CANONICAL_PATH = (Path(__file__).resolve().parents[1]
                  / 'SYSTEM/ATTRIBUTION/authorized-identities.json')
SCHEMA = 'DES_AUTHORIZED_IDENTITIES_V1'
FULL_NAME = re.compile(r'^BeerBelgio/[A-Za-z0-9._-]+$')
LOGIN = re.compile(r'^[A-Za-z0-9-]{1,39}$')
EMAIL = re.compile(r'^[0-9]+\+[A-Za-z0-9-]+@users\.noreply\.github\.com$')
COMMIT = re.compile(r'^[a-f0-9]{40}$')
TRAILER_KEY = re.compile(r'^[a-z][a-z0-9-]{1,31}$')
TOP = {'schema', 'canonical_repository', 'policy', 'owner', 'gate',
       'governed_repositories'}
OWNER = {'account_id', 'login', 'email', 'verification_repository',
         'verification_commit'}
GATE = {'context', 'forbidden_trailer_keys'}
REPO = {'full_name', 'id', 'protected'}
PROTECTED = {'paths', 'prefixes', 'exempt_prefixes'}


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key in authorized identities')
        result[key] = value
    return result


def _paths(value):
    if not isinstance(value, list) or not all(isinstance(x, str) and x for x in value):
        raise ValueError('invalid protected path list')
    return value


def load(path=None):
    """Load and validate the canonical source; raise ValueError on drift."""
    target = Path(path) if path is not None else CANONICAL_PATH
    return parse(target.read_bytes())


def parse(raw):
    """Validate canonical-source bytes and return the parsed document."""
    if not isinstance(raw, bytes) or not 0 < len(raw) <= 32768:
        raise ValueError('authorized identities size')
    doc = json.loads(raw.decode('utf-8'), object_pairs_hook=_unique)
    if not isinstance(doc, dict) or set(doc) != TOP:
        raise ValueError('authorized identities fields')
    if doc['schema'] != SCHEMA or doc['policy'] != 'SYSTEM/ATTRIBUTION/POLICY.md':
        raise ValueError('authorized identities schema or policy')
    if not isinstance(doc['canonical_repository'], str) or not FULL_NAME.fullmatch(doc['canonical_repository']):
        raise ValueError('canonical repository')
    owner = doc['owner']
    if not isinstance(owner, dict) or set(owner) != OWNER:
        raise ValueError('owner fields')
    if type(owner['account_id']) is not int or owner['account_id'] <= 0:
        raise ValueError('owner account id')
    if not isinstance(owner['login'], str) or not LOGIN.fullmatch(owner['login']):
        raise ValueError('owner login')
    if owner['email'] != f"{owner['account_id']}+{owner['login']}@users.noreply.github.com":
        raise ValueError('owner email does not match account id and login')
    if not isinstance(owner['verification_repository'], str) or not FULL_NAME.fullmatch(owner['verification_repository']):
        raise ValueError('verification repository')
    if not isinstance(owner['verification_commit'], str) or not COMMIT.fullmatch(owner['verification_commit']):
        raise ValueError('verification commit')
    gate = doc['gate']
    if not isinstance(gate, dict) or set(gate) != GATE:
        raise ValueError('gate fields')
    if not isinstance(gate['context'], str) or not 1 <= len(gate['context']) <= 100:
        raise ValueError('gate context')
    keys = gate['forbidden_trailer_keys']
    if (not isinstance(keys, list) or not keys
            or len(set(keys)) != len(keys)
            or not all(isinstance(x, str) and TRAILER_KEY.fullmatch(x) for x in keys)):
        raise ValueError('forbidden trailer keys')
    repos = doc['governed_repositories']
    if not isinstance(repos, list) or len(repos) != 8:
        raise ValueError('governed repository count')
    names, ids = set(), set()
    for repo in repos:
        if not isinstance(repo, dict) or set(repo) != REPO:
            raise ValueError('governed repository fields')
        if not isinstance(repo['full_name'], str) or not FULL_NAME.fullmatch(repo['full_name']):
            raise ValueError('governed repository name')
        if type(repo['id']) is not int or repo['id'] <= 0:
            raise ValueError('governed repository id')
        if repo['full_name'] in names or repo['id'] in ids:
            raise ValueError('duplicate governed repository')
        names.add(repo['full_name'])
        ids.add(repo['id'])
        protected = repo['protected']
        if not isinstance(protected, dict) or set(protected) != PROTECTED:
            raise ValueError('protected rules fields')
        for key in PROTECTED:
            _paths(protected[key])
        if any(not x.endswith('/') for x in protected['prefixes'] + protected['exempt_prefixes']):
            raise ValueError('protected prefixes must end with a slash')
    if doc['canonical_repository'] not in names:
        raise ValueError('canonical repository not governed')
    owner_repo = next(r for r in repos if r['full_name'] == doc['canonical_repository'])
    if owner['verification_repository'] != doc['canonical_repository']:
        raise ValueError('verification repository differs from canonical repository')
    del owner_repo
    return doc


def digest(path=None):
    target = Path(path) if path is not None else CANONICAL_PATH
    return hashlib.sha256(target.read_bytes()).hexdigest()


def repository(source, full_name):
    for repo in source['governed_repositories']:
        if repo['full_name'] == full_name:
            return repo
    raise ValueError('repository outside the governed scope')


def is_protected(source, full_name, path):
    """Return True when a path belongs to the enforcement boundary."""
    if not isinstance(path, str) or not path:
        return True
    repo = repository(source, full_name)
    rules = repo['protected']
    if any(path.startswith(prefix) for prefix in rules['exempt_prefixes']):
        return False
    if path in rules['paths']:
        return True
    return any(path.startswith(prefix) for prefix in rules['prefixes'])
