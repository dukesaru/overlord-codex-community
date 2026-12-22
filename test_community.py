"""Integration tests. Only disposable user homes are modified."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    a, b = [Path(d).resolve() / n for n in ('User One', 'User Two')]
    def run(home, *args, ok=True):
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
        p = subprocess.run([sys.executable, '-I', '-B', *args], env=env, cwd=root,
                           capture_output=True, text=True)
        if (p.returncode == 0) != ok:
            raise AssertionError(p.stderr + p.stdout)
        return p.stdout
    for home in (a,b):
        home.mkdir()
        assert Path(run(home,'-c','from pathlib import Path;print(Path.home())').strip()).resolve()==home
    def cmd(*args,**kwargs):
        return run(a,'install.py',*args,**kwargs)
    cmd('preview')
    assert not list(a.iterdir())
    foreign = a/'.codex/agents/ad_art.toml'
    foreign.parent.mkdir(parents=True)
    foreign.write_bytes(b'private')
    cmd('install',ok=False)
    assert foreign.read_bytes()==b'private' and not (a/'.agents').exists()
    foreign.unlink()
    cmd('install')
    cmd('install')
    cmd('verify')
    run(b,'install.py','install')
    ledger = '.agents/skills/universal-project-memory/scripts/ledger.py'
    args=['demo','state','now']
    run(a,a/ledger,*args,'--put','private-example')
    assert 'private-example' in run(a,a/ledger,*args)
    assert 'private-example' not in run(b,b/ledger,*args)
    saved=foreign.read_bytes()
    foreign.write_bytes(b'edited')
    cmd('remove',ok=False)
    assert foreign.read_bytes()==b'edited'
    foreign.write_bytes(saved)
    cmd('remove')
    assert not foreign.exists() and (a/'.overlord-community/ledger.sqlite3').exists()
    cmd('install')
    print('PASS preview, conflicts, repeat install, verification, separate memory, edit protection, removal and reinstall')
