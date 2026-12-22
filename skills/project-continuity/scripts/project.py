"""Named private GitHub projects. No stored credentials or project catalog."""
import shlex, argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path, PureWindowsPath

home=Path.home()
scripts=Path(__file__).resolve().parent
env=dict(os.environ,GH_PROMPT_DISABLED='1',GIT_TERMINAL_PROMPT='0',GIT_OPTIONAL_LOCKS='0',GH_HOST='github.com')
def require(ok,msg):
    if not ok: raise SystemExit(msg)

def run(*cmd,cwd=None):
    r=subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,text=True,encoding='utf8',errors='replace')
    require(r.returncode==0,r.stderr.strip() or 'Command failed')
    return r.stdout.strip()

def slug(name):
    value='-'.join(name.strip().lower().split())
    require(re.fullmatch('[a-z0-9][a-z0-9_.-]{0,89}',value) and not value.endswith(('.','.git'))
            and not PureWindowsPath(value).is_reserved() and value not in ('overlord-codex-community',),
            'Use a portable project name, excluding the organization and personal repositories')
    return value

def check(root):
    def git(*args):return run('git',*args,cwd=root)
    require(Path(git('rev-parse','--show-toplevel')).resolve()==root.resolve(),'Use the project root')
    branch=git('symbolic-ref','--short','HEAD')
    ref='refs/heads/'+branch
    require(git('rev-parse','--symbolic-full-name','@{u}')=='refs/remotes/origin/'+branch,'Confirm tracking branch')
    tip=git('ls-remote','--exit-code','origin',ref).split()[0]
    state='current' if tip==git('rev-parse','HEAD') else 'different'
    if git('status','--porcelain'):state+=' + local edits'
    print(branch,state,tip[:12])

def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['check','find','start','resume'])
    p.add_argument('name',nargs='?')
    p.add_argument('--folder',type=Path)
    p.add_argument('--branch',default='main')
    p.add_argument('--create-private',action='store_true')
    a=p.parse_args()
    if a.action=='check':
        check(Path.cwd());return
    require(a.name,'Specify a project')
    name=slug(a.name)
    gh=shutil.which('gh')
    require(gh and Path(gh).is_file(),'Install GitHub CLI and sign in, or use GitHub Desktop manually')
    owner=run(gh,'api','user','--jq','.login')
    require(re.fullmatch('[a-zA-Z0-9-]+',owner),'Check GitHub account')
    repo=owner+'/'+name
    root=(a.folder or home/'Documents/Codex/Projects'/owner/name).absolute()
    require(root.resolve()==root,'Use an unlinked project directory')
    if not root.exists():
        require(not any((p/'.git').exists() for p in root.parents),'Choose a folder outside other repositories')
    if a.action=='start':
        require(a.create_private and not root.exists() and a.branch=='main','Need --create-private, new directory and main')
        run(gh,'repo','create',repo,'--private')
    meta=json.loads(run(gh,'repo','view',repo,'--json','visibility,nameWithOwner'))
    require(meta['visibility']=='PRIVATE' and meta['nameWithOwner'].lower()==repo.lower(),'Expected exact private repository')
    url='https://github.com/'+repo+'.git'
    print(repo,root,flush=True)
    if a.action=='find':return
    run('git','check-ref-format','--branch',a.branch)
    helper='!'+shlex.quote(Path(gh).as_posix())+' auth git-credential'
    key='credential.https://github.com.helper'
    fresh=not root.exists()
    if fresh:
        root.parent.mkdir(parents=True,exist_ok=True)
        root.mkdir()
        run('git','init','-b',a.branch,cwd=root)
        run('git','remote','add','origin',url,cwd=root)
        for value in ('',helper):run('git','config','--local','--add',key,value,cwd=root)
    def git(*args):return run('git',*args,cwd=root)
    require(Path(git('rev-parse','--show-toplevel')).resolve()==root and
            git('remote','get-url','origin').lower()==url.lower() and
            git('branch','--show-current')==a.branch,'Wrong folder, remote or branch')
    if a.action=='start':
        require(fresh,'Folder already exists')
        (root/'FEATURE_MAP.md').write_text('# Feature map\n\n| Feature | Purpose | Navigation | Source | Dependencies | Verification |\n|---|---|---|---|---|---|\n',encoding='utf8')
        print('Private repository ready. Review initial project files before committing or pushing.')
        return
    if fresh:
        git('fetch','--no-tags','origin','refs/heads/'+a.branch+':refs/remotes/origin/'+a.branch)
        run(sys.executable,scripts/'handoff.py','preflight',cwd=root)
        git('switch','-c',a.branch,'--track','origin/'+a.branch)
    subprocess.run([sys.executable,scripts/'handoff.py','resume'],cwd=root,env=env,check=True)
    check(root)

if __name__=='__main__':main()
