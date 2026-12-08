import json, pathlib, tempfile, unittest, sys, subprocess, shutil
import guard
class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=pathlib.Path(self.tmp.name); self.p=guard.read_json(guard.POLICY)
        self.t=dict(run_id='demo',task_id='dev1',target_agent='developer',objective='implement',specification_paths=[],relevant_shared_skills=[],relevant_role_skills=[],allowed_paths=['src','package.json'],constraints={},acceptance_criteria=['works'],required_checks=[])
        (self.root/'src').mkdir(); (self.root/'src/a.ts').write_text('old'); self.before=guard.snapshot(self.root)
    def tearDown(self): self.tmp.cleanup()
    def audit(self,approvals=()): return guard.audit(self.root,self.before,self.t,self.p,approvals)
    def test_valid_scope(self):
        guard.validate_task(self.t,self.p); (self.root/'src/a.ts').write_text('new'); self.assertEqual(self.audit()['status'],'PASS')
    def test_outside_scope(self):
        (self.root/'outside').write_text('new'); self.assertEqual(self.audit()['violations'][0]['rule'],'file-scope')
    def test_traversal(self):
        self.t['allowed_paths']=['src/../harness']; self.assertRaises(ValueError,guard.validate_task,self.t,self.p)
    def test_reviewer(self):
        self.t['target_agent']='reviewer'; self.assertRaises(ValueError,guard.validate_task,self.t,self.p)
    def test_dependency(self):
        (self.root/'package.json').write_text('{"dependencies":{"new":"1"}}'); self.assertEqual(self.audit()['status'],'FAIL'); self.assertEqual(self.audit(['dependency-change'])['status'],'PASS')
    def test_secret(self):
        (self.root/'src/a.ts').write_text('ghp_'+'a'*36); r=self.audit(); self.assertEqual(r['violations'][0]['rule'],'secret-pattern'); self.assertNotIn('ghp_',json.dumps(r))
    def test_symlink(self):
        (self.root/'src/link').symlink_to('/tmp'); self.assertIn('symlink',[x['rule'] for x in self.audit()['violations']])
    def test_deleted(self):
        (self.root/'src/a.ts').unlink(); self.assertEqual(self.audit()['changed_files'],['src/a.ts'])
    def test_result(self):
        r=dict(task_id='dev1',agent='developer',status='PASS',changed_files=['src/a.ts'],applied_skills=[],completed_requirements=[],checks=[],findings=[],blockers=['missing']); self.assertRaises(ValueError,guard.validate_result,r,self.t)
    def test_cli_integration(self):
        p=self.root/'harness/policy'; p.mkdir(parents=True)
        for n in ('guard.py','policy.json'): shutil.copy(pathlib.Path(__file__).with_name(n),p/n)
        obs=self.root/'harness/observability'; obs.mkdir(); shutil.copy(pathlib.Path(__file__).parents[1]/'observability/observe.py',obs/'observe.py')
        d=self.root/'.harness-runs/demo'; d.mkdir(parents=True); t=d/'task.json'; t.write_text(json.dumps(self.t))
        def call(script,*args,code=0):
            r=subprocess.run([sys.executable,str(script),*map(str,args)],capture_output=True,text=True); self.assertEqual(r.returncode,code,r.stdout+r.stderr)
        o=obs/'observe.py'; g=p/'guard.py'; call(o,'demo','start','--workflow','feature','--policy'); call(o,'demo','task-start','dev1','developer'); call(o,'demo','task-end','dev1','PASS',code=2)
        call(g,'begin',t); (self.root/'src/a.ts').write_text('new'); call(g,'audit',t)
        r=d/'result.json'; r.write_text(json.dumps(dict(task_id='dev1',agent='developer',status='PASS',changed_files=['src/a.ts'],applied_skills=[],completed_requirements=[],checks=[],findings=[],blockers=[])))
        call(g,'validate-result',t,r); call(o,'demo','check','dev1','test','--',sys.executable,'-c','pass',code=2); call(o,'demo','task-end','dev1','PASS')
    def test_approval_required(self):
        p=self.root/'harness/policy'; p.mkdir(parents=True)
        for n in ('guard.py','policy.json'): shutil.copy(pathlib.Path(__file__).with_name(n),p/n)
        self.t['constraints']['required_approvals']=['implementation']; t=self.root/'task.json'; t.write_text(json.dumps(self.t))
        def call(*args): return subprocess.run([sys.executable,str(p/'guard.py'),*map(str,args)],capture_output=True).returncode
        self.assertEqual(call('begin',t),2); self.assertEqual(call('approve',t,'implementation','--reference','user-turn-1'),0); self.assertEqual(call('begin',t),0)
if __name__=='__main__': unittest.main()
