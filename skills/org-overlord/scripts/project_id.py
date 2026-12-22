"""Suggest a stable ledger ID for an unregistered, verified local project."""
from pathlib import Path
import argparse, hashlib
p=argparse.ArgumentParser()
p.add_argument('root',type=Path)
root=p.parse_args().root.resolve(strict=True)
if not root.is_dir() or root in (Path.home(),Path(root.anchor),Path.home()/'Documents/Codex'):
    p.error('Choose a dedicated project folder')
print('project-'+hashlib.sha256(str(root).encode()).hexdigest()[:20])
