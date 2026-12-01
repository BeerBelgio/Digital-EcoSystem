import copy
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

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
        self.pr = dict(number=6, state='open', merged=False, draft=True, user={'id': probe.gate.OWNER_ID},
                       base={'repo': repo.copy(), 'ref': 'main', 'sha': self.base},
                       head={'repo': repo.copy(), 'sha': self.head})
        self.get = Mock(side_effect=lambda path: {'object': {'sha': self.base}} if path == '/git/ref/heads/main' else copy.deepcopy(self.pr))
        self.git = Mock(side_effect=self.git_call)
        self.check = Mock(return_value={'status': 'PASS', 'manifest_sha256': 'c' * 64, 'verifier_sha256': 'd' * 64})

    def git_call(self, repo, *args):
        if args == ('rev-parse', 'HEAD'): return self.base.encode()
        if args == ('rev-parse', 'FETCH_HEAD'): return self.head.encode()
        return b''

    def run_probe(self):
        return probe.probe(Path('.'), self.env, self.get, self.git, self.check)

    def test_pass(self):
        out = self.run_probe()
        self.assertEqual(out['status'], 'PASS')
        self.assertFalse(out['credit_authorized'])
        self.assertEqual(out['head'], self.head)
        self.assertEqual(out['base'], self.base)
        self.assertEqual(out['scope'], 'AG02_HOSTED_PROBE_NOT_ADOPTABLE')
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

    def test_ready_or_closed(self):
        for key, value in (('draft', False), ('state', 'closed'), ('merged', True)):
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
