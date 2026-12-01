#!/usr/bin/env python3
"""AG-03: trusted pre-merge evidence only; never authorize credit."""
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from urllib.request import build_opener, HTTPRedirectHandler, Request

import check_attribution as gate

REPO = 'BeerBelgio/Digital-EcoSystem'
WORKFLOW = '.github/workflows/attribution-probe.yml'
API = 'https://api.github.com/repos/' + REPO
GIT_URL = 'https://github.com/' + REPO + '.git'
NUMBER = re.compile(r'[1-9][0-9]{0,15}')
POLICY = 'SYSTEM/ATTRIBUTION/POLICY.md'
POLICY_VERSION = 'DES_ATTRIBUTION_1_0'
EVENTS = {'opened', 'synchronize', 'reopened', 'ready_for_review'}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def api_get(token, path):
    req = Request(API + path, headers={'Authorization': 'Bearer ' + token,
                  'Accept': 'application/vnd.github+json', 'User-Agent': 'DES-AG03-attribution'})
    with build_opener(NoRedirect()).open(req, timeout=20) as response:
        return json.load(response)


def context(env, event=None):
    for key, value in {
        'GITHUB_REPOSITORY': REPO, 'GITHUB_REPOSITORY_ID': str(gate.REPOSITORY_ID),
        'GITHUB_REF': 'refs/heads/main',
        'GITHUB_WORKFLOW_REF': REPO + '/' + WORKFLOW + '@refs/heads/main',
        'GITHUB_ACTOR_ID': str(gate.OWNER_ID), 'GITHUB_RUN_ATTEMPT': '1',
    }.items():
        gate.require(env.get(key) == value, 'untrusted context: ' + key)
    base = env.get('GITHUB_SHA', '')
    kind = env.get('GITHUB_EVENT_NAME')
    gate.require(kind in {'workflow_dispatch', 'pull_request_target'}, 'event not allowed')
    if kind == 'pull_request_target':
        gate.require(isinstance(event, dict) and event.get('action') in EVENTS, 'event action')
        gate.require(event['repository']['id'] == gate.REPOSITORY_ID and
                     event['sender']['id'] == gate.OWNER_ID, 'event identity')
        pr = event['pull_request']
        number, head = str(pr['number']), pr['head']['sha']
        verify_pr(pr, base, head, int(number), event_payload=True)
    else:
        number, head = env.get('PROBE_NUMBER', ''), env.get('PROBE_HEAD', '')
    gate.require(gate.SHA.fullmatch(base) and gate.SHA.fullmatch(head), 'full SHA required')
    gate.require(env.get('GITHUB_WORKFLOW_SHA') == base, 'workflow SHA mismatch')
    run = env.get('GITHUB_RUN_ID', '')
    gate.require(NUMBER.fullmatch(number) and NUMBER.fullmatch(run), 'invalid number or run ID')
    return base, head, int(number), int(run)


def verify_pr(pr, base, head, number, event_payload=False):
    gate.require(pr['number'] == number and pr['state'] == 'open'
                 and pr['draft'] is False, 'open Ready PR required')
    gate.require(event_payload or pr['merged'] is False, 'already merged')
    gate.require(pr['user']['id'] == gate.OWNER_ID, 'PR actor mismatch')
    gate.require(pr['base']['repo']['id'] == gate.REPOSITORY_ID
                 and pr['head']['repo']['id'] == gate.REPOSITORY_ID, 'repository mismatch or fork')
    gate.require(pr['base']['ref'] == 'main' and pr['base']['sha'] == base
                 and pr['head']['sha'] == head, 'PR base/head drift')


def probe(repo, env, get, git=gate.git, check=gate.check, event=None):
    base, head, number, run = context(env, event)
    def observe():
        gate.require(get('/git/ref/heads/main')['object']['sha'] == base, 'main drift')
        verify_pr(get('/pulls/' + str(number)), base, head, number)
    gate.require(git(repo, 'rev-parse', 'HEAD').decode().strip() == base, 'checkout mismatch')
    gate.require(not git(repo, 'status', '--porcelain', '--untracked-files=all'), 'dirty verifier checkout')
    policy_bytes = git(repo, 'show', base + ':' + POLICY)
    gate.require(policy_bytes.startswith(b'# DES Attribution Policy 1.0\n'), 'policy absent or unsupported')
    policy_sha = hashlib.sha256(policy_bytes).hexdigest()
    observe()
    # Fetch objects only. Never checkout or execute candidate files.
    git(repo, '-c', 'http.followRedirects=false', 'fetch', '--no-tags', '--no-recurse-submodules',
        GIT_URL, 'refs/pull/' + str(number) + '/head')
    gate.require(git(repo, 'rev-parse', 'FETCH_HEAD').decode().strip() == head, 'fetched head drift')
    result = check(repo, base, head, number, gate.REPOSITORY_ID, gate.REPOSITORY_ID, gate.OWNER_ID)
    gate.require(result['status'] == 'PASS', 'local declaration not PASS')
    observe()
    gate.require(git(repo, 'rev-parse', 'HEAD').decode().strip() == base, 'checkout drift')
    gate.require(not git(repo, 'status', '--porcelain', '--untracked-files=all'), 'dirty verifier checkout')
    return {'scope': 'AG03_PREMERGE_EVIDENCE_V1', 'status': 'PASS',
            'policy': POLICY_VERSION, 'policy_sha256': policy_sha,
            'event': env['GITHUB_EVENT_NAME'],
            'workflow_sha256': hashlib.sha256(git(repo, 'show', base + ':' + WORKFLOW)).hexdigest(),
            'repository_id': gate.REPOSITORY_ID, 'pull_request': number,
            'base': base, 'head': head, 'workflow_sha': base, 'schema': gate.SCHEMA,
            'actor_id': gate.OWNER_ID, 'run_id': run, 'run_attempt': 1,
            'manifest_sha256': result['manifest_sha256'], 'verifier_sha256': result['verifier_sha256'],
            'probe_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'credit_authorized': False}


def main():
    try:
        token = os.environ.get('GH_TOKEN', '')
        gate.require(bool(token), 'missing read token')
        event = None
        if os.environ.get('GITHUB_EVENT_NAME') == 'pull_request_target':
            event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_bytes())
        receipt = probe(Path.cwd(), os.environ, lambda p: api_get(token, p), event=event)
        print('AG03_PREMERGE_RECEIPT ' + json.dumps(receipt, sort_keys=True))
        return 0
    except Exception:
        # Untrusted API bodies, Git output and credentials must never be logged.
        print('AG03_PREMERGE_FAIL: invalid context, declaration, drift or unavailable evidence', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
