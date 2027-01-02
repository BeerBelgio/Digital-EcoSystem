#!/usr/bin/env python3
"""Trusted DES pre-merge status gate. Candidate code is never executed here."""
import hashlib
import os
import json
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import identity_source

_IDENTITIES = identity_source.load()
REPO = _IDENTITIES['canonical_repository']
R='/repos/'+REPO
RID = identity_source.repository(_IDENTITIES, REPO)['id']
OWNER = _IDENTITIES['owner']['account_id']
OWNER_LOGIN = _IDENTITIES['owner']['login']
OWNER_EMAIL = _IDENTITIES['owner']['email']
FORBIDDEN_TRAILER = re.compile(r'(?im)^\s*(?:' + '|'.join(
    re.escape(k) for k in _IDENTITIES['gate']['forbidden_trailer_keys']) + r')\s*:')
ACTIVATED='2026-12-01T11:04:15Z'
PROBE='.github/workflows/attribution-probe.yml'
CI='.github/workflows/document-validation.yml'
WORKFLOW='.github/workflows/des-premerge.yml'
CONTEXT='DES / pre-merge exact base-head'
PREFIXES=('.github/','scripts/','tests/')
CI_ID=436825492
PROBE_ID=436849470
PINS={
 'SYSTEM/ATTRIBUTION/POLICY.md':'5425b8f1ee972ff672a9eb648433dfcf1b1e9d5b3b5ffd7df661c821e67fcd04',
 PROBE:'f4aec100777f6a73ebd29fdc685d15a5c1c7baaa67ce1f75e788b1a50a94a188',
 'scripts/probe_attribution.py':'dcadaeb6192174748281162953243518da88b1956f15704c9d0bfa688bd3b68d',
 'scripts/check_attribution.py':'d818a8cdf1df52a849090ae15b108321f1d884175650078cd229ccf337045c55',
 CI:'21edad85295cdbc452ed4800e56fe55836d609059f7fa96d7cd8d9aa299e1e17',
 'SYSTEM/ATTRIBUTION/authorized-identities.json':'208207f03061940b4517a0c7e0f99b93da647a1f73fe0bbece1db3c047d6a3f0',
 'scripts/identity_source.py':'b176e2f94d4c8a7e4aec1f6972fcc19f7c415c6aa6c3701d5efc369a42aefc9e',
 'scripts/check-git-identity.py':'1185c91f33034f7dec3ecc60f126bc63b99ca9361c4b488a372a1e35265406e9',
 '.github/workflows/attribution-identity.yml':'04fff4c6e5329b59c876f389d8947ff0216e8f056f7d6a4ef3dc121f68139a76',
 '.github/workflows/attribution-identity-caller.yml':'6a745e62ee3a9f93521e82ae0b9f10f7a4cac53055cf66a6792be81f0e1f4705',
 '.github/workflows/des-premerge.yml':'03c091ace4f6877734de3f86d35b93e179e73485e6078d64d720175f1a89fbf5'}
PROTECTED=set(PINS)|{'SYSTEM/RECOVERY-SOURCES.json','SYSTEM/ATTRIBUTION/MC01/v1/mc01_probe.py',
 'SYSTEM/ATTRIBUTION/MC01/v1/MC01-POLICY.md','.github/workflows/mc01-attribution-v1.yml',
 'SYSTEM/ATTRIBUTION/MC01/commits-frontier.json'}
MANDATES='SYSTEM/ATTRIBUTION/mandates/'
EVIDENCE_GRACE_SECONDS=120
ACTIVE_EVIDENCE_TIMEOUT_SECONDS=600
MAX_RECOVERY_SECONDS=660
class Hold(ValueError):pass
class Pending(ValueError):pass

def need(ok,message):
    if not ok:raise Hold(message)
def oid(x):return isinstance(x,str) and re.fullmatch('[a-f0-9]{40}',x) is not None
def sha(x):return hashlib.sha256(x).hexdigest()
def pairs(values):
    d=dict(values);need(len(d)==len(values),'JSON duplicato');return d
def stamp(x):
    t=datetime.fromisoformat(x.replace('Z','+00:00'))
    need(t.tzinfo is not None and x.endswith('Z'),'Timestamp inatteso');return t
def gh(args,limit=8*1024*1024):
    p=subprocess.run(['gh',*args],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=60)
    need(p.returncode==0 and 0<len(p.stdout)<=limit,'Lettura GitHub non riuscita')
    return p.stdout
