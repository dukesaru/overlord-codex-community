"""End-to-end checks of the public CLI with an isolated, disposable application."""
from pathlib import Path
import tempfile, subprocess,sys,json,unittest
class Verification(unittest.TestCase):
 def setUp(self):
    temp=tempfile.TemporaryDirectory()
    self.addCleanup(temp.cleanup)
    self.root=Path(temp.name)
    self.map=self.root/'FEATURE_MAP.md'
    self.map.write_text('| Feature | Purpose | Navigation | Source | Dependencies | Verification |\n|---|---|---|---|---|---|\n| Double | Scale | CLI | app.py | Python | 3 yields 6 |\n')
    self.app=self.root/'app.py'
    self.app.write_text('import sys\nprint(int(sys.argv[1])+2)')
    self.p=dict(lead='author',risk='routine',delegated=False,architecture='Python CLI',audit='Exercise zero as well',tasks=[dict(owner='author',feature='Double',criterion='3 yields 6',workflow='app.py 3',files=['app.py'])])
 def cli(self,stage,code=0):
    record=self.root/'record.json'
    record.write_text(json.dumps(self.p))
    r=subprocess.run([sys.executable,str(Path(__file__).with_name('verify.py')),stage,self.root,record],capture_output=True,text=True)
    self.assertEqual(r.returncode,code,r.stderr+r.stdout)
    if code==1:self.assertIn('BLOCKED:',r.stderr)
    return r.stdout.strip()
 def exercise(self):
    self.cli('plan')
    def run(n):return subprocess.check_output([sys.executable,self.app,str(n)],text=True).strip()
    self.assertEqual(run(3),'5')
    self.app.write_text(self.app.read_text(encoding='utf-8').replace('+2','*2'))
    stamp=self.cli('stamp')
    actual=[run(3),run(0)]
    self.assertEqual(actual,['6','0'])
    (self.root/'proof').write_text(str(actual))
    self.p.update(stamp=stamp,results=[dict(criterion='3 yields 6',status='pass',actual='6',evidence='proof')],regression='zero yields zero',integrated='proof',lead_verdict='pass')
 def test_repair_then_stale(self):
    self.exercise()
    self.cli('check')
    self.app.write_text('print(0)')
    self.cli('check',1)
 def test_missing_and_failed(self):
    self.exercise()
    self.p['results'][0]['status']='fail'
    self.cli('check',1)
    self.p['results'][0]['status']='pass'
    (self.root/'proof').unlink()
    self.cli('check',1)
 def test_map_and_ownership(self):
    self.cli('map')
    original=self.map.read_text(encoding='utf-8')
    self.map.write_text(original.replace('app.py','.'))
    self.cli('map')
    self.map.write_text(original)
    self.p['tasks'].append(dict(self.p['tasks'][0],owner='second'))
    self.cli('plan',1)
    self.map.write_text(self.map.read_text(encoding='utf-8').replace('app.py','missing.py'))
    self.cli('map',1)
 def test_review_and_escalation(self):
    self.p.update(risk='critical',delegated=True)
    self.exercise()
    self.cli('check',1)
    (self.root/'review').write_text('fixture only')
    self.p.update(reviewer=' AUTHOR ',review_result='pass',review='review')
    self.cli('check',1)
    self.p.update(reviewer='separate')
    self.assertIn('SIGN-OFF',self.cli('check',2))
 def test_delegation(self):
    self.p.update(delegated=True)
    self.exercise()
    self.cli('check',1)
    self.p.update(delegated=False)
    self.cli('check',1)
if __name__=='__main__': unittest.main(verbosity=2)
