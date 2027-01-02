import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'scripts/check-git-identity.py'
sys.path.insert(0, str(ROOT / 'scripts'))
import identity_source
import importlib.util
SPEC = importlib.util.spec_from_file_location('check_git_identity', SRC)
identity = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(identity)

COMMIT = 'a' * 40
BASE = '1' * 40
HEAD = '2' * 40
OWNER_EMAIL = identity.OWNER_EMAIL
OWNER_ID = identity.OWNER_ID
OWNER_LOGIN = identity.OWNER_LOGIN


def api_commit(sha, *, author_email=OWNER_EMAIL, committer_email=OWNER_EMAIL,
               author_id=OWNER_ID, committer_id=OWNER_ID, message='fixture',
               verified=False, reason='unsigned', signature=None, parents=None, files=None):
    return {
        'sha': sha,
        'parents': [{'sha': p} for p in (parents if parents is not None else [BASE])],
        'commit': {
            'author': {'name': 'BeerBelgio', 'email': author_email},
            'committer': {'name': 'BeerBelgio', 'email': committer_email},
            'message': message,
            'verification': {'verified': verified, 'reason': reason, 'signature': signature},
        },
        'author': ({'id': author_id, 'login': OWNER_LOGIN if author_id == OWNER_ID else 'other', 'type': 'User'}
                   if author_id is not None else None),
        'committer': ({'id': committer_id, 'login': OWNER_LOGIN if committer_id == OWNER_ID else 'other', 'type': 'User'}
                      if committer_id is not None else None),
        'files': files if files is not None else [{'filename': 'README.md'}],
    }


class CanonicalSourceTests(unittest.TestCase):
    def test_canonical_source_loads(self):
        source = identity_source.load()
        self.assertEqual(source['schema'], 'DES_AUTHORIZED_IDENTITIES_V1')
        self.assertEqual(source['owner']['account_id'], 310602177)
        self.assertEqual(source['owner']['login'], 'BeerBelgio')
        self.assertEqual(source['owner']['email'], OWNER_EMAIL)
        self.assertEqual(len(source['governed_repositories']), 8)
        self.assertEqual(len({r['full_name'] for r in source['governed_repositories']}), 8)
        self.assertEqual(len(identity_source.digest()), 64)

    def test_duplicate_json_key_rejected(self):
        raw = json.dumps(identity_source.load()).replace(
            '"schema": "DES_AUTHORIZED_IDENTITIES_V1"',
            '"schema": "DES_AUTHORIZED_IDENTITIES_V1", "schema": "DES_AUTHORIZED_IDENTITIES_V1"')
        with self.assertRaises(ValueError):
            identity_source.parse(raw.encode())

    def test_email_must_match_id_and_login(self):
        source = identity_source.load()
        source['owner']['email'] = '82985995+BeerBelgio@users.noreply.github.com'
        with self.assertRaises(ValueError):
            identity_source.parse(json.dumps(source).encode())

    def test_repository_scope_and_protected_paths(self):
        source = identity_source.load()
        for repo in identity.REPOSITORIES:
            self.assertTrue(identity_source.is_protected(source, repo, '.github/workflows/attribution-identity.yml'))
        self.assertFalse(identity_source.is_protected(source, 'BeerBelgio/DataBrag', 'README.md'))
        self.assertTrue(identity_source.is_protected(source, 'BeerBelgio/DataBrag', '.github/workflows/qualification-attribution-identity.yml'))
        self.assertTrue(identity_source.is_protected(source, 'BeerBelgio/DataBrag', '.github/workflows/attribution-identity.yml'))
        self.assertTrue(identity_source.is_protected(source, 'BeerBelgio/DataBrag', '.github/workflows/other.yml'))
        self.assertTrue(identity_source.is_protected(source, 'BeerBelgio/Digital-EcoSystem', 'scripts/check-git-identity.py'))
        self.assertTrue(identity_source.is_protected(source, 'BeerBelgio/Digital-EcoSystem', 'SYSTEM/ATTRIBUTION/mandates/pr-61.json'))
        self.assertFalse(identity.protected_change(source, 'BeerBelgio/Digital-EcoSystem', 'SYSTEM/ATTRIBUTION/mandates/pr-61.json', 'added', 61))
        self.assertTrue(identity.protected_change(source, 'BeerBelgio/Digital-EcoSystem', 'SYSTEM/ATTRIBUTION/mandates/pr-60.json', 'added', 61))
        self.assertTrue(identity.protected_change(source, 'BeerBelgio/Digital-EcoSystem', 'SYSTEM/ATTRIBUTION/mandates/pr-61.json', 'modified', 61))
        self.assertTrue(identity.protected_change(source, 'BeerBelgio/Digital-EcoSystem', 'SYSTEM/ATTRIBUTION/mandates/pr-61.json', 'added', 62))
        self.assertFalse(identity.protected_change(source, 'BeerBelgio/DataBrag', 'SYSTEM/ATTRIBUTION/mandates/pr-61.json', 'added', 61))
        with self.assertRaises(ValueError):
            identity_source.repository(source, 'BeerBelgio/other')


