import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

SRC = Path(__file__).resolve().parents[1] / 'scripts/check-git-identity.py'
SPEC = importlib.util.spec_from_file_location('check_git_identity', SRC)
identity = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(identity)

COMMIT = 'a' * 40


class GitIdentityTests(unittest.TestCase):
    def setUp(self):
        lab = tempfile.TemporaryDirectory()
        self.addCleanup(lab.cleanup)
        self.repo = lab.name
        env = {
            k: v for k, v in os.environ.items()
            if not k.startswith(('GIT_AUTHOR_', 'GIT_COMMITTER_', 'GIT_CONFIG_'))
        }
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1')
        environment = patch.dict(os.environ, env, clear=True)
        environment.start()
        self.addCleanup(environment.stop)
        self.git('init', '-q')
        self.git('config', 'user.name', 'BeerBelgio')
        self.git('config', 'user.email', identity.OWNER_EMAIL)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', self.repo, *args], text=True).strip()

    def test_effective_author_and_committer(self):
        self.assertEqual(identity.check(self.repo)['status'], 'PASS')
        for role in ('AUTHOR', 'COMMITTER'):
            with self.subTest(role=role), patch.dict(os.environ, {f'GIT_{role}_EMAIL': 'other@example.invalid'}):
                with self.assertRaisesRegex(ValueError, 'differs'):
                    identity.check(self.repo)

    def test_exact_persisted_headers(self):
        self.git('commit', '--allow-empty', '-qm', 'owner fixture')
        self.assertEqual(identity.check(self.repo, self.git('rev-parse', 'HEAD'))['status'], 'PASS')
        self.git('commit', '--allow-empty', '--author', 'Fixture <other@example.invalid>', '-qm', 'author override')
        with self.assertRaisesRegex(ValueError, 'differs'):
            identity.check(self.repo, self.git('rev-parse', 'HEAD'))
        with self.assertRaisesRegex(ValueError, 'exact full SHA'):
            identity.check(self.repo, 'HEAD')

    def test_rest_routes_for_eight_repositories(self):
        local = '\n'.join([COMMIT, identity.OWNER_EMAIL, identity.OWNER_EMAIL])
        remote = json.dumps({'sha': COMMIT, 'author_id': identity.OWNER_ID, 'committer_id': identity.OWNER_ID})
        self.assertEqual(len(set(identity.REPOSITORIES)), 8)
        for repo in identity.REPOSITORIES:
            with self.subTest(repo=repo), patch.object(identity, 'run', side_effect=[local, remote]) as call:
                self.assertEqual(identity.check(self.repo, COMMIT, repo)['repository'], repo)
                self.assertEqual(call.call_args.args[2:5], ('--method', 'GET', f'repos/{repo}/commits/{COMMIT}'))

    def test_remote_mismatches_fail_closed(self):
        local = '\n'.join([COMMIT, identity.OWNER_EMAIL, identity.OWNER_EMAIL])
        valid = {'sha': COMMIT, 'author_id': identity.OWNER_ID, 'committer_id': identity.OWNER_ID}
        for change in ({'sha': 'b' * 40}, {'author_id': None}, {'committer_id': 58981}):
            with self.subTest(change=change), patch.object(identity, 'run', side_effect=[local, json.dumps(valid | change)]):
                with self.assertRaisesRegex(ValueError, 'association'):
                    identity.check(self.repo, COMMIT, identity.REPOSITORIES[0])
        with self.assertRaisesRegex(ValueError, 'scope'):
            identity.check(self.repo, COMMIT, 'other/repo')
        with self.assertRaisesRegex(ValueError, 'exact commit'):
            identity.check(self.repo, github_repo=identity.REPOSITORIES[0])


if __name__ == '__main__':
    unittest.main()
