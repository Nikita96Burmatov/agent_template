import unittest, tempfile, pathlib, subprocess, sys, json, shutil
class ObserveTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=pathlib.Path(self.tmp.name); p=self.root/'harness/observability'; p.mkdir(parents=True); self.script=p/'observe.py'; shutil.copy(pathlib.Path(__file__).with_name('observe.py'),self.script)
    def tearDown(self): self.tmp.cleanup()
    def call(self,*args,code=0):
        r=subprocess.run([sys.executable,str(self.script),'test',*args],capture_output=True,text=True); self.assertEqual(r.returncode,code,r.stdout+r.stderr); return r.stdout
    def test_success(self):
        self.call('start','--workflow','feature'); self.call('task-start','a','testing','--required-check','unit'); self.call('task-end','a','PASS',code=2); self.call('check','a','unit','--',sys.executable,'-c','pass'); self.call('task-end','a','PASS','--skill','role-testing-test-design'); self.call('finish','PASS'); r=json.loads(self.call('report')); self.assertEqual(r['command_passes'],1); self.assertIsNone(r['token_totals_reported']); self.assertEqual(r['integrity_errors'],[])
    def test_failure_retry(self):
        self.call('start','--workflow','bugfix'); self.call('task-start','a','developer','--required-check','unit'); self.call('check','a','unit','--',sys.executable,'-c','raise SystemExit(3)',code=3); self.call('task-end','a','PASS',code=2); self.call('task-end','a','FAIL'); self.call('finish','PASS',code=2); self.call('task-start','b','developer','--retry-of','a','--required-check','unit'); self.call('check','b','unit','--',sys.executable,'-c','pass'); self.call('task-end','b','PASS'); self.call('finish','PASS'); self.assertEqual(json.loads(self.call('report'))['retries'],1)
    def test_no_evidence(self):
        self.call('start','--workflow','feature'); self.call('finish','PASS',code=2); self.call('task-start','a','architect'); self.call('task-end','a','PASS'); self.call('finish','PASS',code=2); self.call('finish','BLOCKED'); self.call('report',code=1)
    def test_requirement(self):
        self.call('start','--workflow','feature'); self.call('task-start','a','testing'); self.call('check','a','unit','--',sys.executable,'-c','pass'); self.call('task-end','a','PASS'); self.call('requirement','REQ1','NOT_RUN','--evidence','missing'); self.call('finish','PASS',code=2); self.call('requirement','REQ1','PASS','--evidence','unit'); self.call('usage','--input-tokens','10','--output-tokens','2','--source','manual-provider-export'); self.call('finish','PASS'); self.assertEqual(json.loads(self.call('report'))['token_totals_reported']['input_tokens'],10)
if __name__=='__main__': unittest.main()
