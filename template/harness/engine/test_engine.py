#!/usr/bin/env python3
import copy, os, pathlib, shutil, tempfile, unittest
import engine as e

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=pathlib.Path(self.tmp.name)
        for rel in ('harness/context','harness/policy','harness/observability','harness/orchestration'):
            shutil.copytree(e.ROOT/rel,self.root/rel,ignore=shutil.ignore_patterns('__pycache__'))
        (self.root/'AGENTS.md').write_text('test instructions')
        # Real subprocess, deliberately synthetic executable; not a frontend test.
        bin=self.root/'bin'; bin.mkdir(); npm=bin/'npm'; npm.write_text('#!/bin/sh\nexit 0\n'); npm.chmod(0o755)
        old=os.environ['PATH']; os.environ['PATH']=str(bin)+os.pathsep+old; self.addCleanup(os.environ.__setitem__,'PATH',old)
        self.calls=[]
        self.engine=e.Engine(self.root,'r1',self.adapter)
        self.plan={'run_id':'r1','workflow':'feature','nodes':[self.node('review')]}
    def node(self,id,depends=(),write=False):
        return {'id':id,'depends_on':list(depends),'max_attempts':2,'timeout_seconds':10,'task':{'target_agent':'developer' if write else 'reviewer','objective':'Synthetic test stage','specification_paths':[],'relevant_shared_skills':[],'relevant_role_skills':[],'allowed_paths':['src'] if write else [],'constraints':{'required_approvals':['implementation'] if write else []},'acceptance_criteria':['Synthetic outcome'],'required_checks':['typecheck']}}
    def adapter(self,root,t,packet,timeout,d):
        self.calls.append(t['task_id']); return {'status':'PASS','applied_skills':[],'findings':[],'blockers':[]}
    def test_dag_and_completion(self):
        self.plan['nodes']=[self.node('second',['first']),self.node('first')]; self.engine.init(self.plan)
        for _ in range(3): s=self.engine.step()
        self.assertEqual(s['status'],'PASS'); self.assertEqual(self.calls,['first-a1','second-a1'])
    def test_cycle(self):
        self.plan['nodes']=[self.node('a',['b']),self.node('b',['a'])]
        with self.assertRaises(ValueError): self.engine.init(self.plan)
    def test_approval_and_resume(self):
        self.plan['nodes']=[self.node('dev',write=True)]; self.engine.init(self.plan)
        self.assertEqual(self.engine.step()['status'],'WAITING_APPROVAL'); self.assertFalse(self.calls)
        self.engine.approve('dev','implementation','synthetic-test-approval'); self.engine.step()
        self.assertEqual(self.engine.step()['status'],'PASS')
    def test_drift(self):
        self.engine.init(self.plan); (self.root/'AGENTS.md').write_text('changed')
        with self.assertRaises(ValueError): self.engine.step()
    def test_retry(self):
        def adapter(*args):
            r=self.adapter(*args)
            if len(self.calls)==1:r['status']='FAIL'
            return r
        self.engine.adapter=adapter; self.engine.init(self.plan)
        self.assertEqual(self.engine.step()['nodes']['review']['status'],'PENDING'); self.engine.step()
        self.assertEqual(self.engine.step()['status'],'PASS'); self.assertEqual(self.calls,['review-a1','review-a2'])
    def test_policy_violation(self):
        def adapter(*args):
            (self.root/'AGENTS.md').write_text('unauthorized change'); return self.adapter(*args)
        self.engine.adapter=adapter; self.engine.init(self.plan)
        self.assertEqual(self.engine.step()['status'],'BLOCKED')
    def test_interruption(self):
        s=self.engine.init(self.plan); s['status']='RUNNING'; self.engine.save(s)
        with self.assertRaises(ValueError): self.engine.step()
    def test_timeout(self):
        with self.assertRaises(TimeoutError): e.process(['sleep','3'],self.root,0.05)
    def test_failed_check(self):
        (self.root/'bin/npm').write_text('#!/bin/sh\nexit 1\n'); self.engine.init(self.plan)
        self.assertEqual(self.engine.step()['status'],'BLOCKED')
    def test_missing_approval_policy(self):
        self.plan['nodes']=[self.node('dev',write=True)]; self.plan['nodes'][0]['task']['constraints']['required_approvals']=[]
        with self.assertRaises(ValueError): self.engine.init(self.plan)

if __name__=='__main__': unittest.main()
