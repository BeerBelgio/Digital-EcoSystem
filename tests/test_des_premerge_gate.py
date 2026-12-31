import importlib.util
import pathlib
import json
import re
import unittest
from copy import deepcopy
from datetime import datetime,timezone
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
    def test_two_prs(self):self.more=True;self.reject()
    def test_status_success(self):
        writes=[];self.assertEqual(g.evaluate(self.get,self.log,lambda *a:writes.append(a),NOW,B),0)
        self.assertEqual([x[1] for x in writes],['pending','success'])
    def test_status_failure(self):
        writes=[];self.probe['conclusion']='skipped'
        self.assertEqual(g.evaluate(self.get,self.log,lambda *a:writes.append(a),NOW,B),1)
        self.assertEqual([x[1] for x in writes],['pending','failure'])
    def test_status_two_prs(self):
        writes=[];self.more=True
        with self.assertRaises(g.Hold):g.evaluate(self.get,self.log,lambda *a:writes.append(a),NOW,B)
        self.assertEqual([x[1] for x in writes],['failure','failure'])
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


if __name__=='__main__':
    unittest.main(verbosity=2)