def get(path,raw=False):
    args=['api','--hostname','github.com','--method','GET']
    if raw:args+=['-H','Accept: application/vnd.github.raw+json']
    b=gh(args+[path.lstrip('/')]);return b if raw else json.loads(b,object_pairs_hook=pairs)
def log(job):
    return gh(['run','view','--repo',REPO,'--job',str(job),'--log'],384*1024)
def page(get,path,field=None,maximum=500,key='id'):
    values=[];total=None;ids=set()
    for i in range(1,maximum//100+2):
        x=get(path+('&' if '?' in path else '?')+f'per_page=100&page={i}')
        rows=x[field] if field else x
        if field:
            n=x['total_count'];need(type(n) is int and n<=maximum,'Inventario GitHub troppo ampio')
            if total is None:total=n
            need(total==n,'Inventario GitHub cambiato')
        need(isinstance(rows,list) and len(rows)<=100,'Pagina GitHub inattesa')
        for v in rows:
            k=v.get(key);need(k is not None and k!='' and k not in ids,'Oggetto GitHub duplicato');ids.add(k)
        values+=rows
        need(len(values)<=maximum,'Inventario GitHub troppo ampio')
        if len(rows)<100 or total is not None and len(values)==total:
            need(total is None or total==len(values),'Inventario GitHub incompleto');return values
    raise Hold('Inventario GitHub incompleto')
def identity(p,n,base,head):
    need(p['number']==n and p['state']=='open' and p['draft'] is False and p['merged'] is False
         and p['user']['id']==OWNER and p['base']['repo']['id']==p['head']['repo']['id']==RID
         and p['base']['ref']=='main' and p['base']['sha']==base and p['head']['sha']==head
         and oid(base) and oid(head) and base!=head,'PR non Ready owner o base/head divergenti')
def read_blob(get,path,ref):
    b=get(R+'/contents/'+path+'?ref='+ref,raw=True);need(isinstance(b,bytes),'Blob non disponibile');return b
def original(raw):
    label=b'AG03_PREMERGE_RECEIPT '
    lines=[x.partition(label)[2] for x in raw.splitlines() if label in x and x.partition(label)[2].startswith(b'{')]
    need(len(lines)==1 and len(lines[0])<=4096,'Receipt AG03 originale non unica')
    return json.loads(lines[0],object_pairs_hook=pairs)
def verify_receipt(r,n,base,head,run,manifest):
    want={'scope':'AG03_PREMERGE_EVIDENCE_V1','status':'PASS','policy':'DES_ATTRIBUTION_1_0',
          'policy_sha256':PINS['SYSTEM/ATTRIBUTION/POLICY.md'],'event':run['event'],
          'workflow_sha256':PINS[PROBE],'repository_id':RID,'pull_request':n,'base':base,'head':head,
          'workflow_sha':base,'schema':'DES_ATTRIBUTION_V1','actor_id':OWNER,'run_id':run['id'],'run_attempt':1,
          'manifest_sha256':sha(manifest),'verifier_sha256':PINS['scripts/check_attribution.py'],
          'probe_sha256':PINS['scripts/probe_attribution.py'],'credit_authorized':False}
    need(r==want,'Receipt AG03 non corrisponde alla candidata')
def eligible_run(r,path,head,event):
    return (r.get('path')==path and r.get('event')==event and r.get('head_sha')==head
            and r.get('status')=='completed' and r.get('conclusion')=='success' and r.get('run_attempt')==1
            and (r.get('repository') or {}).get('id')==RID)
def job_pass(j,r,name,now):
    return (j.get('name')==name and j.get('conclusion')=='success' and j.get('run_id')==r['id']
            and j.get('head_sha')==r['head_sha']
            and stamp(ACTIVATED)<stamp(r['run_started_at'])<=stamp(j['started_at'])<=stamp(j['completed_at'])<now)
def protected(path):
    return isinstance(path,str) and (path in PROTECTED or path.startswith(PREFIXES)
        or path.startswith('SYSTEM/ATTRIBUTION/') and not path.startswith(MANDATES))

def file_contract(f,n):
    paths={f['filename'],f.get('previous_filename')}
    need(not any(protected(x) for x in paths),'File protetto modificato: intervento owner separato richiesto')
    for x in paths:
        if x and x.startswith(MANDATES):
            need(x==MANDATES+'pr-'+str(n)+'.json' and f['status']=='added','Mandato storico modificato')

def fresh_guard(get,n,base,head):
    identity(get(R+'/pulls/'+str(n)),n,base,head)
    need(get(R+'/git/ref/heads/main')['object']['sha']==base,'main cambiato')
    identity(get(R+'/pulls/'+str(n)),n,base,head)

def docs_proof(raw,get,n,base,head):
    # The existing pinned CI checks out the synthetic merge commit. The full
    # immutable SHA is in the trusted checkout fetch line; check its parents
    # through GitHub rather than trusting a textual merge title.
    pattern=rb'\bfetch --no-tags --prune --no-recurse-submodules --depth=1 origin \+([a-f0-9]{40}):refs/remotes/pull/'+str(n).encode()+rb'/merge(?:\s|$)'
    matches=re.findall(pattern,raw)
    need(len(matches)==1,'Checkout CI exact merge non dimostrato')
    k=matches[0].decode()
    c=get(R+'/git/commits/'+k)
    need(c['sha']==k and [a['sha'] for a in c['parents']]==[base,head],
         'CI documentale su base/head diversi')
    return k

def validate(n,get,log,now,expected_base=None,expected_head=None):

    need(type(n) is int and n>0,'Numero PR non valido')
    p=get(R+'/pulls/'+str(n));base=p['base']['sha'];head=p['head']['sha'];identity(p,n,base,head)
    need(expected_base in (None,base) and expected_head in (None,head),'Contesto del gate non corrente')
    need(get(R+'/git/ref/heads/main')['object']['sha']==base,'main cambiato')
    files=page(get,R+'/pulls/'+str(n)+'/files',maximum=500,key='filename')
    need(len(files)==p['changed_files'],'Inventario file incompleto')
    for f in files:
        file_contract(f,n)
    need(any(f['filename']==MANDATES+'pr-'+str(n)+'.json' and f['status']=='added' for f in files),'Mandato esatto mancante')
    for path,h in PINS.items():
        need(sha(read_blob(get,path,base))==h and sha(read_blob(get,path,head))==h,'Pin produttivo divergente')
    manifest=read_blob(get,MANDATES+'pr-'+str(n)+'.json',head)
    need(0<len(manifest)<=4096,'Mandato non valido')
    commits=page(get,R+'/pulls/'+str(n)+'/commits',maximum=100,key='sha')
    need(len(commits)==p['commits'] and commits,'Inventario commit incompleto')
    prev=base
    for row in commits:
        k=row['sha'];need(oid(k),'Oggetto commit non valido')
        c=get(R+'/commits/'+k);v=c['commit']['verification']
        need(c['sha']==k and [a['sha'] for a in c['parents']]==[prev]
             and [a['sha'] for a in row['parents']]==[prev]
             and all((c.get(a) or {}).get('id')==OWNER and (c.get(a) or {}).get('login')==OWNER_LOGIN
                     and (c.get(a) or {}).get('type')=='User' for a in ('author','committer'))
             and c['commit']['author']['email']==OWNER_EMAIL
             and c['commit']['committer']['email']==OWNER_EMAIL
             and (v['verified'] is True and v['reason']=='valid'
                  or v['verified'] is False and v['reason']=='unsigned' and v.get('signature') is None)
             and not FORBIDDEN_TRAILER.search(c['commit']['message']),'Oggetto commit non qualificabile')
        changed=c.get('files')
        need(isinstance(changed,list) and 0<len(changed)<100,'Inventario file del commit non qualificato')
        for f in changed:
            file_contract(f,n)
        prev=k
    need(prev==head,'Catena PR non lineare o non aggiornata')
    runs=[]
    for ref in (head,base):
        rr=page(get,R+'/actions/runs?head_sha='+ref,'workflow_runs',maximum=300,key='id')
        need(all(x['head_sha']==ref for x in rr),'Filtro workflow divergente');runs+=rr
    need(len({r['id'] for r in runs})==len(runs),'Run duplicato')
    proofs=[];docs=[];probe_runs=[];ci_runs=[]
    for r in runs:
        event=r.get('event')
        if (event in ('pull_request_target','workflow_dispatch')
            and r.get('path')==PROBE and r.get('workflow_id')==PROBE_ID
            and (r.get('repository') or {}).get('id')==RID
            and r.get('head_sha')==(head if event=='pull_request_target' else base)
            and (r.get('actor') or {}).get('id')==OWNER
            and (r.get('triggering_actor') or {}).get('id')==OWNER):
            probe_runs.append(r)
            if eligible_run(r,PROBE,head if event=='pull_request_target' else base,event):
                jobs=page(get,R+'/actions/runs/'+str(r['id'])+'/attempts/1/jobs','jobs',maximum=100,key='id')
                js=[j for j in jobs if job_pass(j,r,'probe',now)]
                if len(js)!=1:continue
                rec=original(log(js[0]['id']))
                # A dispatch on the same base can belong to a different PR.
                if rec.get('pull_request')!=n or rec.get('head')!=head:continue
                verify_receipt(rec,n,base,head,r,manifest);proofs.append((r,js[0]))
        if (r.get('path')==CI and r.get('workflow_id')==CI_ID
            and (r.get('repository') or {}).get('id')==RID
            and r.get('event')=='pull_request' and r.get('head_sha')==head):
            ci_runs.append(r)
            if eligible_run(r,CI,head,'pull_request'):
                jobs=page(get,R+'/actions/runs/'+str(r['id'])+'/attempts/1/jobs','jobs',maximum=100,key='id')
                for j in jobs:
                    if job_pass(j,r,'validate',now):
                        k=docs_proof(log(j['id']),get,n,base,head)
                        docs.append((r,j,k))
    need(len(proofs)<=4,'AG03 originale o CI documentale non PASS')
    def sort_run(r):
        try:return (str(r.get('created_at') or ''),int(r.get('id',0)))
        except Exception:return ('',0)
    def evidence_state(rlist):
        # Skipped runs (for example probe skipped on a Draft) are not evidence.
        usable=[r for r in rlist if not (r.get('run_attempt')==1 and r.get('status')=='completed' and r.get('conclusion')=='skipped')]
        if not usable:return 'missing'
        latest=max(usable,key=sort_run)
        if latest.get('run_attempt')!=1:return 'failed'
        if latest.get('status')!='completed':
            try:
                started=latest.get('run_started_at') or latest.get('created_at')
                expired=not started or (now-stamp(started)).total_seconds()>ACTIVE_EVIDENCE_TIMEOUT_SECONDS
            except Exception:expired=True
            return 'failed' if expired else 'pending'
        # A completed run that did not yield an eligible original proof is invalid.
        return 'failed'
    failed_labels=[];pending_labels=[];missing_labels=[]
    for label,proof_list,rlist in (('AG03',proofs,probe_runs),('CI',docs,ci_runs)):
        if proof_list:continue
        state=evidence_state(rlist)
        if state=='failed':failed_labels.append(label)
        elif state=='pending':pending_labels.append(label)
        else:missing_labels.append(label)
    if not (proofs and docs):
        if failed_labels:
            raise Hold('AG03 originale o CI documentale non PASS')
        if pending_labels:
            raise Pending('evidence still in progress: '+','.join(pending_labels))
        updated=p.get('updated_at');age=None
        if isinstance(updated,str):
            try:age=(now-stamp(updated)).total_seconds()
            except Exception:age=None
        if age is not None and 0<=age<EVIDENCE_GRACE_SECONDS:
            raise Pending('expected evidence not yet available: '+','.join(missing_labels))
        raise Hold('AG03 originale o CI documentale non PASS')
    need(1<=len(proofs)<=4 and docs,'AG03 originale o CI documentale non PASS')
    # Recheck the chosen original attempts and the mutable ref immediately
    # before allowing the owner to make a separate merge decision.
    rr,j=sorted(proofs,key=lambda x:x[0]['id'])[0]
    cr,cj,merge_sha=sorted(docs,key=lambda x:x[0]['id'])[0]
    for r0 in (rr,cr):
        latest=get(R+'/actions/runs/'+str(r0['id']))
        need(latest['run_attempt']==1 and latest['conclusion']=='success' and latest['head_sha']==r0['head_sha'],'Run cambiato')
    fresh_guard(get,n,base,head)
    return dict(pr=n,base=base,head=head,ag03_run=rr['id'],ag03_job=j['id'],ci_run=cr['id'],ci_job=cj['id'],ci_merge=merge_sha)
def post(head,state,description):
    need(oid(head) and state in ('pending','failure','success'),'Status arguments invalid')
    run=os.environ['GITHUB_RUN_ID']
    need(re.fullmatch('[1-9][0-9]*',run),'Run ID invalid')
    gh(['api','--hostname','github.com','--method','POST',R.lstrip('/')+'/statuses/'+head,
        '-f','state='+state,'-f','context='+CONTEXT,'-f','description='+description,
        '-f','target_url=https://github.com/'+REPO+'/actions/runs/'+run])

ALLOWED_EVENTS=('pull_request_target','workflow_run','workflow_dispatch','push','schedule')

def hosted_context():
    for key,value in {'GITHUB_REPOSITORY':REPO,'GITHUB_REPOSITORY_ID':str(RID),
        'GITHUB_REF':'refs/heads/main','GITHUB_WORKFLOW_REF':REPO+'/'+WORKFLOW+'@refs/heads/main'}.items():
        need(os.environ.get(key)==value,'Contesto hosted non fidato')
    base=os.environ.get('GITHUB_SHA')
    need(oid(base) and os.environ.get('GITHUB_WORKFLOW_SHA')==base,'SHA hosted non fidato')
    need(os.environ.get('GITHUB_EVENT_NAME') in ALLOWED_EVENTS,'Evento non ammesso')
    checkout=subprocess.run(['git','rev-parse','HEAD'],check=True,capture_output=True,text=True).stdout.strip()
    need(checkout==base,'Checkout trusted divergente')
    return base

def evaluate_result(get,log,post,now,base):
    need(get(R+'/git/ref/heads/main')['object']['sha']==base,'Workflow su main obsoleta')
    ps=page(get,R+'/pulls?state=open',maximum=100,key='number')
    if not ps:
        print('DES_PREMERGE_IDLE / nessuna PR aperta'); return (0,0)
    holds=0;pending=0
    for p in ps:
        n=p['number']; head=p['head']['sha']
        repo=p.get('head',{}).get('repo') or {}
        # External PRs have no supported status target; missing required status blocks.
        if repo.get('id')!=RID or not oid(head):
            print('DES_PREMERGE_HOLD / PR esterna non ammessa'); holds+=1; continue
        # Draft PRs are not qualified; their mere presence must not block the others.
        if p.get('draft') is True:
            print('DES_PREMERGE_DRAFT / '+json.dumps({'pr':n,'head':head},sort_keys=True)); continue
        if (p.get('base') or {}).get('sha')!=base:
            post(head,'failure','Stale base: re-align and re-qualify')
            print('DES_PREMERGE_HOLD / base stale: PR '+str(n)); holds+=1; continue
        print('DES_PREMERGE_CANDIDATE / '+json.dumps({'pr':n,'base':base,'head':head},sort_keys=True),flush=True)
        post(head,'pending','Checking original DES evidence')
        try:
            result=validate(n,get,log,now,base,head)
            post(head,'success','Original evidence and exact base/head PASS')
            print('DES_PREMERGE_PASS / '+json.dumps(result,sort_keys=True))
        except Pending as e:
            pending+=1
            print('DES_PREMERGE_PENDING / PR '+str(n)+' / '+str(e))
        except Exception as e:
            # Never pass through untrusted API bodies, paths or commit messages.
            post(head,'failure','DES evidence missing, stale or not permitted')
            print('DES_PREMERGE_HOLD / PR '+str(n)+' / '+(str(e) if type(e) is Hold else type(e).__name__))
            holds+=1
    return (1 if holds else 0,pending)

def evaluate(get,log,post,now,base):
    return evaluate_result(get,log,post,now,base)[0]

def evaluate_with_recovery(get,log,post,base,now_fn,monotonic_fn,sleep_fn,wait_seconds,poll_seconds):
    wait=max(0.0,min(float(wait_seconds),float(MAX_RECOVERY_SECONDS)))
    poll=max(0.1,float(poll_seconds))
    deadline=monotonic_fn()+wait
    last_rc=0
    while True:
        # A HOLD on one candidate must not stop recovery of other PENDING PRs.
        rc,pending=evaluate_result(get,log,post,now_fn(),base)
        last_rc=rc
        if not pending:return rc
        remaining=deadline-monotonic_fn()
        if remaining<=0:
            print('DES_PREMERGE_RECOVERY_EXHAUSTED / pending='+str(pending))
            return last_rc
        delay=min(poll,remaining)
        print('DES_PREMERGE_RECOVERY_WAIT / pending='+str(pending)+' seconds='+str(round(delay,1)),flush=True)
        sleep_fn(delay)

def main():
    base=hosted_context()
    try:
        wait=float(os.environ.get('DES_PREMERGE_RECOVERY_SECONDS','0') or 0)
        poll=float(os.environ.get('DES_PREMERGE_POLL_SECONDS','10') or 10)
    except ValueError as exc:
        raise Hold('Configurazione recovery non valida') from exc
    return evaluate_with_recovery(get,log,post,base,lambda:datetime.now(timezone.utc),
        time.monotonic,time.sleep,wait,poll)

if __name__=='__main__':
    try: sys.exit(main())
    except (Exception,KeyboardInterrupt) as e:
        print('DES_PREMERGE_HOLD / '+(str(e) if type(e) is Hold else type(e).__name__))
        sys.exit(1)