class LocalIdentityTests(unittest.TestCase):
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
        self.git('config', 'user.email', OWNER_EMAIL)
        self.git('config', 'core.hooksPath', os.devnull)

    def git(self, *args, env=None):
        return subprocess.check_output(['git', '-C', self.repo, *args], text=True,
                                       env=env).strip()

    def commit(self, message='fixture', author=None, committer_email=None):
        self.git('add', '-A')
        command = ['git', '-C', self.repo, 'commit', '--allow-empty', '-qm', message]
        environment = dict(os.environ)
        if author:
            command += ['--author', author]
        if committer_email:
            environment['GIT_COMMITTER_EMAIL'] = committer_email
        subprocess.check_call(command, env=environment)
        return self.git('rev-parse', 'HEAD')

    def test_effective_author_and_committer(self):
        self.assertEqual(identity.check(self.repo)['status'], 'PASS')
        for role in ('AUTHOR', 'COMMITTER'):
            with self.subTest(role=role), patch.dict(os.environ, {f'GIT_{role}_EMAIL': 'other@example.invalid'}):
                with self.assertRaisesRegex(ValueError, 'differs'):
                    identity.check(self.repo)

    def test_missing_configuration_fails(self):
        self.git('config', '--unset', 'user.email')
        with self.assertRaises(ValueError):
            identity.check(self.repo)

    def test_exact_persisted_headers(self):
        self.git('commit', '--allow-empty', '-qm', 'owner fixture')
        self.assertEqual(identity.check(self.repo, self.git('rev-parse', 'HEAD'))['status'], 'PASS')
        self.git('commit', '--allow-empty', '--author', 'Fixture <other@example.invalid>', '-qm', 'author override')
        with self.assertRaisesRegex(ValueError, 'differs'):
            identity.check(self.repo, self.git('rev-parse', 'HEAD'))
        with self.assertRaisesRegex(ValueError, 'exact full SHA'):
            identity.check(self.repo, 'HEAD')

    def test_display_name_variation_with_owner_email_is_legitimate(self):
        self.git('config', 'user.name', 'Matteo Belgiovine')
        self.assertEqual(identity.check(self.repo)['status'], 'PASS')

    def test_secondary_attribution_rejected(self):
        for message in ('fixture\n\nCo-authored-by: Other <other@example.invalid>',
                        'fixture\n\nco-authored-by : Other <x@example.invalid>',
                        'fixture\n\nCo-committer: Other <x@example.invalid>'):
            with self.subTest(message=message):
                (Path(self.repo) / 'file.txt').write_text(message)
                self.git('add', 'file.txt')
                self.git('commit', '-qm', message)
                with self.assertRaisesRegex(ValueError, 'secondary attribution'):
                    identity.check(self.repo, self.git('rev-parse', 'HEAD'))

    def test_range_all_scenarios(self):
        (Path(self.repo) / 'base.txt').write_text('base')
        base = self.commit('base')
        (Path(self.repo) / 'good.txt').write_text('good')
        good = self.commit('good')
        out = identity.check(self.repo, range_spec=f'{base}..{good}')
        self.assertEqual(out['commits'], 1)

        (Path(self.repo) / 'bad-author.txt').write_text('bad author')
        bad_author = self.commit('bad author', author='Other <other@example.invalid>')
        with self.assertRaisesRegex(ValueError, 'differs'):
            identity.check(self.repo, range_spec=f'{base}..{bad_author}')

        (Path(self.repo) / 'bad-committer.txt').write_text('bad committer')
        bad_committer = self.commit('bad committer', committer_email='82985995+BeerBelgio@users.noreply.github.com')
        with self.assertRaisesRegex(ValueError, 'differs'):
            identity.check(self.repo, range_spec=f'{base}..{bad_committer}')

        (Path(self.repo) / 'good-after-bad.txt').write_text('good after bad')
        good_after_bad = self.commit('good after bad')
        with self.assertRaisesRegex(ValueError, 'differs'):
            identity.check(self.repo, range_spec=f'{base}..{good_after_bad}')

    def test_no_verify_bypass_still_fails_range(self):
        (Path(self.repo) / 'base.txt').write_text('base')
        base = self.commit('base')
        (Path(self.repo) / 'bypass.txt').write_text('bypass')
        self.git('add', 'bypass.txt')
        subprocess.check_call(['git', '-C', self.repo, '-c', 'user.email=82985995+BeerBelgio@users.noreply.github.com',
                               'commit', '--no-verify', '-qm', 'bypass hooks'])
        head = self.git('rev-parse', 'HEAD')
        with self.assertRaisesRegex(ValueError, 'differs'):
            identity.check(self.repo, range_spec=f'{base}..{head}')

    def test_non_linear_history_fails_range(self):
        (Path(self.repo) / 'base.txt').write_text('base')
        base = self.commit('base')
        main_branch = self.git('rev-parse', '--abbrev-ref', 'HEAD')
        self.git('checkout', '-q', '-b', 'side')
        (Path(self.repo) / 'side.txt').write_text('side')
        self.commit('side')
        self.git('checkout', '-q', main_branch)
        (Path(self.repo) / 'main.txt').write_text('main')
        self.commit('main')
        self.git('merge', '-q', '--no-ff', '--no-edit', 'side')
        head = self.git('rev-parse', 'HEAD')
        with self.assertRaisesRegex(ValueError, 'linear'):
            identity.check(self.repo, range_spec=f'{base}..{head}')

    def test_rest_routes_for_eight_repositories(self):
        local = api_commit(COMMIT, parents=[BASE])
        with patch.object(identity, 'git_commit', return_value={
                'sha': COMMIT, 'author_name': 'BeerBelgio', 'author_email': OWNER_EMAIL,
                'committer_name': 'BeerBelgio', 'committer_email': OWNER_EMAIL, 'message': 'fixture'}):
            for repo in identity.REPOSITORIES:
                with self.subTest(repo=repo), patch.object(identity, 'run', return_value=json.dumps(local)) as call:
                    result = identity.check(self.repo, COMMIT, repo)
                    self.assertEqual(result['repository'], repo)
                    self.assertEqual(call.call_args.args[0:3], ('gh', 'api', '--method'))
                    self.assertEqual(call.call_args.args[4], f'repos/{repo}/commits/{COMMIT}')

    def test_remote_mismatches_fail_closed(self):
        local_commit = {
            'sha': COMMIT, 'author_name': 'BeerBelgio', 'author_email': OWNER_EMAIL,
            'committer_name': 'BeerBelgio', 'committer_email': OWNER_EMAIL, 'message': 'fixture'}
        valid = api_commit(COMMIT, parents=[BASE])
        for change in ({'author': None},
                       {'author': {'id': 82985995, 'login': 'ashvinivlog', 'type': 'User'}},
                       {'committer': {'id': 58981, 'login': 'other', 'type': 'User'}},
                       {'sha': 'b' * 40}):
            with self.subTest(change=change), \
                    patch.object(identity, 'git_commit', return_value=local_commit), \
                    patch.object(identity, 'run', return_value=json.dumps(valid | change)):
                with self.assertRaisesRegex(ValueError, 'account|SHA'):
                    identity.check(self.repo, COMMIT, identity.REPOSITORIES[0])
        with patch.object(identity, 'git_commit', return_value=local_commit):
            with self.assertRaisesRegex(ValueError, 'scope'):
                identity.check(self.repo, COMMIT, 'other/repo')
        with self.assertRaisesRegex(ValueError, 'exact commit'):
            identity.check(self.repo, github_repo=identity.REPOSITORIES[0])

    def test_unsigned_correct_commit_passes(self):
        local_commit = {
            'sha': COMMIT, 'author_name': 'BeerBelgio', 'author_email': OWNER_EMAIL,
            'committer_name': 'Matteo Belgiovine', 'committer_email': OWNER_EMAIL, 'message': 'fixture'}
        remote = api_commit(COMMIT, parents=[BASE], verified=False, reason='unsigned')
        with patch.object(identity, 'git_commit', return_value=local_commit), \
                patch.object(identity, 'run', return_value=json.dumps(remote)):
            result = identity.check(self.repo, COMMIT, identity.REPOSITORIES[0])
            self.assertEqual(result['status'], 'PASS')
            self.assertFalse(result['signature_verified'])
            self.assertEqual(result['signature_reason'], 'unsigned')


