import copy
import hashlib
import json
import tempfile
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import probe_attribution as probe


class ProbeTests(unittest.TestCase):
    def setUp(self):
        self.base, self.head = 'a' * 40, 'b' * 40
        self.env = dict(GITHUB_REPOSITORY=probe.REPO, GITHUB_REPOSITORY_ID=str(probe.gate.REPOSITORY_ID),
                        GITHUB_EVENT_NAME='workflow_dispatch', GITHUB_REF='refs/heads/main',
                        GITHUB_WORKFLOW_REF=probe.REPO + '/' + probe.WORKFLOW + '@refs/heads/main',
                        GITHUB_ACTOR_ID=str(probe.gate.OWNER_ID), GITHUB_RUN_ATTEMPT='1',
                        GITHUB_SHA=self.base, GITHUB_WORKFLOW_SHA=self.base, PROBE_HEAD=self.head,
                        PROBE_NUMBER='6', GITHUB_RUN_ID='123')
        repo = {'id': probe.gate.REPOSITORY_ID}
        self.pr = dict(number=6, state='open', merged=False, draft=False, user={'id': probe.gate.OWNER_ID},
                       base={'repo': repo.copy(), 'ref': 'main', 'sha': self.base},
                       head={'repo': repo.copy(), 'sha': self.head})
        self.get = Mock(side_effect=lambda path: {'object': {'sha': self.base}} if path == '/git/ref/heads/main' else copy.deepcopy(self.pr))
        self.git = Mock(side_effect=self.git_call)
        self.check = Mock(return_value={'status': 'PASS', 'manifest_sha256': 'c' * 64, 'verifier_sha256': 'd' * 64})

    def git_call(self, repo, *args):
        if args == ('rev-parse', 'HEAD'): return self.base.encode()
        if args == ('rev-parse', 'FETCH_HEAD'): return self.head.encode()
        if args == ('show', self.base + ':' + probe.POLICY): return b'# DES Attribution Policy 1.0\nfixture'
        if args == ('show', self.base + ':' + probe.WORKFLOW): return b'fixture workflow'
        return b''

    def run_probe(self):
        return probe.probe(Path('.'), self.env, self.get, self.git, self.check)

    def test_pass(self):
        out = self.run_probe()
        self.assertEqual(out['status'], 'PASS')
        self.assertFalse(out['credit_authorized'])
        self.assertEqual(out['head'], self.head)
        self.assertEqual(out['base'], self.base)
        self.assertEqual(out['scope'], 'AG03_PREMERGE_EVIDENCE_V1')
        self.assertEqual(out['policy'], probe.POLICY_VERSION)
        self.assertEqual(out['event'], 'workflow_dispatch')
        self.assertEqual(len(out['policy_sha256']), 64)
        self.assertEqual(len(out['workflow_sha256']), 64)
        self.assertEqual(self.get.call_count, 4)
        self.assertEqual(self.check.call_count, 1)
        for call in self.git.call_args_list:
            self.assertNotIn('checkout', call.args)

    def test_context_rejected(self):
        for key in ('GITHUB_REPOSITORY', 'GITHUB_REPOSITORY_ID', 'GITHUB_EVENT_NAME', 'GITHUB_REF',
                    'GITHUB_WORKFLOW_REF', 'GITHUB_WORKFLOW_SHA', 'GITHUB_ACTOR_ID', 'GITHUB_RUN_ATTEMPT',
                    'GITHUB_SHA', 'PROBE_NUMBER', 'PROBE_HEAD', 'GITHUB_RUN_ID'):
            with self.subTest(key=key):
                original = self.env[key]
                self.env[key] = 'invalid'
                with self.assertRaises(ValueError): self.run_probe()
                self.env[key] = original
        self.git.assert_not_called()
        self.get.assert_not_called()

    def test_wrong_pr(self):
        self.pr['number'] = 7
        with self.assertRaises(ValueError): self.run_probe()
        self.check.assert_not_called()

    def test_fork(self):
        self.pr['head']['repo']['id'] = 123
        with self.assertRaises(ValueError): self.run_probe()

    def test_wrong_author(self):
        self.pr['user']['id'] = 123
        with self.assertRaises(ValueError): self.run_probe()

    def test_draft_or_closed(self):
        for key, value in (('draft', True), ('state', 'closed'), ('merged', True)):
            with self.subTest(key=key):
                old = self.pr[key]; self.pr[key] = value
                with self.assertRaises(ValueError): self.run_probe()
                self.pr[key] = old

    def test_base_head_drift(self):
        for side in ('base', 'head'):
            old = self.pr[side]['sha']; self.pr[side]['sha'] = 'c' * 40
            with self.assertRaises(ValueError): self.run_probe()
            self.pr[side]['sha'] = old

    def test_main_drift(self):
        self.get.side_effect = lambda path: {'object': {'sha': 'c' * 40}}
        with self.assertRaises(ValueError): self.run_probe()

    def test_fetch_drift(self):
        self.git.side_effect = lambda repo, *args: b'c' * 40 if args == ('rev-parse', 'FETCH_HEAD') else self.git_call(repo, *args)
        with self.assertRaises(ValueError): self.run_probe()
        self.check.assert_not_called()

    def test_gate_not_pass(self):
        for status in ('FAIL', 'REVIEW', 'INTAKE'):
            self.check.return_value = {'status': status}
            with self.assertRaises(ValueError): self.run_probe()

    def test_late_drift(self):
        changed = copy.deepcopy(self.pr); changed['head']['sha'] = 'c' * 40
        self.get.side_effect = [{'object': {'sha': self.base}}, self.pr, {'object': {'sha': self.base}}, changed]
        with self.assertRaises(ValueError): self.run_probe()
        self.check.assert_called_once()

    def test_dirty_verifier(self):
        self.git.side_effect = lambda repo, *args: b'?? local' if args[0] == 'status' else self.git_call(repo, *args)
        with self.assertRaises(ValueError): self.run_probe()
        self.get.assert_not_called()

    def test_checkout_mismatch(self):
        self.git.side_effect = lambda repo, *args: b'c' * 40 if args == ('rev-parse', 'HEAD') else self.git_call(repo, *args)
        with self.assertRaises(ValueError): self.run_probe()
        self.get.assert_not_called()

    def event(self):
        self.env['GITHUB_EVENT_NAME'] = 'pull_request_target'
        self.env.pop('PROBE_NUMBER', None)
        self.env.pop('PROBE_HEAD', None)
        return {'action': 'ready_for_review', 'repository': {'id': probe.gate.REPOSITORY_ID},
                'sender': {'id': probe.gate.OWNER_ID}, 'pull_request': copy.deepcopy(self.pr)}

    def auto(self, event):
        return probe.probe(Path('.'), self.env, self.get, self.git, self.check, event=event)

    def test_auto_ready(self):
        out = self.auto(self.event())
        self.assertEqual(out['event'], 'pull_request_target')
        self.assertEqual(out['head'], self.head)
        self.assertFalse(out['credit_authorized'])

    def test_auto_supported_actions(self):
        event = self.event()
        for action in ('opened', 'synchronize', 'reopened', 'ready_for_review'):
            event['action'] = action
            self.assertEqual(self.auto(event)['status'], 'PASS')

    def test_auto_bad_action(self):
        event = self.event(); event['action'] = 'closed'
        with self.assertRaises(ValueError): self.auto(event)
        self.git.assert_not_called()

    def test_auto_wrong_sender(self):
        event = self.event(); event['sender']['id'] = 1
        with self.assertRaises(ValueError): self.auto(event)
        self.git.assert_not_called()

    def test_auto_wrong_repo(self):
        event = self.event(); event['repository']['id'] = 1
        with self.assertRaises(ValueError): self.auto(event)
        self.git.assert_not_called()

    def test_auto_draft(self):
        event = self.event(); event['pull_request']['draft'] = True
        with self.assertRaises(ValueError): self.auto(event)
        self.git.assert_not_called()

    def test_auto_wrong_head(self):
        event = self.event(); event['pull_request']['head']['sha'] = 'c' * 40
        with self.assertRaises(ValueError): self.auto(event)
        self.check.assert_not_called()

    def test_auto_wrong_base(self):
        event = self.event(); event['pull_request']['base']['sha'] = 'c' * 40
        with self.assertRaises(ValueError): self.auto(event)
        self.git.assert_not_called()

    def test_auto_missing_event(self):
        self.event()
        with self.assertRaises(ValueError): self.auto(None)
        self.git.assert_not_called()

    def test_policy_absent(self):
        self.git.side_effect = lambda repo, *args: b'' if args == ('show', self.base + ':' + probe.POLICY) else self.git_call(repo, *args)
        with self.assertRaises(ValueError): self.run_probe()
        self.check.assert_not_called()

    def test_auto_real_git_objects(self):
        # Only the API/event is simulated; the Git fetch, diff and declaration are real.
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            git = probe.gate.git
            git(repo, 'init', '-q')
            git(repo, 'config', 'user.name', 'Fixture')
            git(repo, 'config', 'user.email', 'fixture@example.invalid')
            git(repo, 'config', 'core.autocrlf', 'false')
            for path, content in ((probe.POLICY, '# DES Attribution Policy 1.0\nfixture\n'),
                                  (probe.WORKFLOW, 'fixture workflow\n'),
                                  ('scripts/check_attribution.py', '# trusted fixture\n')):
                p = repo / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
            git(repo, 'add', '-A'); git(repo, 'commit', '-qm', 'base')
            self.base = git(repo, 'rev-parse', 'HEAD').decode().strip()
            git(repo, 'checkout', '-qb', 'candidate')
            path = repo / probe.gate.ROOT / 'pr-6.json'; path.parent.mkdir(parents=True)
            doc = dict(schema=probe.gate.SCHEMA, repository_id=probe.gate.REPOSITORY_ID,
                       pull_request=6, mandate_ref='FIXTURE-AG03', executor_role='OWNER_DELEGATED',
                       executors=['Echo'], collaboration='NONE_DECLARED',
                       acceptance='OWNER_AUTHENTICATED_MERGE', scope='EXACT_PR_HEAD')
            raw = json.dumps(doc).encode(); path.write_bytes(raw)
            (repo / 'scripts/check_attribution.py').write_text('raise RuntimeError("candidate executed")\n')
            git(repo, 'add', '-A'); git(repo, 'commit', '-qm', 'candidate')
            self.head = git(repo, 'rev-parse', 'HEAD').decode().strip()
            git(repo, 'update-ref', 'refs/pull/6/head', self.head)
            git(repo, 'checkout', '-q', '--detach', self.base)
            self.env.update(GITHUB_SHA=self.base, GITHUB_WORKFLOW_SHA=self.base)
            self.pr['base']['sha'] = self.base; self.pr['head']['sha'] = self.head
            with patch.object(probe, 'GIT_URL', str(repo)):
                out = probe.probe(repo, self.env, self.get, event=self.event())
            self.assertEqual(out['head'], self.head)
            self.assertEqual(out['manifest_sha256'], hashlib.sha256(raw).hexdigest())
            self.assertFalse(out['credit_authorized'])
            self.assertEqual(git(repo, 'rev-parse', 'HEAD').decode().strip(), self.base)
            self.assertEqual(git(repo, 'status', '--porcelain', '--untracked-files=all'), b'')
            self.assertEqual((repo / 'scripts/check_attribution.py').read_text(), '# trusted fixture\n')
