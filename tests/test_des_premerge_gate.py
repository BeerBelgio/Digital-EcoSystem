import importlib.util
import os
import pathlib
import json
import re
import types
import unittest
from copy import deepcopy
from datetime import datetime,timezone,timedelta
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('gate',pathlib.Path(__file__).resolve().parents[1]/'scripts/des_premerge_gate.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
B='a'*40;H='b'*40;M='c'*40;N=59
NOW=datetime(2026,12,24,12,0,tzinfo=timezone.utc)
START='2026-12-24T11:00:00Z';END='2026-12-24T11:01:00Z'
class Fixture(unittest.TestCase):
    def setUp(self):
        self.p=dict(id=999,number=N,state='open',draft=False,merged=False,user={'id':g.OWNER},base={'ref':'main','sha':B,'repo':{'id':g.RID}},head={'sha':H,'repo':{'id':g.RID}},changed_files=2,commits=1)
        self.files=[dict(filename=g.MANDATES+f'pr-{N}.json',status='added'),dict(filename='README.md',status='modified')]
        self.commit=dict(files=deepcopy(self.files),sha=H,parents=[{'sha':B}],
                         author={'id':g.OWNER,'login':g.OWNER_LOGIN,'type':'User'},
                         committer={'id':g.OWNER,'login':g.OWNER_LOGIN,'type':'User'},
                         commit={'author':{'name':'BeerBelgio','email':g.OWNER_EMAIL},
                                 'committer':{'name':'BeerBelgio','email':g.OWNER_EMAIL},
                                 'verification':{'verified':False,'reason':'unsigned','signature':None},
                                 'message':'update'})
        self.data={x:x.encode() for x in g.PINS};self.pins={k:g.sha(v) for k,v in self.data.items()};self.patch=patch.object(g,'PINS',self.pins);self.patch.start();self.addCleanup(self.patch.stop)
        self.manifest=b'{"schema":"fixture"}'
        self.probe=dict(id=1,path=g.PROBE,event='pull_request_target',head_sha=H,status='completed',conclusion='success',run_attempt=1,repository={'id':g.RID},workflow_id=436849470,actor={'id':g.OWNER},triggering_actor={'id':g.OWNER},run_started_at=START)
        self.ci=dict(self.probe,id=2,path=g.CI,event='pull_request',workflow_id=g.CI_ID)
        self.jobs={1:dict(id=11,name='probe',conclusion='success',run_id=1,head_sha=H,started_at=START,completed_at=END),2:dict(id=12,name='validate',conclusion='success',run_id=2,head_sha=H,started_at=START,completed_at=END)}
        self.rec={'scope':'AG03_PREMERGE_EVIDENCE_V1','status':'PASS','policy':'DES_ATTRIBUTION_1_0','policy_sha256':self.pins['SYSTEM/ATTRIBUTION/POLICY.md'],'event':self.probe['event'],'workflow_sha256':self.pins[g.PROBE],'repository_id':g.RID,'pull_request':N,'base':B,'head':H,'workflow_sha':B,'schema':'DES_ATTRIBUTION_V1','actor_id':g.OWNER,'run_id':1,'run_attempt':1,'manifest_sha256':g.sha(self.manifest),'verifier_sha256':self.pins['scripts/check_attribution.py'],'probe_sha256':self.pins['scripts/probe_attribution.py'],'credit_authorized':False}
        self.bad_blob=None;self.head_reads=0;self.moved=False;self.duplicate=False;self.more=False;self.doc_base=B;self.no_checkout=False
    def get(self,path,raw=False):
        x=path.removeprefix(g.R); route=x.split('?')[0]
        if route=='/pulls/'+str(N):return deepcopy(self.p)
        if route=='/pulls':return [deepcopy(self.p)]+([dict(self.p,id=1000,number=N+1)] if self.more else [])
        if route=='/git/commits/'+M:return {'sha':M,'parents':[{'sha':self.doc_base},{'sha':H}]}
        if route=='/git/ref/heads/main':
            self.head_reads+=1;return {'object':{'sha':'c'*40 if self.moved and self.head_reads>1 else B}}
        if route.endswith('/files'):return deepcopy(self.files)
        if route.endswith('/commits'):return [deepcopy(self.commit)]
        if route=='/commits/'+H:return deepcopy(self.commit)
        if route.startswith('/contents/'):
            name=route.removeprefix('/contents/')
            return b'bad' if self.bad_blob==name else self.manifest if name.startswith(g.MANDATES) else self.data[name]
        if route=='/actions/runs':
            vals=[self.probe,self.ci] if 'head_sha='+H in x else []
            return dict(total_count=len(vals),workflow_runs=deepcopy(vals))
        if route.endswith('/attempts/1/jobs'):
            j=self.jobs[int(route.split('/')[3])];return dict(total_count=1,jobs=[deepcopy(j)])
        if route=='/actions/runs/1':return deepcopy(self.probe)
        if route=='/actions/runs/2':return deepcopy(self.ci)
        raise AssertionError(path)
    def log(self,job):
        if job==12:return b'' if self.no_checkout else ('git fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +'+M+':refs/remotes/pull/'+str(N)+'/merge\n').encode()
        r=b'prefix AG03_PREMERGE_RECEIPT '+json.dumps(self.rec).encode()+b'\n'
        return r+r if self.duplicate else r
    def runcheck(self):return g.validate(N,self.get,self.log,NOW)
    def reject(self):
        with self.assertRaises((g.Hold,KeyError)):self.runcheck()
    def test_pass(self):self.assertEqual(self.runcheck()['ag03_job'],11)
    def test_base_head_drift(self):self.moved=True;self.reject()
    def test_wrong_owner(self):self.p['user']['id']=12;self.reject()
    def test_draft(self):self.p['draft']=True;self.reject()
    def test_changed_producer(self):self.files[1]['filename']=g.PROBE;self.reject()
    def test_changed_bytes(self):self.bad_blob=g.PROBE;self.reject()
    def test_wrong_commit_identity(self):self.commit['committer']['id']=12;self.reject()
    def test_skipped(self):self.probe['conclusion']='skipped';self.reject()
    def test_rerun(self):self.probe['run_attempt']=2;self.reject()
    def test_bad_receipt(self):self.rec['base']='c'*40;self.reject()
    def test_duplicate_receipt(self):self.duplicate=True;self.reject()
    def test_document_ci_failure(self):self.ci['conclusion']='failure';self.reject()
    def test_historical_manifest(self):self.files[1]['filename']=g.MANDATES+'pr-1.json';self.reject()
    def test_docs_on_stale_base(self):self.doc_base='d'*40;self.reject()
    def test_docs_missing_checkout(self):self.no_checkout=True;self.reject()
    def test_docs_wrong_workflow(self):self.ci['workflow_id']=123;self.reject()
    def test_missing_manifest(self):self.files[0]['filename']='CHANGELOG.md';self.reject()
    def test_old_manifest_rename(self):self.files[1].update(previous_filename=g.MANDATES+'pr-1.json',status='renamed');self.reject()
    def test_changed_gate(self):self.files[1]['filename']='scripts/des_premerge_gate.py';self.reject()
    def test_intermediate_protected_change(self):
        self.commit['files'][1]['filename']='scripts/des_premerge_gate.py';self.reject()
    def test_pr63_seven_identical_licenses_pass(self):
        licenses=['SKILLS/CORE/continuous-learning-v2/LICENSE.md',
                  'SKILLS/CORE/unified-memory/LICENSE.md',
                  'SKILLS/DEVELOPMENT/ai-regression-testing/LICENSE.md',
                  'SKILLS/DEVELOPMENT/verification-loop/LICENSE.md',
                  'SKILLS/OPERATIONS/agent-security-hardening/LICENSE.md',
                  'SKILLS/OPERATIONS/mcp-dependency-review/LICENSE.md',
                  'SKILLS/OPERATIONS/web-perimeter-owasp-2025-audit/LICENSE.md']
        blob='b832b6f642312312367c07688dc7426db40a82ed'
        self.files=[dict(filename=g.MANDATES+f'pr-{N}.json',status='added')]
        self.files+=[dict(filename=x,status='added',sha=blob) for x in licenses]
        self.p['changed_files']=len(self.files);self.commit['files']=deepcopy(self.files)
        self.assertEqual(self.runcheck()['ag03_job'],11)
    def test_distinct_files_same_sha_pass(self):
        self.files=[dict(filename=g.MANDATES+f'pr-{N}.json',status='added',sha='1'*40),
                    dict(filename='docs/a.md',status='added',sha='2'*40),
                    dict(filename='docs/b.md',status='added',sha='2'*40)]
        self.p['changed_files']=3;self.commit['files']=deepcopy(self.files)
        self.assertEqual(self.runcheck()['ag03_job'],11)
    def test_effective_duplicate_file_rejected(self):
        self.files=[dict(filename=g.MANDATES+f'pr-{N}.json',status='added',sha='1'*40),
                    dict(filename='docs/a.md',status='added',sha='2'*40),
                    dict(filename='docs/a.md',status='added',sha='3'*40)]
        self.p['changed_files']=3;self.commit['files']=deepcopy(self.files)
        with self.assertRaisesRegex(g.Hold,'duplicato'):self.runcheck()
    def test_incomplete_file_inventory_rejected(self):
        self.p['changed_files']=3
        with self.assertRaisesRegex(g.Hold,'incompleto'):self.runcheck()
    def test_protected_rename_rejected(self):
        self.files[1].update(filename='docs/note.md',previous_filename='scripts/des_premerge_gate.py',status='renamed')
        with self.assertRaises(g.Hold):self.runcheck()
    def test_protected_boundaries_preserved(self):
        for path in ('.github/workflows/x.yml','scripts/x.py','tests/x.py','SYSTEM/ATTRIBUTION/POLICY.md'):
            with self.subTest(path=path):
                self.files[1]['filename']=path
                with self.assertRaises(g.Hold):self.runcheck()
                self.files[1]['filename']='README.md'
    def test_status_success(self):
        writes=[];self.assertEqual(g.evaluate(self.get,self.log,lambda *a:writes.append(a),NOW,B),0)
        self.assertEqual([x[1] for x in writes],['pending','success'])
    def test_status_failure(self):
        writes=[];self.probe['conclusion']='skipped'
        self.assertEqual(g.evaluate(self.get,self.log,lambda *a:writes.append(a),NOW,B),1)
        self.assertEqual([x[1] for x in writes],['pending','failure'])

    def _recent_probe_active(self):
        self.p['updated_at'] = '2026-12-24T11:59:00Z'
        self.probe.update(status='in_progress', conclusion=None,
                          run_started_at='2026-12-24T11:59:00Z')
        self.jobs[1].update(started_at='2026-12-24T11:59:05Z', completed_at='2026-12-24T11:59:15Z')

    def _recent_ci_active(self):
        self.p['updated_at'] = '2026-12-24T11:59:00Z'
        self.ci.update(status='in_progress', conclusion=None,
                       run_started_at='2026-12-24T11:59:00Z')
        self.jobs[2].update(started_at='2026-12-24T11:59:05Z', completed_at='2026-12-24T11:59:15Z')

    def _complete_probe(self):
        self.probe.update(status='completed', conclusion='success',
                          run_started_at='2026-12-24T11:59:00Z')
        self.jobs[1].update(started_at='2026-12-24T11:59:05Z', completed_at='2026-12-24T11:59:15Z')

    def _complete_ci(self):
        self.ci.update(status='completed', conclusion='success',
                       run_started_at='2026-12-24T11:59:00Z')
        self.jobs[2].update(started_at='2026-12-24T11:59:05Z', completed_at='2026-12-24T11:59:15Z')

    def test_ci_complete_probe_in_progress_is_pending_not_failure(self):
        self._recent_probe_active()
        with self.assertRaises(g.Pending):
            self.runcheck()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 0)
        self.assertEqual([x[1] for x in writes], ['pending'])
        self.assertEqual([x[2] for x in writes], ['Checking original DES evidence'])

    def test_probe_complete_ci_in_progress_is_pending_not_failure(self):
        self._recent_ci_active()
        with self.assertRaises(g.Pending):
            self.runcheck()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 0)
        self.assertEqual([x[1] for x in writes], ['pending'])

    def test_ci_completes_before_ag03_then_gate_passes(self):
        self._recent_probe_active()
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: None, NOW, B), 0)
        self._complete_probe()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 0)
        self.assertEqual([x[1] for x in writes], ['pending', 'success'])

    def test_ag03_completes_before_ci_then_gate_passes(self):
        self._recent_ci_active()
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: None, NOW, B), 0)
        self._complete_probe()
        self._complete_ci()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 0)
        self.assertEqual([x[1] for x in writes], ['pending', 'success'])

    def test_failed_evidence_remains_blocking_failure(self):
        self.probe.update(conclusion='failure')
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 1)
        self.assertEqual([x[1] for x in writes], ['pending', 'failure'])

    def test_missing_evidence_within_grace_is_pending(self):
        self.probe['path'] = 'other.yml'
        self.p['updated_at'] = '2026-12-24T11:59:30Z'
        with self.assertRaises(g.Pending):
            self.runcheck()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 0)
        self.assertEqual([x[1] for x in writes], ['pending'])

    def test_missing_evidence_after_grace_is_failure(self):
        self.probe['path'] = 'other.yml'
        self.p['updated_at'] = '2026-12-24T11:50:00Z'
        with self.assertRaises(g.Hold):
            self.runcheck()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 1)
        self.assertEqual([x[1] for x in writes], ['pending', 'failure'])

    def test_in_progress_evidence_timeout_is_failure(self):
        self.p['updated_at'] = '2026-12-24T11:59:00Z'
        self.probe.update(status='in_progress', conclusion=None,
                          run_started_at='2026-12-24T11:45:00Z')
        with self.assertRaises(g.Hold):
            self.runcheck()
        writes = []
        self.assertEqual(g.evaluate(self.get, self.log, lambda *a: writes.append(a), NOW, B), 1)
        self.assertEqual([x[1] for x in writes], ['pending', 'failure'])

    def test_reused_receipt_on_different_head_or_manifest_rejected(self):
        for field, value in (('head', 'd' * 40), ('manifest_sha256', '0' * 64)):
            with self.subTest(field=field):
                saved = deepcopy(self.rec)
                self.rec[field] = value
                with self.assertRaises(g.Hold):
                    self.runcheck()
                self.rec = saved

    def test_bounded_recovery_polls_pending_until_success(self):
        self._recent_probe_active()
        calls = {'evals': 0}
        def toggling_get(path, raw=False):
            route = path.removeprefix(g.R).split('?')[0]
            if route == '/pulls':
                calls['evals'] += 1
                if calls['evals'] == 2:
                    self._complete_probe()
            return self.get(path, raw)
        writes = []
        rc = g.evaluate_with_recovery(
            toggling_get, self.log, lambda *a: writes.append(a), B,
            lambda: NOW, lambda: 0.0, lambda _: None, 10, 1)
        self.assertEqual(rc, 0)
        self.assertEqual(writes[-1][1], 'success')
        self.assertEqual([x[1] for x in writes].count('failure'), 0)

    def test_recovery_without_workflow_run_applies_active_timeout(self):
        self.p['updated_at'] = '2026-12-24T11:59:00Z'
        started = (NOW - timedelta(seconds=590)).strftime('%Y-%m-%dT%H:%M:%SZ')
        self.probe.update(status='in_progress', conclusion=None, run_started_at=started)
        clock = {'t': 0.0}
        writes = []
        rc = g.evaluate_with_recovery(
            self.get, self.log, lambda *a: writes.append(a), B,
            lambda: NOW + timedelta(seconds=clock['t']),
            lambda: clock['t'],
            lambda seconds: clock.__setitem__('t', clock['t'] + seconds),
            60, 10)
        self.assertEqual(rc, 1)
        self.assertEqual(writes[-1][1], 'failure')
        self.assertEqual([x[1] for x in writes].count('success'), 0)
        self.assertGreaterEqual(clock['t'], 10)

    def test_recovery_without_workflow_run_applies_missing_grace_timeout(self):
        self.probe['path'] = 'other.yml'
        self.p['updated_at'] = (NOW - timedelta(seconds=110)).strftime('%Y-%m-%dT%H:%M:%SZ')
        clock = {'t': 0.0}
        writes = []
        rc = g.evaluate_with_recovery(
            self.get, self.log, lambda *a: writes.append(a), B,
            lambda: NOW + timedelta(seconds=clock['t']),
            lambda: clock['t'],
            lambda seconds: clock.__setitem__('t', clock['t'] + seconds),
            60, 10)
        self.assertEqual(rc, 1)
        self.assertEqual(writes[-1][1], 'failure')
        self.assertEqual([x[1] for x in writes].count('success'), 0)

    def test_recovery_succeeds_without_workflow_run_event(self):
        self._recent_probe_active()
        calls = {'evals': 0}
        def toggling_get(path, raw=False):
            route = path.removeprefix(g.R).split('?')[0]
            if route == '/pulls':
                calls['evals'] += 1
                if calls['evals'] == 2:
                    self._complete_probe()
            return self.get(path, raw)
        writes = []
        clock = {'t': 0.0}
        rc = g.evaluate_with_recovery(
            toggling_get, self.log, lambda *a: writes.append(a), B,
            lambda: NOW, lambda: clock['t'],
            lambda seconds: clock.__setitem__('t', clock['t'] + seconds), 10, 5)
        self.assertEqual(rc, 0)
        self.assertEqual(writes[-1][1], 'success')
        self.assertNotIn('failure', [x[1] for x in writes])
        self.assertEqual(calls['evals'], 2)

    def test_scheduled_single_pass_is_bounded_without_polling(self):
        self._recent_probe_active()
        writes = []
        rc = g.evaluate_with_recovery(
            self.get, self.log, lambda *a: writes.append(a), B,
            lambda: NOW, lambda: 0.0,
            lambda _seconds: self.fail('scheduled pass must not poll or sleep'),
            wait_seconds=0, poll_seconds=10)
        self.assertEqual(rc, 0)
        self.assertEqual([x[1] for x in writes], ['pending'])

    def test_bounded_recovery_does_not_loop_forever_and_never_passes(self):
        self._recent_probe_active()
        clock = {'t': 0.0}
        def sleep_fn(_):
            clock['t'] += 1.0
        writes = []
        rc = g.evaluate_with_recovery(
            self.get, self.log, lambda *a: writes.append(a), B,
            lambda: NOW, lambda: clock['t'], sleep_fn, 2, 1)
        self.assertEqual(rc, 0)
        self.assertTrue(all(x[1] == 'pending' for x in writes))
        self.assertGreaterEqual(clock['t'], 2.0)
        self.assertLessEqual(clock['t'], 3.0)

