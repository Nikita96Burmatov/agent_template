#!/usr/bin/env python3
"""Local append-only (by convention) execution evidence. Python 3.11+, no dependencies."""
import argparse, datetime, json, pathlib, re, subprocess, sys, time
ROOT=pathlib.Path(__file__).resolve().parents[2]
ROLES={'orchestrator','specification','architect','developer','testing','reviewer','devops'}
ID=re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}\Z')
def valid(s):
    if not ID.fullmatch(s): raise ValueError('Invalid identifier: '+s)
    return s

def path(run): return ROOT/'.harness-runs'/valid(run)/'events.jsonl'
def load(run):
    p=path(run)
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]
def emit(run, kind, **data):
    p=path(run); p.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    event=dict(version=1,run=run,event=kind,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),**data)
    import os
    fd=os.open(p,os.O_WRONLY|os.O_APPEND|os.O_CREAT,0o600)
    with os.fdopen(fd,'a') as f: f.write(json.dumps(event,ensure_ascii=False)+'\n')
    return event

def report(events):
    tasks={}; checks=[]; usage=[]; retries=0; requirements={}; applied=set(); errors=[]; started=False; finished=None
    for e in events:
        k=e['event']; t=e.get('task')
        if k=='run_start':
            if started: errors.append('duplicate run_start')
            started=True
        elif not started or finished is not None: errors.append('event outside active run: '+k)
        if k=='task_start':
            if t in tasks: errors.append('duplicate task: '+t)
            tasks[t]={'agent':e['agent'],'start':e['time'],'status':'OPEN','required_checks':e['required_checks']}
            retries+=int(e.get('retry_of') is not None)
            if e.get('retry_of') and (e['retry_of'] not in tasks or tasks[e['retry_of']]['status'] not in ('FAIL','BLOCKED')): errors.append('invalid retry: '+t)
        elif k=='task_end':
            if t not in tasks or tasks[t]['status']!='OPEN': errors.append('invalid task_end: '+t); continue
            a=tasks[t]; a['status']=e['status']; a['duration_seconds']=(datetime.datetime.fromisoformat(e['time'])-datetime.datetime.fromisoformat(a['start'])).total_seconds(); applied.update(e['skills'])
        elif k=='check':
            checks.append(e)
            if t not in tasks or tasks[t]['status']!='OPEN': errors.append('check outside open task: '+str(t))
        elif k=='usage': usage.append(e)
        elif k=='requirement': requirements[e['requirement']]=e
        elif k=='run_end': finished=e['status']
    for t,a in tasks.items():
        latest={e['name']:e for e in checks if e['task']==t}
        missing=[n for n in a['required_checks'] if n not in latest or latest[n]['exit_code']!=0]
        a['missing_or_failed_checks']=missing
        if a['status']=='PASS' and missing: errors.append('PASS without required evidence: '+t)
    # Supersede failed attempts only with an explicitly linked successful retry.
    superseded={e['retry_of'] for e in events if e['event']=='task_start' and e.get('retry_of') and tasks[e['task']]['status']=='PASS'}
    unresolved=[t for t,a in tasks.items() if a['status']!='PASS' and t not in superseded]
    if finished=='PASS' and (unresolved or not tasks): errors.append('run PASS with unresolved or absent tasks')
    verified=sum(e['status']=='PASS' for e in requirements.values())
    if finished=='PASS' and any(e['status']!='PASS' for e in requirements.values()): errors.append('run PASS with unverified requirements')
    if finished=='PASS' and not checks: errors.append('run PASS without command evidence')
    return {'policy_required':bool(events and events[0].get('policy')), 'policy_violations':[e for e in events if e['event']=='policy_violation'], 'run_status':finished or 'OPEN','integrity_errors':errors,'tasks':tasks,'unresolved_tasks':unresolved,'retries':retries,'command_checks':len(checks),'command_passes':sum(e['exit_code']==0 for e in checks),'self_reported_skills':sorted(applied),'requirements_reported':len(requirements),'requirements_pass_reported':verified,'requirements':requirements,'usage_reported':usage,'token_totals_reported':{k:sum(e[k] for e in usage) for k in ('input_tokens','output_tokens')} if usage else None,'evidence_note':'Command exit codes measured locally; role, skill, requirement and usage events are reported, not independently verified. No inferred tokens.'}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('run',type=valid); sub=p.add_subparsers(dest='action',required=True)
    s=sub.add_parser('start'); s.add_argument('--workflow',required=True); s.add_argument('--policy',action='store_true')
    s=sub.add_parser('task-start'); s.add_argument('task',type=valid); s.add_argument('agent',choices=sorted(ROLES)); s.add_argument('--required-check',action='append',default=[]); s.add_argument('--retry-of',type=valid)
    s=sub.add_parser('task-end'); s.add_argument('task',type=valid); s.add_argument('status',choices=['PASS','FAIL','BLOCKED']); s.add_argument('--skill',action='append',default=[])
    s=sub.add_parser('check'); s.add_argument('task',type=valid); s.add_argument('name',type=valid); s.add_argument('command',nargs=argparse.REMAINDER)
    s=sub.add_parser('requirement'); s.add_argument('requirement',type=valid); s.add_argument('status',choices=['PASS','FAIL','NOT_RUN']); s.add_argument('--evidence',required=True)
    s=sub.add_parser('usage'); s.add_argument('--input-tokens',type=int,required=True); s.add_argument('--output-tokens',type=int,required=True); s.add_argument('--source',required=True)
    s=sub.add_parser('finish'); s.add_argument('status',choices=['PASS','FAIL','BLOCKED'])
    sub.add_parser('report'); a=p.parse_args(); run=a.run; action=a.action
    if action=='start':
        if path(run).exists(): raise ValueError('run already exists')
        emit(run,'run_start',workflow=a.workflow,policy=a.policy); return 0
    events=load(run); r=report(events)
    if action=='report': print(json.dumps(r,indent=2,ensure_ascii=False)); return int(bool(r['integrity_errors']) or r['run_status'] in ('FAIL','BLOCKED'))
    if r['run_status']!='OPEN' or r['integrity_errors']: raise ValueError('run closed or invalid')
    if action=='task-start':
        if a.task in r['tasks']: raise ValueError('task already exists')
        if a.retry_of and (a.retry_of not in r['tasks'] or r['tasks'][a.retry_of]['status'] not in ('FAIL','BLOCKED')): raise ValueError('retry requires failed prior task')
        emit(run,'task_start',task=a.task,agent=a.agent,required_checks=a.required_check,retry_of=a.retry_of)
    elif action in ('check','task-end'):
        if a.task not in r['tasks'] or r['tasks'][a.task]['status']!='OPEN': raise ValueError('task is not open')
        if action=='task-end':
            if a.status=='PASS' and events[0].get('policy'):
                proof=ROOT/'.harness-runs'/run/'policy'/(a.task+'.audit.json')
                result=proof.with_name(a.task+'.result.json')
                if not proof.is_file() or json.loads(proof.read_text()).get('status')!='PASS' or not result.is_file() or json.loads(result.read_text()).get('status')!='PASS': raise ValueError('policy audit/result missing or failed')
            if a.status=='PASS' and r['tasks'][a.task]['missing_or_failed_checks']: raise ValueError('required checks missing or failed')
            emit(run,'task_end',task=a.task,status=a.status,skills=a.skill)
        else:
            cmd=a.command; cmd=cmd[1:] if cmd and cmd[0]=='--' else cmd
            if not cmd: raise ValueError('command required')
            if events[0].get('policy'):
                policy=json.loads((ROOT/'harness/policy/policy.json').read_text())
                if policy['approved_check_commands'].get(a.name)!=cmd:
                    emit(run,'policy_violation',task=a.task,rule='command-allowlist',name=a.name)
                    return 2
            start=time.monotonic()
            try: code=subprocess.run(cmd,cwd=ROOT).returncode
            except OSError: code=127
            emit(run,'check',task=a.task,name=a.name,exit_code=code,duration_seconds=round(time.monotonic()-start,6),executable=pathlib.Path(cmd[0]).name)
            return code if 0<=code<=255 else 1
    elif action=='requirement': emit(run,'requirement',requirement=a.requirement,status=a.status,evidence=a.evidence)
    elif action=='usage':
        if min(a.input_tokens,a.output_tokens)<0: raise ValueError('negative tokens')
        emit(run,'usage',input_tokens=a.input_tokens,output_tokens=a.output_tokens,source=a.source)
    elif action=='finish':
        if a.status=='PASS' and (r['unresolved_tasks'] or not r['tasks'] or not r['command_checks'] or r['requirements_reported']!=r['requirements_pass_reported']): raise ValueError('unresolved tasks or missing evidence')
        emit(run,'run_end',status=a.status)
    return 0
if __name__=='__main__':
    try: sys.exit(main())
    except (ValueError,OSError,KeyError) as e: print(str(e),file=sys.stderr); sys.exit(2)