class PullRequestGateTests(unittest.TestCase):
    def setUp(self):
        self.pr = {
            'number': 7, 'state': 'open', 'merged': False, 'draft': False,
            'user': {'id': OWNER_ID, 'login': OWNER_LOGIN, 'type': 'User'},
            'base': {'ref': 'main', 'sha': BASE, 'repo': {'id': 1471968926, 'full_name': 'BeerBelgio/DataBrag'}},
            'head': {'ref': 'echo/fixture', 'sha': HEAD, 'repo': {'id': 1471968926, 'full_name': 'BeerBelgio/DataBrag'}},
            'changed_files': 1, 'commits': 1,
        }
        self.main = {'object': {'sha': BASE}}
        self.files = [{'filename': 'README.md'}]
        self.commits = [api_commit(HEAD, parents=[BASE])]
        self.details = {HEAD: self.commits[0]}

    def paged(self, values):
        return values

    def run_check(self):
        def fake_get(path):
            if '/pulls/7' in path and path.endswith('/pulls/7'):
                return self.pr
            if path.endswith('/git/ref/heads/main'):
                return self.main
            if '/commits/' in path:
                sha = path.rsplit('/', 1)[1]
                return self.details[sha]
            raise AssertionError(path)

        def fake_pages(path, limit):
            if path.endswith('/files'):
                return self.files
            if path.endswith('/commits'):
                return self.commits
            raise AssertionError(path)

        with patch.object(identity, 'gh_get', side_effect=fake_get), \
                patch.object(identity, 'gh_pages', side_effect=fake_pages):
            return identity.check_pr('BeerBelgio/DataBrag', 7, BASE, HEAD)

    def test_positive_unsigned_authorized(self):
        out = self.run_check()
        self.assertEqual(out['status'], 'PASS')
        self.assertEqual(out['commits'], 1)
        self.assertEqual(out['signatures']['unsigned'], 1)
        self.assertFalse(out['credit_authorized'])

    def test_draft_pr_rejected(self):
        self.pr['draft'] = True
        with self.assertRaisesRegex(ValueError, 'not ready for review'):
            self.run_check()

    def test_invalid_signature_state_rejected(self):
        for change in ({'verified': False, 'reason': 'invalid', 'signature': 'bad'},
                       {'verified': False, 'reason': 'unknown_key', 'signature': 'x'},
                       {'verified': False, 'reason': 'unsigned', 'signature': 'x'},
                       {'verified': True, 'reason': 'unsigned', 'signature': None}):
            with self.subTest(change=change):
                detail = api_commit(HEAD, parents=[BASE], **change)
                self.commits = [detail]
                self.details = {HEAD: detail}
                with self.assertRaisesRegex(ValueError, 'signature state'):
                    self.run_check()

    def test_valid_signature_accepted(self):
        detail = api_commit(HEAD, parents=[BASE], verified=True, reason='valid', signature='sig')
        self.commits = [detail]
        self.details = {HEAD: detail}
        self.assertEqual(self.run_check()['signatures']['verified'], 1)

    def test_unauthorized_author_and_committer(self):
        for change in ({'author_id': 82985995}, {'committer_id': 82985995},
                       {'author_id': None}, {'committer_id': None},
                       {'author_email': '82985995+BeerBelgio@users.noreply.github.com'},
                       {'committer_email': '82985995+BeerBelgio@users.noreply.github.com'}):
            with self.subTest(change=change):
                detail = api_commit(HEAD, parents=[BASE], **change)
                self.commits = [detail]
                self.details = {HEAD: detail}
                with self.assertRaises(ValueError):
                    self.run_check()

    def test_secondary_attribution(self):
        detail = api_commit(HEAD, parents=[BASE], message='fixture\n\nCo-authored-by: Other <x@example.invalid>')
        self.commits = [detail]
        self.details = {HEAD: detail}
        with self.assertRaisesRegex(ValueError, 'secondary attribution'):
            self.run_check()

    def test_intermediate_commit_nonconforming(self):
        middle = '3' * 40
        bad = api_commit(middle, parents=[BASE], author_id=82985995)
        good = api_commit(HEAD, parents=[middle])
        self.pr['commits'] = 2
        self.commits = [bad, good]
        self.details = {middle: bad, HEAD: good}
        with self.assertRaises(ValueError):
            self.run_check()

    def test_protected_workflow_change_in_pr_and_intermediate(self):
        for path in ('.github/workflows/attribution-identity.yml', '.github/workflows/other.yml'):
            with self.subTest(path=path):
                self.setUp()
                self.files = [{'filename': path, 'status': 'added'}]
                with self.assertRaisesRegex(ValueError, 'protected'):
                    self.run_check()
        self.setUp()
        self.files = [{'filename': 'README.md', 'status': 'modified'}]
        middle = '3' * 40
        bad = api_commit(middle, parents=[BASE], files=[{'filename': '.github/workflows/other.yml', 'status': 'added'}])
        good = api_commit(HEAD, parents=[middle], files=[{'filename': 'README.md', 'status': 'modified'}])
        self.pr['commits'] = 2
        self.commits = [bad, good]
        self.details = {middle: bad, HEAD: good}
        with self.assertRaisesRegex(ValueError, 'protected'):
            self.run_check()

    def test_rename_of_protected_path_rejected(self):
        self.files = [{'filename': 'docs/x.yml', 'previous_filename': '.github/workflows/attribution-identity.yml', 'status': 'renamed'}]
        with self.assertRaisesRegex(ValueError, 'protected'):
            self.run_check()

    def test_fork_non_owner_and_stale_base_rejected(self):
        cases = [
            lambda: self.pr['head']['repo'].update({'id': 1, 'full_name': 'fork/repo'}),
            lambda: self.pr['user'].update({'id': 82985995, 'login': 'ashvinivlog'}),
            lambda: self.main['object'].update({'sha': '9' * 40}),
            lambda: self.pr['base'].update({'sha': '9' * 40}),
            lambda: self.pr.update({'state': 'closed'}),
            lambda: self.pr.update({'merged': True}),
        ]
        for mutate in cases:
            self.setUp()
            mutate()
            with self.assertRaises(ValueError):
                self.run_check()

    def test_missing_or_truncated_inventory_rejected(self):
        self.pr['commits'] = 2
        with self.assertRaisesRegex(ValueError, 'inventory'):
            self.run_check()
        self.setUp()
        self.pr['changed_files'] = 2
        with self.assertRaisesRegex(ValueError, 'inventory'):
            self.run_check()

    def test_post_status_success_and_failure(self):
        with patch.object(identity, 'run') as call:
            identity.post_status('BeerBelgio/DataBrag', HEAD, 'success', 'ok', identity._IDENTITIES)
            args = call.call_args.args
            self.assertEqual(args[:4], ('gh', 'api', '--method', 'POST'))
            self.assertIn('state=success', args)
            self.assertIn('context=' + identity.GATE_CONTEXT, args)
        with patch.object(identity, 'run') as call:
            identity.post_status('BeerBelgio/DataBrag', HEAD, 'failure', 'no', identity._IDENTITIES)
            self.assertIn('state=failure', call.call_args.args)


class HostedLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.repo = 'BeerBelgio/DataBrag'
        self.base = BASE
        self.head = HEAD
        self.pr = {
            'number': 7, 'state': 'open', 'merged': False, 'draft': False,
            'user': {'id': OWNER_ID, 'login': OWNER_LOGIN, 'type': 'User'},
            'base': {'ref': 'main', 'sha': self.base, 'repo': {'id': 1471968926, 'full_name': self.repo}},
            'head': {'ref': 'echo/fixture', 'sha': self.head, 'repo': {'id': 1471968926, 'full_name': self.repo}},
            'changed_files': 2, 'commits': 1,
        }
        self.files = [
            {'filename': '.des/attribution/mandates/pr-7.json', 'status': 'added'},
            {'filename': 'README.md', 'status': 'modified'},
        ]
        self.main = {'object': {'sha': self.base}}
        self.commit = api_commit(self.head, parents=[self.base], files=copy_files(self.files))
        self.commits = [self.commit]
        self.details = {self.head: self.commit}
        self.statuses = []
        self.calls = []
        self.current_run_id = None
        self.status_seq = 0

    def fake_post(self, repo, head, state, description, source):
        self.calls.append((head, state, description))
        self.status_seq += 1
        run = self.current_run_id or '0'
        self.statuses.insert(0, {
            'id': self.status_seq, 'context': source['gate']['context'],
            'state': state, 'description': description,
            'target_url': f'https://github.com/{repo}/actions/runs/{run}',
        })

    def fake_get(self, path):
        if path == 'repos/' + self.repo + '/pulls/7':
            return json.loads(json.dumps(self.pr))
        if path == 'repos/' + self.repo + '/git/ref/heads/main':
            return json.loads(json.dumps(self.main))
        if path.startswith('repos/' + self.repo + '/commits/'):
            sha = path.rsplit('/', 1)[1]
            return json.loads(json.dumps(self.details[sha]))
        raise AssertionError(path)

    def fake_pages(self, path, limit, key='id'):
        if path.endswith('/statuses'):
            return json.loads(json.dumps(self.statuses))
        if path.endswith('/files'):
            return json.loads(json.dumps(self.files))
        if path.endswith('/commits'):
            return json.loads(json.dumps(self.commits))
        raise AssertionError(path)

    def run_gate(self, action='ready_for_review', *, event_head=None, event_base=None, run_id='100'):
        self.current_run_id = run_id
        with patch.object(identity, 'gh_get', side_effect=self.fake_get), \
                patch.object(identity, 'gh_pages', side_effect=self.fake_pages):
            return identity.run_hosted_pr(
                self.repo, 7, self.base, self.head, identity._IDENTITIES,
                event_action=action, event_head=event_head,
                event_base=event_base, post=self.fake_post, run_id=run_id)

    def test_draft_opened_is_pending_without_failure(self):
        self.pr['draft'] = True
        out = self.run_gate('opened')
        self.assertEqual(out['status'], 'PENDING')
        self.assertEqual(out['lifecycle'], 'DRAFT')
        self.assertFalse(out['qualified'])
        self.assertEqual([x[1] for x in self.calls], ['pending'])
        self.assertNotIn('failure', [x[1] for x in self.calls])

    def test_draft_commit_update_stays_pending(self):
        self.pr['draft'] = True
        out = self.run_gate('synchronize')
        self.assertEqual(out['status'], 'PENDING')
        self.assertEqual([x[1] for x in self.calls], ['pending'])

    def test_ready_valid_passes(self):
        out = self.run_gate('ready_for_review')
        self.assertEqual(out['status'], 'PASS')
        self.assertTrue(out['qualified'])
        self.assertEqual([x[1] for x in self.calls], ['success'])
        self.assertEqual(self.calls[0][2], identity.DESCRIPTION_SUCCESS)

    def test_ready_invalid_manifest_boundary_fails(self):
        self.repo = 'BeerBelgio/Digital-EcoSystem'
        rid = 1478953693
        self.pr['base']['repo'] = {'id': rid, 'full_name': self.repo}
        self.pr['head']['repo'] = {'id': rid, 'full_name': self.repo}
        self.pr['changed_files'] = 1
        self.files = [{'filename': 'SYSTEM/ATTRIBUTION/mandates/pr-8.json', 'status': 'added'}]
        self.commits = [api_commit(self.head, parents=[self.base], files=self.files)]
        self.details[self.head] = self.commits[0]
        out = self.run_gate('ready_for_review')
        self.assertEqual(out['status'], 'FAILURE')
        self.assertEqual([x[1] for x in self.calls], ['failure'])

    def test_ready_draft_ready_same_head_invalidates_then_requalifies(self):
        out = self.run_gate('ready_for_review', run_id='100')
        self.assertEqual(out['status'], 'PASS')
        self.assertEqual([x[1] for x in self.calls], ['success'])
        self.pr['draft'] = True
        out = self.run_gate('converted_to_draft', run_id='200')
        self.assertEqual(out['status'], 'PENDING')
        self.assertEqual([x[1] for x in self.calls], ['success', 'pending'])
        self.pr['draft'] = False
        out = self.run_gate('ready_for_review', run_id='300')
        self.assertEqual(out['status'], 'PASS')
        self.assertEqual([x[1] for x in self.calls], ['success', 'pending', 'success'])

    def test_stale_draft_event_does_not_overwrite_newer_ready_qualification(self):
        self.pr['draft'] = False
        self.statuses = [{
            'id': 1, 'context': identity.GATE_CONTEXT,
            'state': 'success', 'description': identity.DESCRIPTION_SUCCESS,
            'target_url': f'https://github.com/{self.repo}/actions/runs/300',
        }]
        out = self.run_gate('converted_to_draft', run_id='150')
        self.assertEqual(out['status'], 'STALE')
        self.assertEqual(self.calls, [])

    def test_old_ready_run_cannot_overwrite_newer_success(self):
        self.statuses = [{
            'id': 1, 'context': identity.GATE_CONTEXT,
            'state': 'success', 'description': identity.DESCRIPTION_SUCCESS,
            'target_url': f'https://github.com/{self.repo}/actions/runs/300',
        }]
        out = self.run_gate('ready_for_review', run_id='100')
        self.assertEqual(out['status'], 'STALE')
        self.assertTrue(out.get('superseded'))
        self.assertEqual(self.calls, [])

    def test_old_draft_run_cannot_overwrite_newer_success(self):
        # Current PR is Draft, but a newer run already posted success? A newer
        # state must win; the older run is superseded by its workflow run ID.
        self.pr['draft'] = True
        self.statuses = [{
            'id': 1, 'context': identity.GATE_CONTEXT,
            'state': 'success', 'description': identity.DESCRIPTION_SUCCESS,
            'target_url': f'https://github.com/{self.repo}/actions/runs/300',
        }]
        out = self.run_gate('converted_to_draft', run_id='150')
        self.assertEqual(out['status'], 'STALE')
        self.assertTrue(out.get('superseded'))
        self.assertEqual(self.calls, [])

    def test_ready_event_sees_current_draft_and_posts_pending(self):
        self.pr['draft'] = True
        out = self.run_gate('ready_for_review', run_id='200')
        self.assertEqual(out['status'], 'PENDING')
        self.assertEqual([x[1] for x in self.calls], ['pending'])

    def test_stale_event_head_is_ignored(self):
        out = self.run_gate('ready_for_review', event_head='c' * 40, run_id='200')
        self.assertEqual(out['status'], 'STALE')
        self.assertEqual(self.calls, [])

    def test_base_drift_fails_closed(self):
        self.pr['base']['sha'] = 'd' * 40
        out = self.run_gate('ready_for_review', run_id='200')
        self.assertEqual(out['status'], 'FAILURE')
        self.assertEqual([x[1] for x in self.calls], ['failure'])

    def test_unauthorized_identity_fails(self):
        self.pr['user'] = {'id': 12, 'login': 'other', 'type': 'User'}
        out = self.run_gate('ready_for_review', run_id='200')
        self.assertEqual(out['status'], 'FAILURE')
        self.assertEqual([x[1] for x in self.calls], ['failure'])

    def test_protected_path_modification_fails(self):
        self.pr['changed_files'] = 1
        self.files = [{'filename': '.github/workflows/attribution-identity.yml', 'status': 'modified'}]
        self.commits = [api_commit(self.head, parents=[self.base], files=self.files)]
        self.details[self.head] = self.commits[0]
        out = self.run_gate('ready_for_review', run_id='200')
        self.assertEqual(out['status'], 'FAILURE')
        self.assertEqual([x[1] for x in self.calls], ['failure'])


def copy_files(files):
    return json.loads(json.dumps(files))


class SourceVerificationTests(unittest.TestCase):
    def test_verify_source_api(self):
        source = identity_source.load()
        owner = source['owner']
        commit = api_commit(owner['verification_commit'], parents=[BASE])
        with patch.object(identity, 'gh_get', side_effect=[{'id': owner['account_id'], 'login': owner['login']}, commit]):
            out = identity.verify_source_api(source)
            self.assertEqual(out['status'], 'PASS')
            self.assertEqual(out['owner_account_id'], 310602177)
        with patch.object(identity, 'gh_get', side_effect=[{'id': 82985995, 'login': 'ashvinivlog'}, commit]):
            with self.assertRaises(ValueError):
                identity.verify_source_api(source)


if __name__ == '__main__':
    unittest.main()