class MultiPRTests(unittest.TestCase):
    def setUp(self):
        self.data={x:x.encode() for x in g.PINS}
        self.pins={k:g.sha(v) for k,v in self.data.items()}
        self.patch=patch.object(g,'PINS',self.pins);self.patch.start();self.addCleanup(self.patch.stop)
        self.manifest=b'{"schema":"multi"}'
        self.main='a'*40;self.prs=[];self.cfg={};self.commits={};self.runs={};self.run_by_id={}
        self.jobs={};self.job_kind={};self.merges={};self.writes=[]
    def add_pr(self,n,head,base=None,draft=False,probe_conclusion='success',external=False):
        base=base or self.main
        files=[dict(filename=g.MANDATES+f'pr-{n}.json',status='added'),dict(filename='README.md',status='modified')]
        commit=dict(files=deepcopy(files),sha=head,parents=[{'sha':base}],
                    author={'id':g.OWNER,'login':g.OWNER_LOGIN,'type':'User'},
                    committer={'id':g.OWNER,'login':g.OWNER_LOGIN,'type':'User'},
                    commit={'author':{'name':'BeerBelgio','email':g.OWNER_EMAIL},
                            'committer':{'name':'BeerBelgio','email':g.OWNER_EMAIL},
                            'verification':{'verified':False,'reason':'unsigned','signature':None},
                            'message':'update'})
        self.commits[head]=commit
        p=dict(id=999+n,number=n,state='open',draft=draft,merged=False,user={'id':g.OWNER},
               base={'ref':'main','sha':base,'repo':{'id':g.RID}},
               head={'sha':head,'repo':{'id':g.RID if not external else 999}},
               changed_files=2,commits=1)
        self.prs.append(p)
        merge=f'{3000+n:040x}';self.merges[merge]=(base,head)
        probe_id=1000+n;ci_id=2000+n
        probe=dict(id=probe_id,path=g.PROBE,event='pull_request_target',head_sha=head,status='completed',
                   conclusion=probe_conclusion,run_attempt=1,repository={'id':g.RID},workflow_id=436849470,
                   actor={'id':g.OWNER},triggering_actor={'id':g.OWNER},run_started_at=START)
        ci=dict(probe,id=ci_id,conclusion='success',path=g.CI,event='pull_request',workflow_id=g.CI_ID)
        pjob=4000+n;cjob=5000+n
        pj=dict(id=pjob,name='probe',conclusion='success',run_id=probe_id,head_sha=head,started_at=START,completed_at=END)
        cj=dict(id=cjob,name='validate',conclusion='success',run_id=ci_id,head_sha=head,started_at=START,completed_at=END)
        self.runs[head]=[probe,ci]
        for r in (probe,ci):self.run_by_id[r['id']]=r
        for j in (pj,cj):self.jobs[j['id']]=j
        self.job_kind[pjob]=('probe',n,probe_id,head,base,merge)
        self.job_kind[cjob]=('ci',n,ci_id,head,base,merge)
        self.cfg[n]=dict(base=base,head=head,draft=draft,files=files,merge=merge,probe=probe,ci=ci,pjob=pjob,cjob=cjob)
    def get(self,path,raw=False):
        x=path.removeprefix(g.R);route=x.split('?')[0]
        if route=='/git/ref/heads/main':return {'object':{'sha':self.main}}
        if route=='/pulls':
            return [dict(p,head=deepcopy(p['head']),base=deepcopy(p['base'])) for p in self.prs]
        m=re.fullmatch(r'/pulls/(\d+)',route)
        if m:
            n=int(m.group(1));p=next((p for p in self.prs if p['number']==n),None)
            if p:return deepcopy(p)
        m=re.fullmatch(r'/pulls/(\d+)/files',route)
        if m:return deepcopy(self.cfg[int(m.group(1))]['files'])
        m=re.fullmatch(r'/pulls/(\d+)/commits',route)
        if m:
            c=self.cfg[int(m.group(1))];return [deepcopy(self.commits[c['head']])]
        m=re.fullmatch(r'/commits/([a-f0-9]{40})',route)
        if m and m.group(1) in self.commits:return deepcopy(self.commits[m.group(1)])
        m=re.fullmatch(r'/git/commits/([a-f0-9]{40})',route)
        if m and m.group(1) in self.merges:
            base,head=self.merges[m.group(1)];return {'sha':m.group(1),'parents':[{'sha':base},{'sha':head}]}
        if route.startswith('/contents/'):
            name=route.removeprefix('/contents/')
            if name in self.data:return self.data[name]
            if name.startswith(g.MANDATES):return self.manifest
        if route=='/actions/runs':
            m=re.search(r'head_sha=([a-f0-9]{40})',x);vals=self.runs.get(m.group(1),[]) if m else []
            return dict(total_count=len(vals),workflow_runs=deepcopy(vals))
        m=re.fullmatch(r'/actions/runs/(\d+)',route)
        if m and int(m.group(1)) in self.run_by_id:return deepcopy(self.run_by_id[int(m.group(1))])
        m=re.fullmatch(r'/actions/runs/(\d+)/attempts/1/jobs',route)
        if m:
            rid=int(m.group(1));js=[j for j in self.jobs.values() if j['run_id']==rid]
            return dict(total_count=len(js),jobs=deepcopy(js))
        raise AssertionError(path)
    def log(self,job):
        kind,n,run_id,head,base,merge=self.job_kind[job]
        if kind=='ci':
            return ('git fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +'+merge+
                    ':refs/remotes/pull/'+str(n)+'/merge\n').encode()
        rec={'scope':'AG03_PREMERGE_EVIDENCE_V1','status':'PASS','policy':'DES_ATTRIBUTION_1_0',
             'policy_sha256':self.pins['SYSTEM/ATTRIBUTION/POLICY.md'],'event':'pull_request_target',
             'workflow_sha256':self.pins[g.PROBE],'repository_id':g.RID,'pull_request':n,'base':base,
             'head':head,'workflow_sha':base,'schema':'DES_ATTRIBUTION_V1','actor_id':g.OWNER,
             'run_id':run_id,'run_attempt':1,'manifest_sha256':g.sha(self.manifest),
             'verifier_sha256':self.pins['scripts/check_attribution.py'],
             'probe_sha256':self.pins['scripts/probe_attribution.py'],'credit_authorized':False}
        return b'prefix AG03_PREMERGE_RECEIPT '+json.dumps(rec).encode()+b'\n'
    def post(self,*args):self.writes.append(args)
    def states(self,head):return [x[1] for x in self.writes if x[0]==head]
    def descs(self,head):return [x[2] for x in self.writes if x[0]==head]
    def test_two_ready_prs_same_base_both_pass(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40)
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),0)
        self.assertEqual(self.states('1'*40),['pending','success'])
        self.assertEqual(self.states('2'*40),['pending','success'])
    def test_validate_with_another_open_pr(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40)
        self.assertEqual(g.validate(59,self.get,self.log,NOW)['pr'],59)
    def test_draft_present_does_not_block_ready(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40,draft=True)
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),0)
        self.assertEqual(self.states('1'*40),['pending','success'])
        self.assertEqual(self.states('2'*40),[])
    def test_invalid_ready_pr_does_not_block_valid(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40,probe_conclusion='failure')
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),1)
        self.assertEqual(self.states('1'*40),['pending','success'])
        self.assertEqual(self.states('2'*40),['pending','failure'])
    def test_main_advance_invalidates_same_base_statuses(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40)
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),0)
        self.main='d'*40;self.writes.clear()
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),1)
        self.assertEqual(self.states('1'*40),['failure'])
        self.assertEqual(self.states('2'*40),['failure'])
        self.assertEqual(self.descs('1'*40),['Stale base: re-align and re-qualify'])
    def test_second_same_base_requires_revalidation_after_main_advance(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40)
        self.main='d'*40
        with self.assertRaisesRegex(g.Hold,'main cambiato'):
            g.validate(60,self.get,self.log,NOW)
    def test_fresh_pr_passes_while_stale_pr_fails(self):
        self.main='d'*40
        self.add_pr(59,'1'*40,base='a'*40)
        self.add_pr(60,'2'*40,base='d'*40)
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),1)
        self.assertEqual(self.states('1'*40),['failure'])
        self.assertEqual(self.descs('1'*40),['Stale base: re-align and re-qualify'])
        self.assertEqual(self.states('2'*40),['pending','success'])
    def test_recovery_continues_pending_when_another_pr_holds(self):
        self.add_pr(59, '1' * 40)
        self.add_pr(60, '2' * 40, probe_conclusion='failure')
        self.add_pr(61, '3' * 40)
        c61 = self.cfg[61]
        c61['probe'].update(status='in_progress', conclusion=None,
                             run_started_at='2026-12-24T11:59:00Z')
        self.jobs[c61['pjob']].update(started_at='2026-12-24T11:59:05Z',
                                      completed_at='2026-12-24T11:59:15Z')
        evals = {'n': 0}
        orig_get = self.get
        def toggling_get(path, raw=False):
            route = path.removeprefix(g.R).split('?')[0]
            if route == '/pulls':
                evals['n'] += 1
                if evals['n'] >= 2:
                    c61['probe'].update(status='completed', conclusion='success')
            return orig_get(path, raw)
        clock = {'t': 0.0}
        rc = g.evaluate_with_recovery(
            toggling_get, self.log, self.post, self.main,
            lambda: NOW, lambda: clock['t'],
            lambda seconds: clock.__setitem__('t', clock['t'] + seconds),
            10, 5)
        self.assertEqual(rc, 1)
        self.assertEqual(self.states('1' * 40)[-1], 'success')
        self.assertEqual(self.states('2' * 40)[-1], 'failure')
        self.assertIn('pending', self.states('3' * 40))
        self.assertEqual(self.states('3' * 40)[-1], 'success')

    def test_coexistence_pass_hold_pending_recovers_pending_independently(self):
        self.add_pr(59, '1' * 40)
        self.add_pr(60, '2' * 40, probe_conclusion='failure')
        self.add_pr(61, '3' * 40)
        c61 = self.cfg[61]
        c61['probe'].update(status='in_progress', conclusion=None,
                            run_started_at='2026-12-24T11:59:00Z')
        self.jobs[c61['pjob']].update(started_at='2026-12-24T11:59:05Z',
                                      completed_at='2026-12-24T11:59:15Z')
        polls = {'n': 0}
        orig_get = self.get
        def toggling_get(path, raw=False):
            route = path.removeprefix(g.R).split('?')[0]
            if route == '/pulls':
                polls['n'] += 1
                if polls['n'] >= 2:
                    c61['probe'].update(status='completed', conclusion='success')
            return orig_get(path, raw)
        clock = {'t': 0.0}
        rc = g.evaluate_with_recovery(
            toggling_get, self.log, self.post, self.main,
            lambda: NOW, lambda: clock['t'],
            lambda seconds: clock.__setitem__('t', clock['t'] + seconds), 10, 5)
        self.assertEqual(rc, 1)
        self.assertEqual(self.states('1' * 40)[-1], 'success')
        self.assertEqual(self.states('2' * 40)[-1], 'failure')
        self.assertIn('pending', self.states('3' * 40))
        self.assertEqual(self.states('3' * 40)[-1], 'success')
        self.assertEqual(self.states('3' * 40).count('failure'), 0)

    def test_no_open_prs_is_idle(self):
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),0)
        self.assertEqual(self.writes,[])
    def test_external_pr_does_not_block_internal(self):
        self.add_pr(59,'1'*40);self.add_pr(60,'2'*40,external=True)
        self.assertEqual(g.evaluate(self.get,self.log,self.post,NOW,self.main),1)
        self.assertEqual(self.states('1'*40),['pending','success'])
        self.assertEqual(self.states('2'*40),[])
