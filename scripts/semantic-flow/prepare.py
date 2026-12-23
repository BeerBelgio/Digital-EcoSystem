#!/usr/bin/env python3
"""SF-A3 candidate: extract a pinned PUBLIC DES commit, never write its tree."""
import argparse
import contextlib
import hashlib
import io
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import types
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
REMOTE = 'https://github.com/BeerBelgio/Digital-EcoSystem.git'
WEB = 'https://github.com/BeerBelgio/Digital-EcoSystem'
REPO_ID = 1478953693
PIN = '592e1607ee8b986e1dedcedacf3d039459927c1c'
TREE = 'ed498fca6a87aa2cc5771660c5840de8b6e65665'
PARSER_BLOB = '1ecea52a023bf3647c49c01cf0abf947d75da208'
EXPECTED_PROJECTS = 10
EXPECTED_TASKS = {'BRIDGE-003','BRIDGE-009','INDEX-002','WR-001','BENCH-001','COT-003','DATABRAG-001','DIGEST-001'}
COMMIT = None  # --commit: revisione dinamica; None = pin qualificato
PROJECT_NAMES = {'window-recorder':'winREC','benchmark-performance-tools':'Bench4B'}
DOC_NAMES = {'STATUS':'Status','NEXT-STEPS':'Next Steps','CHANGELOG':'Changelog','ROADMAP':'Roadmap'}
LINK = re.compile(r'(?<!!)\[([^\]\n]+)\]\(([^\s()]+)(?:\s+"[^\n]*")?\)')


def git(repo, *args):
    # Isolate Git from aliases, credential helpers, hooks and caller GIT_* overrides.
    env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT='0', GIT_OPTIONAL_LOCKS='0', GIT_LFS_SKIP_SMUDGE='1')
    return subprocess.check_output(['git','-c','credential.helper=','-c','core.hooksPath='+os.devnull,'-C',str(repo),*args],env=env,stderr=subprocess.PIPE)


def blob_id(b):
    return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()


class GitSource:
    def __init__(self, repo):
        global PIN, TREE
        self.repo=Path(repo).resolve()
        origin=git(self.repo,'remote','get-url','origin').decode().strip()
        if origin not in (REMOTE, WEB, 'git@github.com:BeerBelgio/Digital-EcoSystem.git'):
            raise ValueError('Origin non corrisponde al DES pubblico; non procedo.')
        self.commit = COMMIT or PIN
        if git(self.repo,'rev-parse',self.commit+'^{commit}').decode().strip()!=self.commit:
            raise ValueError('Revisione non corrispondente.')
        self.tree = git(self.repo,'rev-parse',self.commit+'^{tree}').decode().strip()
        if COMMIT is None and self.tree!=TREE:
            raise ValueError('Pin o tree non corrispondente.')
        if COMMIT:
            PIN, TREE = self.commit, self.tree
        self.paths={}
        for item in git(self.repo,'ls-tree','-r','-z',self.commit).split(b'\0'):
            if not item: continue
            info, path=item.split(b'\t',1)
            mode, kind, oid=info.decode().split()
            if kind=='blob' and mode in ('100644','100755'):
                self.paths[path.decode()]=oid
        self.used={}
    def read(self,path):
        if path not in self.paths: raise ValueError('Fonte assente o non regolare: '+path)
        raw=git(self.repo,'cat-file','blob',self.paths[path])
        if blob_id(raw)!=self.paths[path]: raise ValueError('Blob non corrispondente: '+path)
        self.used[path]=hashlib.sha256(raw).hexdigest()
        return raw.decode('utf-8')


def load_parser(source):
    global PARSER_BLOB
    text=source.read('scripts/build_dashboard.py')
    if COMMIT is None and source.paths['scripts/build_dashboard.py']!=PARSER_BLOB: raise ValueError('Parser DES non corrispondente al pin qualificato.')
    if COMMIT:
        PARSER_BLOB=source.paths['scripts/build_dashboard.py']
    # Pure helper functions only: no main(), generate(), or writes. Exact source from verified public tree.
    module=types.ModuleType('sf_pinned_dashboard'); module.__file__='/semantic-flow-pinned/scripts/build_dashboard.py'
    exec(compile(text,module.__file__,'exec'),module.__dict__)
    return module


