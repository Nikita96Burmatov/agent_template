#!/usr/bin/env python3
import json, pathlib, tempfile, unittest
import context as c

class ContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=pathlib.Path(self.tmp.name)
        self.put('harness/policy/policy.json',(c.ROOT/'harness/policy/policy.json').read_text())
        self.put('harness/orchestration/role-skills.json',(c.ROOT/'harness/orchestration/role-skills.json').read_text())
        self.put('harness/orchestration/shared-skills.sha256.json',(c.ROOT/'harness/orchestration/shared-skills.sha256.json').read_text())
        self.task=json.loads((c.ROOT/'harness/policy/task.example.json').read_text())
        self.task['relevant_role_skills']=[]
        self.put('src/a.ts','export const a=1;')
    def put(self,p,s):
        f=self.root/p; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(s); return f
    def journal(self,extra=''):
        self.put('.harness-runs/r1/events.jsonl',json.dumps({'event':'run_start','time':'2026-01-01T00:00:00+00:00','policy':True})+'\n'+extra)
    def test_packet_budget(self):
        self.put('src/large.ts','я'*10000)
        p=c.make_packet(self.root,self.task,['src/a.ts'],['src/large.ts'],4096)
        self.assertEqual(p['omitted_optional'],['src/large.ts']); self.assertLessEqual(len(c.encoded(p)),4096)
        with self.assertRaises(ValueError): c.make_packet(self.root,self.task,['src/large.ts'],[],4096)
    def test_secret_refusal(self):
        self.put('.env','dummy=value')
        with self.assertRaises(ValueError): c.source(self.root,'.env')
        self.put('src/secret.txt','ghp_'+'X'*36)
        with self.assertRaises(ValueError): c.source(self.root,'src/secret.txt')
    def test_symlink_and_traversal(self):
        (self.root/'src/link').symlink_to(self.root/'src/a.ts')
        for p in ('src/link','../a.ts'):
            with self.assertRaises(ValueError): c.source(self.root,p)
    def test_role_skill(self):
        self.task['relevant_role_skills']=['role-reviewer-code-review']
        with self.assertRaises(ValueError): c.make_packet(self.root,self.task,[],[],4096)
    def test_memory_stale(self):
        c.remember(self.root,'d1','decision','Use state module',['src/a.ts'],'review-1')
        self.assertEqual(len(c.retrieve(self.root,'state')),1)
        self.put('src/a.ts','changed')
        self.assertEqual(c.retrieve(self.root,'state'),[])
        self.assertFalse(c.retrieve(self.root,'state',include_stale=True)[0]['fresh'])
    def test_memory_append_only(self):
        c.remember(self.root,'d1','fact','state',['src/a.ts'],'review-1')
        with self.assertRaises(FileExistsError): c.remember(self.root,'d1','fact','replacement',['src/a.ts'],'review-2')
    def test_resume_clean(self):
        self.journal(); c.checkpoint(self.root,'r1','p1','Review plan')
        self.assertEqual(c.resume(self.root,'r1','p1')['status'],'READY_FOR_REVIEW')
    def test_resume_drift(self):
        self.journal(); c.checkpoint(self.root,'r1','p1','Review plan'); self.put('src/a.ts','changed')
        self.assertIn('workspace_sha256',c.resume(self.root,'r1','p1')['differences'])
    def test_resume_evidence_drift(self):
        self.journal(); self.put('.harness-runs/r1/policy/a.json','{}'); c.checkpoint(self.root,'r1','p1','Review plan'); self.put('.harness-runs/r1/policy/a.json','{"changed":true}')
        self.assertIn('evidence_sha256',c.resume(self.root,'r1','p1')['differences'])
    def test_open_task_checkpoint_refused(self):
        self.journal(json.dumps({'event':'task_start','task':'t1','agent':'developer','time':'2026-01-01T00:00:01+00:00','required_checks':[]})+'\n')
        with self.assertRaises(ValueError): c.checkpoint(self.root,'r1','p1','Resume')
    def test_memory_not_policy_diff(self):
        before=c.guard.snapshot(self.root); c.remember(self.root,'d1','fact','state',['src/a.ts'],'review-1')
        self.assertEqual(c.guard.changed(before,c.guard.snapshot(self.root)),[])

if __name__=='__main__': unittest.main()