class PageTests(unittest.TestCase):
    def run_page(self,rows,key,field=None,maximum=500):
        pages=[rows[i:i+100] for i in range(0,len(rows),100)] or [[]]
        calls=[]
        def get(path):
            m=re.search(r'[?&]page=(\d+)',path)
            page=int(m.group(1));calls.append(page)
            part=pages[page-1] if page<=len(pages) else []
            if field:return {'total_count':len(rows),field:deepcopy(part)}
            return deepcopy(part)
        return g.page(get,'/test?x=1',field=field,maximum=maximum,key=key),calls
    def test_distinct_files_identical_sha_allowed(self):
        blob='b832b6f642312312367c07688dc7426db40a82ed'
        rows=[{'filename':f'SKILLS/AREA-{i}/LICENSE.md','sha':blob} for i in range(7)]
        values,calls=self.run_page(rows,'filename')
        self.assertEqual(len(values),7);self.assertEqual(calls,[1])
    def test_effective_duplicate_file_rejected(self):
        rows=[{'filename':'duplicate.txt','sha':'a'*40},{'filename':'duplicate.txt','sha':'b'*40}]
        with self.assertRaisesRegex(g.Hold,'duplicato'):self.run_page(rows,'filename')
    def test_duplicate_commit_rejected(self):
        sha='a'*40
        rows=[{'sha':sha},{'sha':sha}]
        with self.assertRaisesRegex(g.Hold,'duplicato'):self.run_page(rows,'sha')
    def test_missing_or_empty_identity_rejected(self):
        for rows,key in [([{'sha':'a'*40}],'filename'),([{'filename':''}],'filename'),
                         ([{'name':'job'}],'id'),([{'name':'no-sha'}],'sha')]:
            with self.subTest(rows=rows,key=key):
                with self.assertRaisesRegex(g.Hold,'duplicato'):self.run_page(rows,key)
    def test_multiple_pagination_complete(self):
        rows=[{'filename':f'doc-{i:03d}.md','sha':'a'*40} for i in range(250)]
        values,calls=self.run_page(rows,'filename')
        self.assertEqual(len(values),250);self.assertEqual(calls,[1,2,3])
    def test_multiple_pagination_field_envelope_complete(self):
        rows=[{'id':i,'name':f'job-{i}'} for i in range(205)]
        values,calls=self.run_page(rows,'id',field='jobs')
        self.assertEqual(len(values),205);self.assertEqual(calls,[1,2,3])
    def test_incomplete_field_inventory_rejected(self):
        def get(path):
            return {'total_count':2,'jobs':[{'id':1}]}
        with self.assertRaisesRegex(g.Hold,'incompleto'):
            g.page(get,'/test',field='jobs',maximum=100,key='id')
    def test_list_over_maximum_rejected(self):
        rows=[{'filename':f'f-{i}','sha':'x'} for i in range(100)]
        def get(path):
            return deepcopy(rows)
        with self.assertRaises(g.Hold):
            g.page(get,'/test',maximum=100,key='filename')
    def test_renamed_file_inventory(self):
        rows=[{'filename':'docs/renamed.md','previous_filename':'docs/original.md','status':'renamed','sha':'a'*40},
              {'filename':'docs/other.md','status':'modified','sha':'a'*40}]
        values,calls=self.run_page(rows,'filename')
        self.assertEqual(len(values),2);self.assertEqual(values[0]['previous_filename'],'docs/original.md')
    def test_duplicate_object_id_rejected(self):
        rows=[{'id':7,'name':'a'},{'id':7,'name':'b'}]
        with self.assertRaisesRegex(g.Hold,'duplicato'):self.run_page(rows,'id',field='jobs')
    def test_duplicate_pr_number_rejected(self):
        rows=[{'id':1,'number':63},{'id':2,'number':63}]
        with self.assertRaisesRegex(g.Hold,'duplicato'):self.run_page(rows,'number')


