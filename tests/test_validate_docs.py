import importlib.util
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location('validate_docs',Path(__file__).resolve().parents[1]/'scripts/validate_docs.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

class DocumentValidationTests(unittest.TestCase):
    def setUp(self):
        td=tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup); self.root=Path(td.name)/'DES'; self.root.mkdir()
        for d in mod.ALLOWED_DIRS: (self.root/d).mkdir()
        for name in mod.REQUIRED_ROOT: (self.root/name).write_text('# Fixture\n')
    def write(self,path,txt): (self.root/path).write_text(txt)
    def errs(self): return mod.check(self.root)[0]
    def test_valid(self): self.write('README.md','[note](SYSTEM/note.md)'); self.write('SYSTEM/note.md','# Note'); self.assertEqual(self.errs(),[])
    def test_missing_root(self): (self.root/'NOTICE.md').unlink(); self.assertTrue(self.errs())
    def test_missing_dir(self): (self.root/'SYSTEM').rmdir(); self.assertTrue(self.errs())
    def test_missing_link(self): self.write('README.md','[missing](SYSTEM/no.md)'); self.assertTrue(self.errs())
    def test_outside_root(self): self.write('README.md','[private](../PRIVATE.md)'); self.assertTrue(self.errs())
    def test_encoded_traversal(self): self.write('README.md','[private](%2e%2e/PRIVATE.md)'); self.assertTrue(self.errs())
    def test_symlink(self): (self.root/'SYSTEM'/'link.md').symlink_to(self.root/'README.md'); self.assertTrue(self.errs())
    def test_symlink_dir(self): (self.root/'SYSTEM'/'link').symlink_to(self.root/'PROJECTS',target_is_directory=True); self.assertTrue(self.errs())
    def test_unexpected_tree(self): (self.root/'DESp').mkdir(); self.assertTrue(self.errs())
    def test_binary(self): (self.root/'FOUNDATION'/'secret.zip').write_bytes(b'zip'); self.assertTrue(self.errs())
    def test_token_pattern(self): self.write('README.md','ghp_'+'a'*36); self.assertTrue(self.errs())
    def test_external_and_anchor(self): self.write('README.md','[ext](https://example.com) [same](#anchor)'); self.assertFalse(self.errs())
    def test_fenced_example(self): self.write('README.md','```md\n[x](missing.md)\n```\n'); self.assertFalse(self.errs())
    def test_git_metadata(self): (self.root/'.git').mkdir(); self.assertFalse(self.errs())

    def ci_dir(self):
        d = self.root / '.github' / 'workflows'
        d.mkdir(parents=True)
        return d
    def test_allowed_ci_draft_path(self):
        d = self.ci_dir(); (d / 'document-validation.yml').write_text('name: Validate\n')
        self.assertFalse(self.errs())
    def test_unknown_workflow(self):
        d = self.ci_dir(); (d / 'other.yml').write_text('name: Unexpected\n')
        self.assertTrue(self.errs())
    def test_unexpected_github_file(self):
        self.ci_dir(); self.write('.github/other.md','# Unexpected')
        self.assertTrue(self.errs())
    def test_unexpected_github_dir(self):
        (self.ci_dir() / 'extra').mkdir(); self.assertTrue(self.errs())
    def test_ci_symlink(self):
        d = self.ci_dir(); (d / 'document-validation.yml').symlink_to(self.root/'README.md')
        self.assertTrue(self.errs())
    def test_ci_parent_symlink(self):
        (self.root/'.github').symlink_to(self.root/'SYSTEM',target_is_directory=True)
        self.assertTrue(self.errs())
    def test_ci_token_pattern(self):
        d = self.ci_dir(); (d/'document-validation.yml').write_text('ghp_'+'a'*36)
        self.assertTrue(self.errs())

    def brand(self):
        p=self.root/'assets'/'brand'; p.mkdir(parents=True); return p
    def test_relocated_licensing(self):
        (self.root/'LICENSING').mkdir()
        self.write('LICENSING/README.md', '# Rights')
        self.assertFalse(self.errs())
    def test_unexpected_licensing_file(self):
        (self.root/'LICENSING').mkdir()
        self.write('LICENSING/README.md', '# Rights')
        self.write('LICENSING/extra.md', '# Unexpected')
        self.assertTrue(self.errs())
    def test_unexpected_licensing_subdirectory(self):
        (self.root/'LICENSING'/'extra').mkdir(parents=True)
        self.assertTrue(self.errs())
    def test_allowed_license(self):
        self.write('LICENSE.md','# draft'); self.write('LICENSE-MIT.txt','MIT'); self.assertFalse(self.errs())
    def test_allowed_brand(self):
        p=self.brand(); (p/'des-wordmark-light.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"><path d="M0 0" fill="#000000"/></svg>'); self.assertFalse(self.errs())
    def test_unknown_asset(self):
        p=self.brand(); (p/'other.svg').write_text('<svg/>'); self.assertTrue(self.errs())
    def test_svg_script(self):
        p=self.brand(); (p/'des-wordmark-light.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><script>foo</script></svg>'); self.assertTrue(self.errs())
    def test_svg_external(self):
        p=self.brand(); (p/'des-wordmark-light.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><path d="M0 0" fill="url(https://example.com/x)"/></svg>'); self.assertTrue(self.errs())
    def test_svg_metadata(self):
        p=self.brand(); (p/'des-wordmark-light.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><metadata>secret</metadata></svg>'); self.assertTrue(self.errs())
    def test_svg_event(self):
        p=self.brand(); (p/'des-wordmark-light.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" onload="foo"/>'); self.assertTrue(self.errs())
    def test_missing_html_image(self):
        self.write('README.md','<img src="./assets/brand/des-wordmark-light.svg">'); self.assertTrue(self.errs())

    def test_svg_stylesheet_processing_instruction(self):
        p=self.brand(); (p/'des-wordmark-light.svg').write_text('<?xml-stylesheet href="https://example.com/style.css"?><svg xmlns="http://www.w3.org/2000/svg"/>'); self.assertTrue(self.errs())

    def mandate_dir(self):
        p = self.root / 'SYSTEM' / 'ATTRIBUTION' / 'mandates'
        p.mkdir(parents=True)
        return p
    def test_numbered_manifest_path(self):
        (self.mandate_dir() / 'pr-4.json').write_text('{}')
        self.assertFalse(self.errs())
    def test_other_json(self):
        self.write('SYSTEM/other.json', '{}'); self.assertTrue(self.errs())
    def test_wrong_manifest_path(self):
        (self.mandate_dir() / 'pr-04.json').write_text('{}')
        self.assertTrue(self.errs())
    def test_mandate_subdirectory(self):
        (self.mandate_dir() / 'other').mkdir(); self.assertTrue(self.errs())
    def test_mandate_markdown(self):
        (self.mandate_dir() / 'note.md').write_text('# Unexpected')
        self.assertTrue(self.errs())

    def test_allowed_attribution_probe_path(self):
        (self.ci_dir() / 'attribution-probe.yml').write_text('name: Probe\n')
        self.assertFalse(self.errs())

    def mc01_dir(self):
        p = self.root / 'SYSTEM' / 'ATTRIBUTION' / 'MC01' / 'v1'
        p.mkdir(parents=True)
        return p
    def test_allowed_mc01_workflow(self):
        (self.ci_dir() / 'mc01-attribution-v1.yml').write_text('name: MC01\n')
        self.assertFalse(self.errs())
    def test_allowed_mc01_milestone_receipt_paths(self):
        d = self.ci_dir()
        for name in ('mc01-controlled-receipt-v1.yml', 'mc01-controlled-receipt.yml'):
            (d / name).write_text('name: Receipt\n')
        self.assertFalse(self.errs())
        (d / 'mc01-controlled-receipt-v2.yml').write_text('name: Unexpected\n')
        self.assertTrue(self.errs())
    def test_allowed_mc01_exact_verifier(self):
        (self.mc01_dir() / 'mc01_probe.py').write_text('# candidate\n')
        self.assertFalse(self.errs())
    def test_mc01_other_python_rejected(self):
        (self.mc01_dir() / 'other.py').write_text('# unexpected\n')
        self.assertTrue(self.errs())
    def test_mc01_verifier_symlink_rejected(self):
        (self.mc01_dir() / 'mc01_probe.py').symlink_to(self.root/'README.md')
        self.assertTrue(self.errs())
    def test_mc01_verifier_token_rejected(self):
        (self.mc01_dir() / 'mc01_probe.py').write_text('ghp_'+'a'*36)
        self.assertTrue(self.errs())
    def test_mc01_unknown_workflow_rejected(self):
        (self.ci_dir() / 'mc01-attribution-v2.yml').write_text('name: Unexpected\n')
        self.assertTrue(self.errs())

    def frontier(self, **overrides):
        import json
        d = dict(challenge='a'*64, repository='1478953693',
                 schema='mc01-commits-frontier-marker/1',
                 scope='TRANSITION_ONLY_NO_CREDIT', seal_sha256='b'*64)
        d.update(overrides)
        p = self.mc01_dir().parent / 'commits-frontier.json'
        p.write_bytes((json.dumps(d, sort_keys=True, separators=(',', ':')) + '\n').encode())
        return p
    def test_allowed_canonical_frontier(self):
        self.frontier()
        self.assertFalse(self.errs())
    def test_frontier_private_field_rejected(self):
        self.frontier(archive_sha256='c'*64)
        self.assertTrue(self.errs())
    def test_frontier_wrong_scope_rejected(self):
        self.frontier(scope='LIVE')
        self.assertTrue(self.errs())
    def test_frontier_wrong_repository_rejected(self):
        self.frontier(repository='1')
        self.assertTrue(self.errs())
    def test_frontier_invalid_digest_rejected(self):
        self.frontier(challenge='x'*64)
        self.assertTrue(self.errs())
    def test_frontier_noncanonical_rejected(self):
        p = self.frontier()
        p.write_bytes(p.read_bytes() + b'\n')
        self.assertTrue(self.errs())
    def test_other_mc01_json_rejected(self):
        (self.mc01_dir().parent / 'private-seal.json').write_text('{}')
        self.assertTrue(self.errs())
