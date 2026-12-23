"""Exercise workflow shell with synthetic GitHub event files, without an App."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / '.github/workflows/recovery-source.yml'
SOURCE = '1383674086'
SHA = 'a' * 40


def step_script(name):
    for step in re.split(r'^      - ', WORKFLOW.read_text(), flags=re.MULTILINE):
        if step.startswith(f'name: {name}\n'):
            run = re.search(r'^        run: \|\n((?:          [^\n]*\n)+)', step, re.MULTILINE)
            if run:
                return textwrap.dedent(run[1])
            break
    raise AssertionError(f'Workflow shell step not found: {name}')


class Source(unittest.TestCase):
    def exercise(self, name, event, script, source=SOURCE):
        with tempfile.TemporaryDirectory() as path:
            work = Path(path)
            event_file = work / 'event.json'
            event_file.write_text(json.dumps(event))
            build = subprocess.run(
                ['bash', '-c', script], check=True, capture_output=True, text=True,
                env=dict(os.environ, GITHUB_EVENT_NAME=name, GITHUB_REPOSITORY_ID=source,
                         GITHUB_SHA=SHA, GITHUB_RUN_ID='993', GITHUB_EVENT_PATH=str(event_file),
                         SOURCE_PAGES='177', RUNNER_TEMP=path, GITHUB_OUTPUT=str(work / 'out')))
            notice_file = work / 'recovery-notice.json'
            return build.stdout, json.loads(notice_file.read_text()) if (
                notice_file.exists() and notice_file.stat().st_size) else None

    def test_des_caller_push_only(self):
        caller = (ROOT / '.github/workflows/recovery-notification.yml').read_text()
        trigger = caller.split('\non:\n', 1)[1].split('\npermissions:', 1)[0]
        self.assertEqual(trigger, '  push:\n    branches: [main]')
        self.assertIn("github.event_name == 'push' && github.ref == 'refs/heads/main'", caller)
        self.assertIn("github.repository_id == '1478953693' && vars.RECOVERY_SOURCE_ENABLED == 'yes'", caller)
        self.assertIn('permissions: {}', caller)
        self.assertIn('uses: ./.github/workflows/recovery-source.yml', caller)
        self.assertIn('RECOVERY_INTAKE_PRIVATE_KEY: ${{ secrets.RECOVERY_INTAKE_PRIVATE_KEY }}', caller)

    def test_des_push_locator(self):
        notify = step_script('Reduce the original event to a typed locator')
        des = '1478953693'
        event = dict(repository={'id': int(des)}, ref='refs/heads/main',
                     deleted=False, forced=False, after=SHA)
        self.assertEqual(self.exercise('push', event, notify, des)[1],
                         dict(ref='main', inputs=dict(source=des, kind='commit', native=SHA)))
        for change in (dict(ref='refs/heads/topic'), dict(deleted=True),
                       dict(forced=True), dict(repository={'id': int(SOURCE)}),
                       dict(after='not-a-sha')):
            with self.subTest(change=change):
                self.assertIsNone(self.exercise('push', dict(event, **change), notify, des)[1])

    def test_reusable_pr_close_route_preserved(self):
        notify = step_script('Reduce the original event to a typed locator')
        for source, kind in (('1478953693', 'pr'), (SOURCE, 'collaboration')):
            event = dict(repository={'id': int(source)}, action='closed',
                         pull_request=dict(id=19, merged=True, base={'ref': 'main'}))
            self.assertEqual(self.exercise('pull_request_target', event, notify, source)[1],
                             dict(ref='main', inputs=dict(source=source, kind=kind, native='19')))

    def test_release_evidence_precedes_notification(self):
        proof_script = step_script('Record minimal public native evidence before dispatch')
        notification_script = step_script('Reduce the original event to a typed locator')
        release = dict(repository={'id':int(SOURCE)}, action='published', sender={'id':21},
                       release=dict(id=19, tag_name='2.3', published_at='2026-12-10T00:00:00Z',
                                    draft=False, prerelease=False, body='private fixture body'))
        proof, _ = self.exercise('release', release, proof_script)
        self.assertEqual(json.loads(proof.removeprefix('DES_RECOVERY_RELEASE ')),
                         dict(repository=SOURCE, actor=21, release=19, tag='2.3',
                              target=SHA, at='2026-12-10T00:00:00Z', run=993))
        _, notice = self.exercise('release', release, notification_script)
        self.assertEqual(notice, dict(ref='main', inputs=dict(source=SOURCE, kind='release', native='19')))
        self.assertNotIn('private fixture body', proof)

    def test_reject_force_and_wrong_repository(self):
        notify = step_script('Reduce the original event to a typed locator')
        push = dict(repository={'id':int(SOURCE)}, ref='refs/heads/main',
                    deleted=False, forced=True, after=SHA)
        self.assertIsNone(self.exercise('push', push, notify)[1])
        self.assertIsNone(self.exercise('push', dict(push, repository={'id':999}, forced=False), notify)[1])
        self.assertEqual(self.exercise('push', dict(push, forced=False), notify)[1]['inputs'],
                         dict(source=SOURCE, kind='commit', native=SHA))

    def test_pages_uses_only_registered_workflow(self):
        notify = step_script('Reduce the original event to a typed locator')
        event = dict(repository={'id':int(SOURCE)}, action='completed',
                     workflow_run=dict(id=88, workflow_id=99, conclusion='success', head_branch='main',
                                       head_repository={'id':int(SOURCE)}))
        self.assertIsNone(self.exercise('workflow_run', event, notify)[1])
        event['workflow_run']['workflow_id'] = 177
        self.assertEqual(self.exercise('workflow_run', event, notify)[1]['inputs'],
                         dict(source=SOURCE, kind='run', native='88'))

    def test_intake_secret_guard(self):
        guard = step_script('Require Intake environment secret before token mint')
        for value in (None, '', ' \t', 'synthetic-intake-key'):
            with self.subTest(secret_available=bool(value and value.strip())):
                env = dict(os.environ)
                env.pop('INTAKE_PRIVATE_KEY', None)
                if value is not None:
                    env['INTAKE_PRIVATE_KEY'] = value
                result = subprocess.run(['bash', '-c', guard], capture_output=True,
                                        text=True, env=env)
                available = bool(value and value.strip())
                self.assertEqual(result.returncode, 0 if available else 1)
                self.assertEqual(result.stdout, '' if available else
                                 '::error::Intake environment secret unavailable\n')
                self.assertEqual(result.stderr, '')