class PinConsistencyTests(unittest.TestCase):
    def test_pins_match_working_tree(self):
        import hashlib
        root = pathlib.Path(__file__).resolve().parents[1]
        for path, expected in g.PINS.items():
            with self.subTest(path=path):
                self.assertEqual(hashlib.sha256((root / path).read_bytes()).hexdigest(), expected)

    def test_scheduled_recovery_is_bounded_and_non_recursive(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        premerge = (root / '.github/workflows/des-premerge.yml').read_text()
        gate = (root / 'scripts/des_premerge_gate.py').read_text()
        self.assertIn('schedule:', premerge)
        self.assertIn("cron: '*/10 * * * *'", premerge)
        self.assertIn("github.event_name == 'schedule'", premerge)
        self.assertIn("'0' || '660'", premerge)
        self.assertIn('schedule', g.ALLOWED_EVENTS)
        self.assertNotIn('/dispatches', gate)
        self.assertNotIn('workflow run', gate)

    def test_scheduled_hosted_context_is_allowed_and_other_events_rejected(self):
        env = {
            'GITHUB_REPOSITORY': g.REPO,
            'GITHUB_REPOSITORY_ID': str(g.RID),
            'GITHUB_REF': 'refs/heads/main',
            'GITHUB_WORKFLOW_REF': g.REPO + '/' + g.WORKFLOW + '@refs/heads/main',
            'GITHUB_SHA': 'a' * 40,
            'GITHUB_WORKFLOW_SHA': 'a' * 40,
            'GITHUB_EVENT_NAME': 'schedule',
        }
        proc = types.SimpleNamespace(stdout='a' * 40 + '\n')
        with patch.dict(os.environ, env, clear=False), \
             patch.object(g.subprocess, 'run', return_value=proc):
            self.assertEqual(g.hosted_context(), 'a' * 40)
        env['GITHUB_EVENT_NAME'] = 'issues'
        with patch.dict(os.environ, env, clear=False), \
             patch.object(g.subprocess, 'run', return_value=proc):
            with self.assertRaisesRegex(g.Hold, 'Evento non ammesso'):
                g.hosted_context()

    def test_workflow_triggers_and_recovery_configuration(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        caller = (root / '.github/workflows/attribution-identity-caller.yml').read_text()
        self.assertIn('converted_to_draft', caller)
        self.assertIn('concurrency:', caller)
        self.assertIn('cancel-in-progress: true', caller)
        reusable = (root / '.github/workflows/attribution-identity.yml').read_text()
        self.assertIn('ATTR_EVENT_ACTION', reusable)
        self.assertIn('ATTR_LIFECYCLE', reusable)
        self.assertNotIn('\n    if:', reusable)
        premerge = (root / '.github/workflows/des-premerge.yml').read_text()
        self.assertIn('Validate DES documentation', premerge)
        self.assertIn('Validate DES attribution', premerge)
        self.assertIn('DES_PREMERGE_RECOVERY_SECONDS', premerge)


if __name__=='__main__':
    unittest.main(verbosity=2)
