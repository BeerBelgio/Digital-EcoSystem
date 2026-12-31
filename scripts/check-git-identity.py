#!/usr/bin/env python3
"""Authorized Git identity check for the governed DES repositories.

Modes: effective local identity (--repo), persisted commit (--commit), linear
range (--range BASE..HEAD), hosted pull request (--github-pr). The canonical
identity source and the verifier are always read from the trusted DES
revision, never from the candidate repository or pull request branch.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import identity_source

_IDENTITIES = identity_source.load()
OWNER_ID = _IDENTITIES['owner']['account_id']
OWNER_LOGIN = _IDENTITIES['owner']['login']
OWNER_EMAIL = _IDENTITIES['owner']['email']
REPOSITORIES = tuple(r['full_name'] for r in _IDENTITIES['governed_repositories'])
GATE_CONTEXT = _IDENTITIES['gate']['context']
FORBIDDEN_TRAILERS = tuple(_IDENTITIES['gate']['forbidden_trailer_keys'])
MANDATES = 'SYSTEM/ATTRIBUTION/mandates/'
IDENT = re.compile(r'^(.+) <([^<>]+)> (\d+) ([+-]\d{4})$')
SHA = re.compile(r'^[a-f0-9]{40}$')
MAX_PR_COMMITS = 100
MAX_PR_FILES = 300
MAX_RANGE_COMMITS = 500


def run(*command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if result.returncode:
        raise ValueError('unable to read Git identity or public account metadata')
    return result.stdout.strip()


def parse_ident(line):
    match = IDENT.fullmatch(line)
    if not match:
        raise ValueError('unable to parse effective Git identity')
    return match.group(1), match.group(2)


def check_headers(source, author_name, author_email, committer_name, committer_email):
    owner = source['owner']
    if author_email != owner['email'] or committer_email != owner['email']:
        raise ValueError('author or committer differs from the approved owner email')
    if not author_name.strip() or not committer_name.strip():
        raise ValueError('Git identity name is missing')


def check_message(message, source):
    keys = '|'.join(re.escape(key) for key in source['gate']['forbidden_trailer_keys'])
    if re.search(r'(?im)^\s*(?:' + keys + r')\s*:', message):
        raise ValueError('secondary attribution trailer is not permitted')


def git_commit(repo, commit):
    if not isinstance(commit, str) or not SHA.fullmatch(commit):
        raise ValueError('exact full SHA required')
    git = ('git', '--no-replace-objects', '-C', str(repo))
    if run(*git, 'cat-file', '-t', commit) != 'commit':
        raise ValueError('object does not resolve to the requested commit')
    raw = run(*git, 'show', '-s', '--format=%H%x00%an%x00%ae%x00%cn%x00%ce%x00%B', commit)
    parts = raw.split('\x00', 5)
    if len(parts) != 6 or parts[0] != commit:
        raise ValueError('object does not resolve to the requested commit')
    return {'sha': parts[0], 'author_name': parts[1], 'author_email': parts[2],
            'committer_name': parts[3], 'committer_email': parts[4], 'message': parts[5]}


def git_names(repo):
    git = ('git', '--no-replace-objects', '-C', str(repo))
    author = parse_ident(run(*git, 'var', 'GIT_AUTHOR_IDENT'))
    committer = parse_ident(run(*git, 'var', 'GIT_COMMITTER_IDENT'))
    return author, committer


def gh_get(path):
    output = run('gh', 'api', '--method', 'GET', path)
    try:
        return json.loads(output)
    except ValueError as exc:
        raise ValueError('invalid GitHub response') from exc


def gh_pages(path, limit, key='per_page=100&page='):
    values = []
    for page in range(1, (limit // 100) + 2):
        separator = '&' if '?' in path else '?'
        rows = gh_get(path + separator + key + str(page))
        if not isinstance(rows, list) or len(rows) > 100:
            raise ValueError('unexpected GitHub page')
        values.extend(rows)
        if len(rows) < 100:
            return values
        if len(values) > limit:
            raise ValueError('GitHub inventory exceeds certified limit')
    raise ValueError('GitHub inventory incomplete')


def verify_account(obj, owner, role):
    if not isinstance(obj, dict):
        raise ValueError(role + ' account is not associated')
    if (obj.get('id') != owner['account_id'] or obj.get('login') != owner['login']
            or obj.get('type') != 'User'):
        raise ValueError(role + ' account differs from the authorized owner')


def verify_api_commit(data, source):
    owner = source['owner']
    if not isinstance(data, dict) or not isinstance(data.get('sha'), str) or not SHA.fullmatch(data['sha']):
        raise ValueError('invalid GitHub commit payload')
    git = data.get('commit')
    if not isinstance(git, dict):
        raise ValueError('invalid GitHub commit payload')
    author = git.get('author')
    committer = git.get('committer')
    if not isinstance(author, dict) or not isinstance(committer, dict):
        raise ValueError('Git identity headers missing')
    check_headers(source, author.get('name') or '', author.get('email') or '',
                  committer.get('name') or '', committer.get('email') or '')
    verify_account(data.get('author'), owner, 'author')
    verify_account(data.get('committer'), owner, 'committer')
    check_message(git.get('message') or '', source)
    verification = git.get('verification')
    if not isinstance(verification, dict) or not isinstance(verification.get('verified'), bool):
        raise ValueError('signature state unavailable')
    if verification['verified'] is True:
        if verification.get('reason') != 'valid':
            raise ValueError('signature state not admissible')
        return True
    if verification.get('reason') != 'unsigned' or verification.get('signature') is not None:
        raise ValueError('signature state not admissible')
    return False


def gh_commit(github_repo, commit, source):
    data = gh_get('repos/' + github_repo + '/commits/' + commit)
    if not isinstance(data, dict) or data.get('sha') != commit:
        raise ValueError('GitHub commit does not match the requested SHA')
    verified = verify_api_commit(data, source)
    return {'verified': verified, 'reason': data['commit']['verification'].get('reason')}


def range_commits(repo, base, head):
    for oid in (base, head):
        if not SHA.fullmatch(oid):
            raise ValueError('exact full SHA required')
    git = ('git', '--no-replace-objects', '-C', str(repo))
    if run(*git, 'rev-parse', '--verify', base + '^{commit}') != base:
        raise ValueError('base object does not resolve to the requested commit')
    if run(*git, 'rev-parse', '--verify', head + '^{commit}') != head:
        raise ValueError('head object does not resolve to the requested commit')
    if base == head:
        raise ValueError('empty range')
    proc = subprocess.run([*git, 'merge-base', '--is-ancestor', base, head],
                          capture_output=True, text=True, timeout=30)
    if proc.returncode:
        raise ValueError('base is not an ancestor of head')
    rows = run(*git, 'rev-list', '--reverse', '--parents', base + '..' + head).splitlines()
    if not rows:
        raise ValueError('empty range')
    if len(rows) > MAX_RANGE_COMMITS:
        raise ValueError('range exceeds certified commit limit')
    chain, previous = [], base
    for row in rows:
        parts = row.split()
        if len(parts) != 2 or parts[1] != previous:
            raise ValueError('range is not a linear chain anchored on base')
        chain.append(parts[0])
        previous = parts[0]
    if previous != head:
        raise ValueError('range head does not match the linear chain')
    return chain


def check(repo, commit=None, github_repo=None, range_spec=None, source=None):
    if source is None:
        source = _IDENTITIES
    if github_repo and github_repo not in {r['full_name'] for r in source['governed_repositories']}:
        raise ValueError('repository outside the supported scope')
    if commit and range_spec:
        raise ValueError('choose one of --commit or --range')
    if github_repo and not commit and not range_spec:
        raise ValueError('an exact commit is required for public association readback')

    if range_spec is not None:
        if not isinstance(range_spec, str) or range_spec.count('..') != 1:
            raise ValueError('range must be BASE..HEAD')
        base, head = range_spec.split('..')
        chain = range_commits(repo, base, head)
        verified = unsigned = other = 0
        for sha in chain:
            details = git_commit(repo, sha)
            check_headers(source, details['author_name'], details['author_email'],
                          details['committer_name'], details['committer_email'])
            check_message(details['message'], source)
            if github_repo:
                sig = gh_commit(github_repo, sha, source)
                verified += int(sig['verified'] is True)
                unsigned += int(sig['verified'] is False and sig['reason'] == 'unsigned')
                other += int(sig['verified'] is False and sig['reason'] != 'unsigned')
        result = {'status': 'PASS', 'scope': 'LOCAL_RANGE', 'base': base, 'head': head,
                  'commits': len(chain), 'signatures': {'verified': verified, 'unsigned': unsigned,
                                                        'other': other}}
        if github_repo:
            result['repository'] = github_repo
        return result

    if commit:
        details = git_commit(repo, commit)
        check_headers(source, details['author_name'], details['author_email'],
                      details['committer_name'], details['committer_email'])
        check_message(details['message'], source)
        result = {'status': 'PASS', 'commit': commit, 'scope': 'LOCAL_HEADERS'}
        if github_repo:
            sig = gh_commit(github_repo, commit, source)
            result.update({'repository': github_repo, 'sha': commit,
                           'author_id': source['owner']['account_id'],
                           'committer_id': source['owner']['account_id'],
                           'signature_verified': sig['verified'], 'signature_reason': sig['reason']})
        return result

    author, committer = git_names(repo)
    check_headers(source, author[0], author[1], committer[0], committer[1])
    return {'status': 'PASS', 'commit': None, 'scope': 'LOCAL_HEADERS',
            'author_email': author[1], 'committer_email': committer[1]}


def protected_change(source, repo, path, status, number):
    """Return True unless the path is an allowed new numbered DES mandate."""
    if not isinstance(path, str) or not path:
        return True
    if repo == source['canonical_repository'] and path.startswith(MANDATES):
        return not (status == 'added' and path == f'{MANDATES}pr-{number}.json')
    return identity_source.is_protected(source, repo, path)


def check_pr(repo, number, base, head, source=None):
    """Hosted check: verify every PR commit, association, chain and boundary."""
    if source is None:
        source = _IDENTITIES
    owner = source['owner']
    config = identity_source.repository(source, repo)
    if type(number) is not int or number <= 0:
        raise ValueError('invalid pull request number')
    for oid in (base, head):
        if not isinstance(oid, str) or not SHA.fullmatch(oid):
            raise ValueError('exact full SHA required')
    if base == head:
        raise ValueError('base and head must differ')
    parent = 'repos/' + repo + '/pulls/' + str(number)

    def observe_pr():
        pr = gh_get(parent)
        if not isinstance(pr, dict):
            raise ValueError('invalid pull request payload')
        if pr.get('number') != number or pr.get('state') != 'open' or pr.get('merged') is not False:
            raise ValueError('pull request is not an open unmerged PR')
        if pr.get('draft') is not False:
            raise ValueError('pull request is not ready for review')
        verify_account(pr.get('user'), owner, 'pull request author')
        base_repo = (pr.get('base') or {}).get('repo') or {}
        head_repo = (pr.get('head') or {}).get('repo') or {}
        if base_repo.get('id') != config['id'] or base_repo.get('full_name') != repo:
            raise ValueError('base repository differs from the governed repository')
        if head_repo.get('id') != config['id'] or head_repo.get('full_name') != repo:
            raise ValueError('pull request comes from a fork or another repository')
        if pr['base'].get('ref') != 'main' or pr['head'].get('ref') == 'main':
            raise ValueError('pull request must target main from a branch')
        if pr['base'].get('sha') != base or pr['head'].get('sha') != head:
            raise ValueError('pull request base/head drifted')
        return pr

    def observe_main():
        ref = gh_get('repos/' + repo + '/git/ref/heads/main')
        if not isinstance(ref, dict) or (ref.get('object') or {}).get('sha') != base:
            raise ValueError('main advanced or differs from the PR base')

    pr = observe_pr()
    observe_main()
    changed_files = pr.get('changed_files')
    if type(changed_files) is not int or changed_files < 0 or changed_files > MAX_PR_FILES:
        raise ValueError('pull request file inventory exceeds certified limit')
    files = gh_pages(parent + '/files', MAX_PR_FILES)
    if len(files) != changed_files:
        raise ValueError('pull request file inventory incomplete')
    for row in files:
        if (protected_change(source, repo, row.get('filename'), row.get('status'), number)
                or (row.get('previous_filename')
                    and protected_change(source, repo, row.get('previous_filename'), 'renamed', number))):
            raise ValueError('protected attribution boundary modified')

    declared = pr.get('commits')
    if type(declared) is not int or not 0 < declared <= MAX_PR_COMMITS:
        raise ValueError('pull request commit inventory missing or too large')
    commits = gh_pages(parent + '/commits', MAX_PR_COMMITS)
    if len(commits) != declared:
        raise ValueError('pull request commit inventory incomplete')
    seen, previous = set(), base
    verified = unsigned = other = 0
    for row in commits:
        sha = row.get('sha') if isinstance(row, dict) else None
        if not isinstance(sha, str) or not SHA.fullmatch(sha) or sha in seen:
            raise ValueError('invalid or duplicate pull request commit')
        seen.add(sha)
        parents = row.get('parents')
        if not isinstance(parents, list) or len(parents) != 1 or parents[0].get('sha') != previous:
            raise ValueError('pull request history is not a linear chain anchored on base')
        detail = gh_get('repos/' + repo + '/commits/' + sha)
        if not isinstance(detail, dict) or detail.get('sha') != sha:
            raise ValueError('GitHub commit detail drifted')
        detail_parents = detail.get('parents')
        if not isinstance(detail_parents, list) or len(detail_parents) != 1 or detail_parents[0].get('sha') != previous:
            raise ValueError('commit parent chain drifted')
        if verify_api_commit(detail, source):
            verified += 1
        else:
            reason = detail['commit']['verification'].get('reason')
            if reason == 'unsigned':
                unsigned += 1
            else:
                other += 1
        touched = detail.get('files')
        if not isinstance(touched, list) or len(touched) >= MAX_PR_FILES:
            raise ValueError('commit file inventory incomplete or too large')
        for item in touched:
            if (protected_change(source, repo, item.get('filename'), item.get('status'), number)
                    or (item.get('previous_filename')
                        and protected_change(source, repo, item.get('previous_filename'), 'renamed', number))):
                raise ValueError('protected attribution boundary modified in an intermediate commit')
        previous = sha
    if previous != head:
        raise ValueError('pull request commit chain does not end at head')
    observe_pr()
    observe_main()
    return {'status': 'PASS', 'mode': 'HOSTED_PR', 'repository': repo,
            'pull_request': number, 'base': base, 'head': head, 'commits': len(commits),
            'source_sha256': identity_source.digest(),
            'owner_account_id': owner['account_id'], 'owner_login': owner['login'],
            'signatures': {'verified': verified, 'unsigned': unsigned, 'other': other},
            'protected_paths': 'PASS', 'credit_authorized': False}


def verify_source_api(source):
    owner = source['owner']
    user = gh_get('users/' + owner['login'])
    if not isinstance(user, dict) or user.get('id') != owner['account_id'] or user.get('login') != owner['login']:
        raise ValueError('owner account metadata mismatch')
    data = gh_get('repos/' + owner['verification_repository'] + '/commits/' + owner['verification_commit'])
    if not isinstance(data, dict) or data.get('sha') != owner['verification_commit']:
        raise ValueError('verification commit metadata mismatch')
    verified = verify_api_commit(data, source)
    return {'status': 'PASS', 'scope': 'CANONICAL_SOURCE_VERIFIED',
            'owner_account_id': owner['account_id'], 'owner_login': owner['login'],
            'verification_commit': owner['verification_commit'],
            'signature_verified': verified, 'source_sha256': identity_source.digest()}


def post_status(repo, head, state, description, source):
    if state not in ('success', 'failure', 'pending'):
        raise ValueError('invalid status state')
    args = ['gh', 'api', '--method', 'POST', 'repos/' + repo + '/statuses/' + head,
            '-f', 'state=' + state,
            '-f', 'context=' + source['gate']['context'],
            '-f', 'description=' + description[:140]]
    server = os.environ.get('GITHUB_SERVER_URL')
    run_id = os.environ.get('GITHUB_RUN_ID')
    if server and run_id:
        args += ['-f', 'target_url=' + server.rstrip('/') + '/' + repo + '/actions/runs/' + run_id]
    run(*args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='.')
    parser.add_argument('--commit')
    parser.add_argument('--github-repo')
    parser.add_argument('--range')
    parser.add_argument('--github-pr')
    parser.add_argument('--pr-number', type=int)
    parser.add_argument('--base')
    parser.add_argument('--head')
    parser.add_argument('--post-status', action='store_true')
    parser.add_argument('--verify-source', action='store_true')
    parser.add_argument('--identities')
    args = parser.parse_args()
    source = None
    try:
        source = identity_source.load(args.identities) if args.identities else _IDENTITIES
        if args.verify_source:
            result = verify_source_api(source)
        elif args.github_pr:
            if None in (args.pr_number, args.base, args.head):
                raise ValueError('--github-pr requires --pr-number, --base and --head')
            try:
                result = check_pr(args.github_pr, args.pr_number, args.base, args.head, source)
            except Exception:
                if args.post_status:
                    try:
                        post_status(args.github_pr, args.head, 'failure',
                                    'Authorized identity check failed (see run log)', source)
                    except Exception:
                        pass
                raise
            if args.post_status:
                post_status(args.github_pr, args.head, 'success',
                            'All PR commits match the authorized identity source', source)
        else:
            result = check(args.repo, args.commit, args.github_repo, args.range, source)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        reason = str(exc) if isinstance(exc, ValueError) else 'readback unavailable'
        print(json.dumps({'status': 'HOLD', 'reason': reason}))
        return 1


if __name__ == '__main__':
    sys.exit(main())
