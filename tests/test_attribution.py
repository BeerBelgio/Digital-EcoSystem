import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_attribution as gate


class AttributionTests(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.repo = Path(td.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.write('README.md', 'base')
        self.write(gate.ROOT + '/pr-1.json', '{}')
        self.base = self.commit()
        self.write('README.md', 'candidate')
        self.doc = dict(schema=gate.SCHEMA, repository_id=gate.REPOSITORY_ID, pull_request=4,
                        mandate_ref='FIXTURE-001', executor_role='OWNER_DELEGATED', executors=['Echo'],
                        collaboration='NONE_DECLARED', acceptance='OWNER_AUTHENTICATED_MERGE', scope='EXACT_PR_HEAD')
        self.path = gate.ROOT + '/pr-4.json'

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], stderr=subprocess.DEVNULL).decode().strip()

    def write(self, path, text):
        p = self.repo / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding='utf-8')

    def commit(self, message='fixture'):
        self.git('add', '-A')
        self.git('commit', '-qm', message)
        return self.git('rev-parse', 'HEAD')

    def verify(self, head=None, **kw):
        args = dict(repo=self.repo, base=self.base, head=head or self.commit(), number=4,
                    repository_id=gate.REPOSITORY_ID, head_repository_id=gate.REPOSITORY_ID, actor_id=gate.OWNER_ID)
        args.update(kw)
        return gate.check(**args)

    def manifest(self, **kw):
        self.doc.update(kw)
        self.write(self.path, json.dumps(self.doc))

    def test_valid(self):
        self.manifest()
        out = self.verify()
        self.assertEqual(out['status'], 'PASS')
        self.assertFalse(out['credit_authorized'])
        self.assertFalse(out['metadata_authenticated'])
        self.assertEqual(out['manifest_sha256'], hashlib.sha256((self.repo / self.path).read_bytes()).hexdigest())

    def test_owner(self):
        self.manifest(executor_role='OWNER', executors=['BeerBelgio'])
        self.assertEqual(self.verify()['status'], 'PASS')

    def test_codex(self):
        self.manifest(executors=['Codex'])
        self.assertEqual(self.verify()['status'], 'PASS')

    def test_internal(self):
        self.manifest(executors=['Codex', 'Echo'], collaboration='INTERNAL')
        self.assertEqual(self.verify()['status'], 'PASS')

    def test_noncanonical(self):
        self.manifest(executors=['Echo', 'Codex'], collaboration='INTERNAL')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_mixed(self):
        self.manifest(executors=['BeerBelgio', 'Echo'], collaboration='INTERNAL')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_initial_draft(self):
        self.assertEqual(self.verify(initial_draft=True)['status'], 'INTAKE')

    def test_missing(self):
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_wrong_number(self):
        self.manifest(pull_request=5)
        self.assertEqual(self.verify(initial_draft=True)['status'], 'FAIL')

    def test_wrong_repo(self):
        self.manifest(repository_id=1420481523)
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_wrong_context_repo(self):
        self.manifest()
        self.assertEqual(self.verify(repository_id=1420481523)['status'], 'FAIL')

    def test_fork(self):
        self.manifest()
        self.assertEqual(self.verify(head_repository_id=123)['status'], 'REVIEW')

    def test_actor(self):
        self.manifest()
        self.assertEqual(self.verify(actor_id=123)['status'], 'REVIEW')

    def test_coauthor(self):
        self.manifest()
        head = self.commit('fixture\n\nCo-authored-by: Other <other@example.invalid>')
        self.assertEqual(self.verify(head)['status'], 'REVIEW')

    def test_old_manifest_change(self):
        self.manifest()
        self.write(gate.ROOT + '/pr-1.json', '{"changed":true}')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_extra_manifest(self):
        self.manifest()
        self.write(gate.ROOT + '/pr-5.json', '{}')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_symlink(self):
        p = self.repo / self.path
        p.symlink_to('../../README.md')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_duplicate_key(self):
        self.write(self.path, json.dumps(self.doc)[:-1] + ', "schema":"DES_ATTRIBUTION_V1"}')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_extra_field(self):
        self.manifest(prompt='not allowed')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_invalid_ref(self):
        self.manifest(mandate_ref='path/secret')
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_size(self):
        self.write(self.path, ' ' * (gate.MAX_BYTES + 1))
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_abbreviated_head(self):
        self.manifest()
        self.assertEqual(self.verify(self.commit()[:7])['status'], 'FAIL')

    def test_head_binding(self):
        self.manifest()
        first = self.verify()
        self.write('README.md', 'changed again')
        second = self.verify()
        self.assertEqual(second['status'], 'PASS')
        self.assertNotEqual(first['head'], second['head'])
        self.assertEqual(first['manifest_sha256'], second['manifest_sha256'])

    def test_base_binding(self):
        self.manifest()
        first = self.verify()
        self.assertEqual(self.verify(first['head'], base=first['head'])['status'], 'FAIL')

    def test_existing_numbered_manifest(self):
        self.manifest()
        self.base = self.commit()
        self.write('README.md', 'new candidate')
        self.assertEqual(self.verify(initial_draft=True)['status'], 'FAIL')

    def test_historical_manifest_deleted(self):
        self.manifest()
        (self.repo / gate.ROOT / 'pr-1.json').unlink()
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_executable_manifest(self):
        self.manifest()
        (self.repo / self.path).chmod(0o755)
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_boolean_id(self):
        self.manifest(repository_id=True)
        self.assertEqual(self.verify()['status'], 'FAIL')

    def test_candidate_code_not_executed(self):
        self.manifest()
        self.write('scripts/check_attribution.py', 'raise RuntimeError("candidate executed")')
        self.assertEqual(self.verify()['status'], 'PASS')

    def test_divergent_base(self):
        self.manifest()
        head = self.commit()
        self.git('checkout', '--detach', self.base)
        self.write('README.md', 'other base')
        base = self.commit()
        self.assertEqual(self.verify(head, base=base)['status'], 'FAIL')


if __name__ == '__main__':
    unittest.main()