def source_url(path): return f'{WEB}/blob/{PIN}/{path}'

def doc(path,text,title): return {'title':title,'text':text,'source':path,'url':source_url(path)}

def heading(text, fallback):
    return next((m.group(1).strip() for m in re.finditer(r'^#\s+(.+)$',text,re.M)),fallback)


def prose_links(text):
    fence=None
    for number,line in enumerate(text.splitlines(),1):
        m=re.match(r'^\s*(`{3,}|~{3,})',line)
        if m:
            s=m.group(1)
            if fence is None: fence=s
            elif s[0]==fence[0] and len(s)>=len(fence): fence=None
            continue
        if fence: continue
        for m in LINK.finditer(line): yield number,m.group(1),m.group(2)


def target_path(path,dest):
    try: u=urlsplit(dest)
    except ValueError: return None
    if u.scheme or u.netloc or not u.path: return None
    p=unquote(u.path)
    if p.startswith('/') or '\\' in p or '\x00' in p: return None
    resolved=posixpath.normpath(posixpath.join(posixpath.dirname(path),p))
    return None if resolved.startswith('../') else resolved


def build(source,parser,strict=True):
    nodes={}; edges={}; paths={}; texts={}; owners={}; project_ids=[]; task_ids=set(); status_ids=[]
    def read(p):
        if p not in texts: texts[p]=source.read(p)
        return texts[p]
    def node(id,label,kind,description,mode='navigate',**kwargs):
        if id in nodes: raise ValueError('ID duplicato: '+id)
        nodes[id]={'id':id,'label':label,'kind':kind,'description':description,'mode':mode,**kwargs}
    def relation(a,b,kind,note,path=None,line=None):
        if a==b:return
        if a not in nodes or b not in nodes: raise ValueError('Estremità assente')
        key=tuple(sorted((a,b)))
        ev={'source':a,'target':b,'kind':kind,'note':note}
        if path: ev.update(path=path,url=source_url(path))
        if line: ev['line']=line
        if key not in edges: edges[key]={'source':a,'target':b,'kind':kind,'note':note,'evidence':[]}
        if ev not in edges[key]['evidence']: edges[key]['evidence'].append(ev)
    node('home','DES','entry','Snapshot documentale pubblico, non stato runtime live. Scegli un ingresso nello spazio semantico.')
    for id,label,desc in [('explore','Explore','Punti di ingresso con relazioni trasversali documentate.'),('projects','Projects','Tutti i progetti censiti.'),('research','Research / Ideas','Studi pubblici. Non tutti i temi hanno ancora identità autonoma.'),('architecture','Architecture','Architettura e responsabilità di sistema.'),('foundation','Foundation','Conoscenze e standard pubblici.'),('control','Control Room','Stati e attività aperte dalle stesse fonti del DES.')]:
        node(id,label,'entry',desc);relation('home',id,'contains','Ingresso del portale (organizzazione di navigazione).')
    for id,label,desc in [('control-status','Project status','Stati documentali, non verifica live.'),('control-work','Work queue','Attività aperte dichiarate con ID.'),('system','System','Governance e standard documentali.')]:
        node(id,label,'group',desc)
    relation('control','control-status','contains','Vista derivata.');relation('control','control-work','contains','Vista derivata.');relation('architecture','system','contains','Accesso alla governance.')
    slugs=sorted({p.split('/')[1] for p in source.paths if re.fullmatch(r'PROJECTS/[^/]+/STATUS\.md',p) and not p.split('/')[1].startswith('_')})
    for slug in slugs:
        base='PROJECTS/'+slug+'/'
        ds={name:read(base+name+'.md') for name in DOC_NAMES}
        st=parser.status_data(ds['STATUS'],base+'STATUS.md')
        with contextlib.redirect_stdout(sys.stderr): tasks=parser.tasks_data(ds['NEXT-STEPS'],base+'NEXT-STEPS.md',st)
        event=parser.history_data(ds['CHANGELOG'],st['project'],base+'CHANGELOG.md')
        pid='project:'+slug; sid='status:'+slug; project_ids.append(pid);status_ids.append(sid)
        label=PROJECT_NAMES.get(slug,st['project'])
        facts={'Progetto censito':st['project'],'Fase build':st['phase'],'Stato lavoro':st['work_state'],'Build':st['build_ref'],'Ultima FINAL / baseline':st['final_ref'],'Osservazione documentale':st['observed_at'],'Priorità':st['priority'],'Owner':st['next_owner'],'Effort':st['effort'],'Prossima azione':st.get('next_action','UNVERIFIED')}
        if event: facts['Ultimo evento documentato']=event[0];facts['Evento']=event[2]
        docs=[doc(base+k+'.md',v,DOC_NAMES[k]) for k,v in ds.items()]
        node(pid,label,'project',f"{st['phase']} · {st['work_state']} · {st['build_ref']}",'both',facts=facts,documents=docs)
        node(sid,'Status · '+label,'status','Fotografia documentale del progetto.','inspect',facts=facts,documents=[docs[0]])
        relation('projects',pid,'contains','Progetto censito.',base+'STATUS.md');relation(pid,sid,'contains','Stato del progetto.',base+'STATUS.md');relation('control-status',sid,'contains','Stato nella Control Room.',base+'STATUS.md')
        for k in ds: paths[base+k+'.md']=pid;owners[base+k+'.md']=pid
        for task in tasks:
            tid=task['id']
            if tid in task_ids: raise ValueError('ID attività duplicato: '+tid)
            task_ids.add(tid); nid='task:'+tid
            node(nid,tid,'activity',task['label'],'inspect',facts={'Stato':task['state'],'Priorità':task['priority'],'Owner':task['owner'],'Effort':task['effort'],'Progetto':label},documents=[doc(base+'NEXT-STEPS.md',ds['NEXT-STEPS'],'Next Steps')])
            relation(pid,nid,'contains','Attività dichiarata aperta.',base+'NEXT-STEPS.md');relation('control-work',nid,'contains','Attività aperta nella Control Room.',base+'NEXT-STEPS.md')
    for p in sorted(source.paths):
        m=re.fullmatch(r'(RESEARCH|FOUNDATION|ARCHITECTURE|SYSTEM)/.+\.md',p)
        if not m or p.endswith('/README.md'):continue
        family=m.group(1).lower(); txt=read(p); nid='doc:'+p[:-3].lower(); title=heading(txt,Path(p).stem)
        node(nid,title,{'research':'research','foundation':'technology','architecture':'architecture','system':'governance'}[family], 'Documento pubblico · '+p,'both',documents=[doc(p,txt,title)])
        paths[p]=nid;owners[p]=nid;relation(family,nid,'contains','Documento della sezione pubblica.',p)
    # Only explicit internal Markdown references between indexed entities. No link means no inferred dependency.
    for p,owner in sorted(owners.items()):
        for line,label,dest in prose_links(texts[p]):
            target=paths.get(target_path(p,dest))
            if target and target!=owner:
                relation(owner,target,'references','Riferimento documentale: '+label,p,line)
    # Narrow manually reviewed relations from the exact pinned prose, with anchors checked.
    curated=[('project:bridge','project:index-html','references','Raccordo contratti FX INDEX; non qualifica runtime Bridge.','PROJECTS/bridge/ROADMAP.md','Handoff dei contratti FX'),('project:bridge','project:benchmark-performance-tools','shares_method','Riutilizzo metodologico proposto; non equivalenza dei risultati.','PROJECTS/bridge/ROADMAP.md','Riutilizzare la metodologia INDEX e Bench4B'),('project:window-recorder','project:bridge','proposed_integration','Interfaccia Bridge opzionale, recorder indipendente.','PROJECTS/window-recorder/ROADMAP.md','eventuale interfaccia Bridge opzionale')]
    for a,b,kind,note,p,phrase in curated:
        if a in nodes and b in nodes and p in texts:
            line=next((i for i,l in enumerate(texts[p].splitlines(),1) if phrase in l),None)
            if line:relation(a,b,kind,note,p,line)
            elif strict and COMMIT is None:raise ValueError('Ancora semantica non trovata: '+p)
    cross={p:0 for p in project_ids}
    for e in edges.values():
        a,b=e['source'],e['target']
        if e['kind']=='contains':continue
        for n in (a,b):
            if n in cross:cross[n]+=1
    for p in sorted(project_ids,key=lambda x:(-cross[x],x))[:6]:
        if cross[p]:relation('explore',p,'contains','Ingresso esplorativo: progetto con riferimenti trasversali indicizzati; non priorità o dipendenza.')
    if not any('explore' in key for key in edges if 'home' not in key):
        for p in project_ids[:6]:relation('explore',p,'contains','Ingresso esplorativo.')
    if strict and COMMIT is None and (len(project_ids)!=EXPECTED_PROJECTS or task_ids!=EXPECTED_TASKS):raise ValueError('Disallineamento con conteggio e ID della Control Room al pin.')
    # Index uses stable source order; evidence retains actual direction, while UI can traverse both ways.
    provenance={'repository':WEB,'repository_id':REPO_ID,'commit':PIN,'tree':TREE,'parser_blob':PARSER_BLOB,'adapter_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'sources':dict(sorted(source.used.items())),'projects':len(project_ids),'activities':len(task_ids),'coverage':'Progetti, stati, attività aperte, documenti pubblici delle sezioni e riferimenti Markdown locali; relazioni testuali curate circoscritte.'}
    data={'schema':'sf-des-0.1','synthetic':False,'provenance':provenance,'nodes':list(nodes.values()),'relations':list(edges.values())}
    validate(data)
    return data


def validate(data):
    ids=[n['id'] for n in data['nodes']]; s=set(ids)
    if len(s)!=len(ids) or 'home' not in s:raise ValueError('Identità non valide')
    pairs=set(); adjacent={n:set() for n in s}
    for e in data['relations']:
        a,b=e['source'],e['target'];k=tuple(sorted((a,b)))
        if a not in s or b not in s or a==b or k in pairs or not e['evidence']:raise ValueError('Relazione non valida')
        pairs.add(k);adjacent[a].add(b);adjacent[b].add(a)
    visited={'home'};todo=['home']
    while todo:
        for n in adjacent[todo.pop()]-visited:visited.add(n);todo.append(n)
    if visited!=s:raise ValueError('Nodi irraggiungibili')
    for n in data['nodes']:
        for d in n.get('documents',[]):
            if d['source'] not in data['provenance']['sources'] or d['url']!=source_url(d['source']):raise ValueError('Fonte documento non valida')


def encoded(data):return (json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode('utf-8')


def generate(repo,check=False):
    source=GitSource(repo);parser=load_parser(source);data=build(source,parser)
    payload=encoded(data);second=GitSource(repo);replay=encoded(build(second,load_parser(second)))
    if payload!=replay:raise ValueError('Rigenerazione non deterministica')
    target=ROOT/'graph.json'
    if check:
        if not target.is_file() or target.read_bytes()!=payload:raise ValueError('Indice mancante o non corrispondente')
    else:
        tmp=ROOT/'graph.json.tmp';tmp.write_bytes(payload);os.replace(tmp,target)
    print('SF-A3 INDEX PASS — pinned DES snapshot; not runtime acceptance')
    print('commit:',PIN,'tree:',TREE,'parser:',PARSER_BLOB)
    print('projects:',data['provenance']['projects'],'activities:',data['provenance']['activities'],'nodes:',len(data['nodes']),'relations:',len(data['relations']),'sources:',len(data['provenance']['sources']))
    print('index sha256:',hashlib.sha256(payload).hexdigest())
    print('Deterministic replay: PASS')


def main():
    global COMMIT
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--fetch-public',action='store_true');g.add_argument('--repo',type=Path);ap.add_argument('--commit');ap.add_argument('--check',action='store_true');args=ap.parse_args();COMMIT=args.commit
    try:
        if args.fetch_public:
            with tempfile.TemporaryDirectory(prefix='sf-public-') as td:
                git(td,'init','--quiet');git(td,'remote','add','origin',REMOTE);git(td,'fetch','--quiet','--depth=1','origin',PIN);generate(td,args.check)
        else:generate(args.repo,args.check)
    except (OSError,ValueError,subprocess.CalledProcessError) as e:
        print('SF-A3 BLOCKED:',str(e) if not isinstance(e,subprocess.CalledProcessError) else 'Git ha restituito un errore; verificare rete e disponibilità del pin pubblico.',file=sys.stderr);return 1
    return 0

if __name__=='__main__':raise SystemExit(main())
