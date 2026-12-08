#!/usr/bin/env python3
import hashlib,json,pathlib,sys,tomllib
r=pathlib.Path(__file__).resolve().parent.parent
errors=[]
try:
 c=tomllib.loads((r/'.codex/config.toml').read_text()); assert c['agents']['enabled'] is True
 for name in ('specification','architect','developer','testing','reviewer','devops'):
  a=tomllib.loads((r/f'.codex/agents/{name}.toml').read_text()); assert a['name']==name and a['description'] and a['developer_instructions']
 for path,digest in json.loads((r/'harness/orchestration/shared-skills.sha256.json').read_text()).items():
  p=r/path
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=digest: errors.append('Changed/missing: '+path)
 for name in ('initialization','feature','bugfix','refactoring','infrastructure'):
  assert (r/f'harness/orchestration/workflows/{name}.md').is_file(),name
except Exception as exc: errors.append(str(exc) or 'configuration assertion failed')
try:
 registry=json.loads((r/'harness/orchestration/role-skills.json').read_text())
 assert set(registry)=={'orchestrator','specification','architect','developer','testing','reviewer','devops'}
 names=[n for ns in registry.values() for n in ns]
 assert len(names)==len(set(names))==30
 for name in names:
  p=r/'.agents/skills'/name/'SKILL.md'
  assert p.is_file() and ('name: '+name+'\n') in p.read_text(),name
 shared=json.loads((r/'harness/orchestration/shared-skills.sha256.json').read_text())
 count=sum(path.endswith('/SKILL.md') and path.count('/')==3 for path in shared)
 assert count==49,count
 print('Bundled shared skills:',count)
 print('Role skills:',len(names))
except Exception as exc: errors.append(str(exc) or 'role registry assertion failed')
for name in ('observe.py','test_observe.py','README.md'):
 p=r/'harness/observability'/name
 if not p.is_file(): errors.append('Missing observability file: '+name)
 elif name.endswith('.py'):
  try: compile(p.read_text(),str(p),'exec')
  except SyntaxError as exc: errors.append(str(exc))
for name in ('guard.py','test_guard.py','policy.json','README.md','task.example.json','result.example.json'):
 p=r/'harness/policy'/name
 try:
  if name.endswith('.py'): compile(p.read_text(),str(p),'exec')
  elif name.endswith('.json'): json.loads(p.read_text())
  else: assert p.is_file(), name
 except Exception as exc: errors.append('Policy file '+name+': '+str(exc))
for name in ('context.py','test_context.py','README.md'):
 p=r/'harness/context'/name
 try:
  if name.endswith('.py'): compile(p.read_text(),str(p),'exec')
  else: assert p.is_file(), name
 except Exception as exc: errors.append('Context file '+name+': '+str(exc))
for name in ('engine.py','test_engine.py','feature.example.json','README.md'):
 p=r/'harness/engine'/name
 try:
  if name.endswith('.py'): compile(p.read_text(),str(p),'exec')
  elif name.endswith('.json'): json.loads(p.read_text())
  else: assert p.is_file(), name
 except Exception as exc: errors.append('Engine file '+name+': '+str(exc))
print('Static verification:', 'FAIL' if errors else 'PASS')
for error in errors: print(error)
print('Runtime delegation and app checks require actual Codex and project dependencies.')
sys.exit(bool(errors))
