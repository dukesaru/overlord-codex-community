"""Choose a candidate. Do not connect or infer availability."""
import argparse,platform
p=argparse.ArgumentParser()
p.add_argument('task',choices=['mac','windows','gpu','interactive','tests','build','research'])
p.add_argument('--remote',choices=['mac','windows','gpu'],help='Verified authorized workstation capability')
p.add_argument('--cloud',action='store_true',help='Verified compatible cloud, dependencies and data approval')
p.add_argument('--local-only',action='store_true')
a=p.parse_args()
native={'Darwin':'mac','Windows':'windows'}.get(platform.system())
if a.task in ('mac','windows','gpu') and native!=a.task:
    print('Remote workstation' if a.remote==a.task and not a.local_only else 'Verify required host locally',a.task)
elif a.cloud and not a.local_only and a.task in ('tests','build','research'):
    print('Isolated cloud')
else:
    print('Local',platform.system())
import shutil,sys
from pathlib import Path
if a.task=='interactive':
    print('Python',platform.python_version(),'Git',bool(shutil.which('git')),
          'GitHub CLI',bool(shutil.which('gh')))
    for marker,tool in [('package.json','node'),('Cargo.toml','cargo'),('project.godot','godot'),('pyproject.toml','python')]:
        if Path(marker).is_file():print(marker,tool,'on PATH' if shutil.which(tool) else 'verify runtime')
