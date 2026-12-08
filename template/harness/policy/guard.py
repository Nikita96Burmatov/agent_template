#!/usr/bin/env python3
"""Local policy checks; advisory unless invoked. Python 3.11+, no dependencies."""
import argparse, hashlib, json, os, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
POLICY = pathlib.Path(__file__).with_name('policy.json')
ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}\Z')
IGNORE = {'.git', 'node_modules', '.next', '.harness-runs', '.harness-memory', 'coverage', 'test-results', 'playwright-report', '__pycache__'}
SECRETS = [re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'), re.compile(rb'\b(?:ghp_|github_pat_|sk-proj-|AKIA)[A-Za-z0-9_-]{16,}\b')]
DEP_FIELDS = ('dependencies', 'devDependencies', 'peerDependencies', 'optionalDependencies', 'overrides', 'resolutions')

def identifier(s):
    if not isinstance(s,str) or not ID.fullmatch(s): raise ValueError('invalid identifier')
    return s

def safe_path(s):
    if not isinstance(s,str) or not s or '\\' in s or '\x00' in s: raise ValueError('invalid path')
    p=pathlib.PurePosixPath(s)
    if p.is_absolute() or any(x in ('..','.') for x in s.split('/')) or p.as_posix()!=s: raise ValueError('invalid path: '+s)
    return s

def within(path, prefixes): return any(path==p or path.startswith(p+'/') for p in prefixes)

def read_json(p): return json.loads(pathlib.Path(p).read_text())

def validate_task(t,p):
    for k in ('task_id','run_id'): identifier(t[k])
    role=t['target_agent']; allowed=p['role_write_paths'][role]
    if not isinstance(t['objective'],str) or not t['objective'].strip(): raise ValueError('objective required')
    for key in ('specification_paths','relevant_shared_skills','relevant_role_skills','allowed_paths','acceptance_criteria','required_checks'):
        if not isinstance(t[key],list) or not all(isinstance(x,str) and x.strip() for x in t[key]): raise ValueError('invalid '+key)
    if not isinstance(t['constraints'],dict): raise ValueError('constraints must be an object')
    for s in t['specification_paths']: safe_path(s)
    for s in t['allowed_paths']:
        safe_path(s)
        if not within(s,allowed) or within(s,p['protected_paths']): raise ValueError('role scope denied: '+s)
    for n in t['required_checks']: identifier(n)
    return t

def validate_result(r,t):
    if r['task_id']!=t['task_id'] or r['agent']!=t['target_agent']: raise ValueError('result identity mismatch')
    if r['status'] not in ('PASS','FAIL','BLOCKED'): raise ValueError('invalid status')
    for key in ('changed_files','applied_skills','completed_requirements','checks','findings','blockers'):
        if not isinstance(r[key],list): raise ValueError('invalid '+key)
    for s in r['changed_files']:
        if not within(safe_path(s),t['allowed_paths']): raise ValueError('reported out-of-scope file: '+s)
    if not all(isinstance(s,str) for s in r['applied_skills']+r['completed_requirements']): raise ValueError('invalid skill/requirement list')
    if r['status']=='PASS' and r['blockers']: raise ValueError('PASS with blockers')
    return r

def snapshot(root):
    files={}; findings=[]
    for base,dirs,names in os.walk(root,followlinks=False):
        b=pathlib.Path(base)
        dirs[:]=sorted(d for d in dirs if d not in IGNORE)
        for n in list(dirs)+sorted(names):
            f=b/n; rel=f.relative_to(root).as_posix()
            if f.is_symlink():
                files[rel]='symlink:'+os.readlink(f); findings.append(rel); continue
            if f.is_file():
                h=hashlib.sha256()
                with f.open('rb') as stream:
                    for chunk in iter(lambda:stream.read(1024*1024),b''): h.update(chunk)
                files[rel]=h.hexdigest()
    pkg=root/'package.json'; deps={}
    if pkg.exists() and not pkg.is_symlink():
        data=read_json(pkg); deps={k:data.get(k,{}) for k in DEP_FIELDS}
    return {'files':files,'dependencies':deps,'symlinks':findings}

def changed(before,after): return sorted(k for k in set(before['files'])|set(after['files']) if before['files'].get(k)!=after['files'].get(k))

def scan(root,paths):
    violations=[]
    for s in paths:
        f=root/safe_path(s)
        if f.is_symlink() or not f.is_file(): continue
        if f.name.startswith('.env') and f.name not in ('.env.example','.env.sample','.env.template'): violations.append({'rule':'secret-file','path':s})
        if f.stat().st_size>2*1024*1024: violations.append({'rule':'scan-limit','path':s}); continue
        data=f.read_bytes()
        if any(pattern.search(data) for pattern in SECRETS): violations.append({'rule':'secret-pattern','path':s})
    return violations

def audit(root,before,t,p,approvals=()):
    after=snapshot(root); diff=changed(before,after); v=[]
    for s in diff:
        if not within(s,t['allowed_paths']) or within(s,p['protected_paths']): v.append({'rule':'file-scope','path':s})
        if s in after['symlinks']: v.append({'rule':'symlink','path':s})
    if before['dependencies']!=after['dependencies'] and 'dependency-change' not in approvals: v.append({'rule':'dependency-approval','path':'package.json'})
    if any(within(s,['openspec/specs']) for s in diff) and 'spec-change' not in approvals: v.append({'rule':'spec-approval','path':'openspec/specs'})
    v.extend(scan(root,diff))
    return {'status':'FAIL' if v else 'PASS','changed_files':diff,'violations':v}

def run_dir(run):
    d=ROOT/'.harness-runs'/identifier(run)/'policy'
    d.mkdir(parents=True,exist_ok=True,mode=0o700); return d

def store(p,data):
    with p.open('x') as f: json.dump(data,f,indent=2,ensure_ascii=False)
    p.chmod(0o600)

def approvals_for(d,task):
    return {x['action'] for f in d.glob(task+'.approval.*.json') for x in [read_json(f)]}

def main():
    a=argparse.ArgumentParser(description=__doc__); sub=a.add_subparsers(dest='cmd',required=True)
    for n in ('validate-task','begin','audit','validate-result','approve','command'):
        s=sub.add_parser(n); s.add_argument('task_file');
        if n=='validate-result': s.add_argument('result_file')
        if n=='approve': s.add_argument('action'); s.add_argument('--reference',required=True)
        if n=='command': s.add_argument('name'); s.add_argument('argv',nargs=argparse.REMAINDER)
    x=a.parse_args(); p=read_json(POLICY); t=validate_task(read_json(x.task_file),p); task=t['task_id']; d=run_dir(t['run_id']); base=d/(task+'.baseline.json'); out={'status':'PASS'}
    if x.cmd=='begin':
        required=t['constraints'].get('required_approvals',[])
        if not isinstance(required,list) or any(a not in p['approval_actions'] for a in required): raise ValueError('invalid required approvals')
        if set(required)-approvals_for(d,task): raise ValueError('required approval missing')
        store(base,{'task':t,'snapshot':snapshot(ROOT)})
    elif x.cmd=='audit':
        b=read_json(base)
        if b['task']!=t: raise ValueError('task contract changed since begin')
        out=audit(ROOT,b['snapshot'],t,p,approvals_for(d,task))
        # Unique evidence per attempt; task IDs must be fresh for retries.
        store(d/(task+'.audit.json'),out)
    elif x.cmd=='validate-result':
        r=validate_result(read_json(x.result_file),t)
        evidence=read_json(d/(task+'.audit.json'))
        if sorted(set(r['changed_files']))!=evidence['changed_files']: raise ValueError('reported files differ from audit')
        if r['status']=='PASS' and evidence['status']!='PASS': raise ValueError('PASS with policy violations')
        store(d/(task+'.result.json'),{'status':r['status'],'task_id':task})
    elif x.cmd=='approve':
        if x.action not in p['approval_actions'] or not x.reference.strip(): raise ValueError('invalid approval')
        # This is a human approval reference asserted by parent, not authenticated consent.
        store(d/(task+'.approval.'+x.action+'.json'),{'action':x.action,'reference':x.reference})
    elif x.cmd=='command':
        argv=x.argv[1:] if x.argv and x.argv[0]=='--' else x.argv
        if p['approved_check_commands'].get(x.name)!=argv: raise ValueError('command denied: not an exact allowlist match')
        out['argv']=argv
    print(json.dumps(out,ensure_ascii=False,indent=2)); return int(out['status']!='PASS')
if __name__=='__main__':
    try: sys.exit(main())
    except (ValueError,OSError,KeyError,TypeError) as e: print('Policy check failed: '+str(e),file=sys.stderr); sys.exit(2)
