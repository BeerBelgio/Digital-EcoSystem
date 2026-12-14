"""Opt-in identity check for internal BeerBelgio owner/delegated commits."""

import argparse
import json
import re
import subprocess
import sys

OWNER_ID = 310602177
OWNER_EMAIL = '310602177+BeerBelgio@users.noreply.github.com'
REPOSITORIES = (
    'BeerBelgio/Digital-EcoSystem',
    'BeerBelgio/DataBrag',
    'BeerBelgio/DiGEST',
    'BeerBelgio/index-html',
    'BeerBelgio/beerbelgio.github.io',
    'BeerBelgio/b4-m4l',
    'BeerBelgio/email-signatures',
    'BeerBelgio/beerbelgio',
)
IDENT = re.compile(r'^.+ <([^<>]+)> \d+ [+-]\d{4}$')


def run(*command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if result.returncode:
        raise ValueError('unable to read Git identity or public account metadata')
    return result.stdout.strip()


def check(repo, commit=None, github_repo=None):
    if github_repo and not commit:
        raise ValueError('an exact commit is required for public association readback')
    if github_repo and github_repo not in REPOSITORIES:
        raise ValueError('repository outside the supported scope')

    git = ('git', '--no-replace-objects', '-C', repo)
    if commit:
        if not re.fullmatch('[a-f0-9]{40}', commit):
            raise ValueError('exact full SHA required')
        actual, *emails = run(*git, 'show', '-s', '--format=%H%n%ae%n%ce', commit).splitlines()
        if actual != commit:
            raise ValueError('object does not resolve to the requested commit')
    else:
        entries = [
            IDENT.fullmatch(run(*git, 'var', variable))
            for variable in ('GIT_AUTHOR_IDENT', 'GIT_COMMITTER_IDENT')
        ]
        if not all(entries):
            raise ValueError('unable to parse effective Git identity')
        emails = [entry.group(1) for entry in entries]

    if emails != [OWNER_EMAIL, OWNER_EMAIL]:
        raise ValueError('author or committer differs from the approved owner email')
    if not github_repo:
        return {'status': 'PASS', 'commit': commit, 'scope': 'LOCAL_HEADERS'}

    output = run('gh', 'api', '--method', 'GET', 'repos/' + github_repo + '/commits/' + commit,
                 '--jq', '{sha, author_id:.author.id, committer_id:.committer.id}')
    try:
        association = json.loads(output)
    except ValueError as exc:
        raise ValueError('invalid GitHub association response') from exc
    if not isinstance(association, dict) or association != {
        'sha': commit, 'author_id': OWNER_ID, 'committer_id': OWNER_ID
    }:
        raise ValueError('account association unresolved, unexpected, or on a different commit')
    return {'status': 'PASS', 'repository': github_repo, **association}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='.')
    parser.add_argument('--commit')
    parser.add_argument('--github-repo', choices=REPOSITORIES)
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.repo, args.commit, args.github_repo)))
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        # Keep raw Git and API output out of the report.
        reason = str(exc) if isinstance(exc, ValueError) else 'readback unavailable'
        print(json.dumps({'status': 'HOLD', 'reason': reason}))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
