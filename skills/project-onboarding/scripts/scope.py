"""Summarize selected files, compare a prior scope, or save a verified private copy."""
import argparse, hashlib, json, os, shutil
from pathlib import Path
os.umask(0o077)
p=argparse.ArgumentParser()
p.add_argument('root',type=Path)
p.add_argument('paths',nargs='*')
g=p.add_mutually_exclusive_group()
g.add_argument('--snapshot',type=Path)
g.add_argument('--compare',type=Path)
a=p.parse_args()
root=a.root.resolve(strict=True)
if not root.is_dir():p.error('Expected a directory')
old={}
if a.compare:
    data=json.loads(a.compare.read_text(encoding='utf-8'))
    if data['root']!=str(root):p.error('Different source root')
    old=data['files']
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as src:
        for block in iter(lambda:src.read(1048576),b''):h.update(block)
    return h.hexdigest()
def checked(name):
    r=Path(name)
    if r.is_absolute() or '..' in r.parts or not r.parts:p.error('Use relative files inside root')
    f=root
    for part in r.parts:
        n=part.lower()
        if n.startswith('.') or n in ('node_modules','id_rsa','id_ed25519') or any(x in n for x in ('credential','secret','password','.pem','.key','.p12','.pfx')):
            p.error('Excluded path')
        f=f/part
        if f.is_symlink():p.error('Symlinks excluded')
    if f.resolve()!=f:p.error('Source path changed')
    return f
files={}
missing=[]
for name in sorted(set(old)|set(a.paths)):
    src=checked(name)
    if not src.exists() and name in old:missing.append(name);continue
    if not src.is_file():p.error('Select regular files only')
    files[str(src.relative_to(root))]=digest(src)
if not files and not missing:p.error('Select reviewed files')
if a.snapshot:
    dest=a.snapshot.resolve()
    if dest==root or root in dest.parents or dest.exists() or a.snapshot.is_symlink():p.error('Choose a new external location')
    if sum((root/n).stat().st_size for n in files)>=shutil.disk_usage(dest.parent).free:p.error('Insufficient space')
    dest.mkdir()
    for name,sha in files.items():
        target=dest/'files'/name
        target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():p.error('Filename collision')
        shutil.copy2(checked(name),target)
        if digest(target)!=sha or digest(checked(name))!=sha:p.error('Copy verification failed')
    (dest/'manifest.json').write_text(json.dumps(dict(root=str(root),files=files),indent=2))
delta=[n for n in files if files[n]!=old.get(n)]
print(json.dumps(dict(tracked=len(files),changed_or_new=len(delta),missing=len(missing),sample=(missing+delta)[:8],verified_copy=bool(a.snapshot))))
