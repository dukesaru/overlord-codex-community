"""Offline installer for one OS user. Python 3.11+ standard library only."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import sys

ROOT = Path(__file__).resolve().parent
HOME = Path.home().resolve()
STATE = HOME / '.overlord-community' / 'installed.json'


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe(path):
    require(path.resolve() == path and not path.is_symlink(), f'Linked path refused: {path}')
    if os.name == 'nt':
        require(len(str(path)) < 260, f'Windows path too long: {path}')


def destination(name):
    parts = name.split('/')
    require(all(re.fullmatch(r'[A-Za-z0-9_.-]+', x) and not x.endswith('.')
                and not PureWindowsPath(x).is_reserved() for x in parts), f'Invalid path {name}')
    if parts[0] == 'agents':
        require(len(parts) == 2 and name.endswith('.toml'), 'Invalid agent')
        return HOME / '.codex' / name
    require(parts[0] == 'skills' and len(parts) >= 3, 'Invalid skill')
    return HOME / '.agents' / name


def main():
    require(sys.version_info >= (3, 11), 'Use Python 3.11 or later')
    import tomllib
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['preview', 'install', 'verify', 'remove'])
    action = parser.parse_args().action
    os.umask(0o077)
    files = json.loads((ROOT / 'manifest.json').read_text(encoding='utf8'))
    actual = {p.relative_to(ROOT).as_posix() for group in ('agents', 'skills')
              for p in (ROOT / group).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    require(actual == set(files) and len(files) == len({n.casefold() for n in files}),
            'Unexpected or missing package files')
    targets = {}
    skills, agents = set(), set()
    safe(STATE)
    owned = STATE.is_file()
    if owned:
        require(json.loads(STATE.read_text(encoding='utf8')) == files,
                'Different Community release installed. Use its original installer to remove it first.')
    for name, expected in files.items():
        src = ROOT / name
        target = destination(name)
        safe(src)
        safe(target)
        require(digest(src) == expected, f'Package mismatch: {name}')
        if src.suffix == '.toml':
            agent = tomllib.loads(src.read_text(encoding='utf8'))
            require(agent['name'] == src.stem and agent['developer_instructions'], name)
            agents.add(src.stem)
        if src.name == 'SKILL.md':
            require('name: ' + src.parent.name + '\n' in src.read_text(encoding='utf8'), name)
            skills.add(src.parent.name)
        if src.suffix == '.py':
            compile(src.read_bytes(), name, 'exec')
        if owned:
            require(target.is_file() and digest(target) == expected, f'Local change or missing file: {target}')
        else:
            require(not target.exists(), f'Existing file preserved: {target}')
            if name.startswith('skills/'):
                folder = HOME / '.agents' / 'skills' / name.split('/')[1]
                require(not folder.exists() or not any(folder.iterdir()), f'Existing skill preserved: {folder}')
        targets[target] = src
    require(len(skills) == 19 and len(agents) == 72, 'Unexpected package counts')
    print(f'{len(skills)} skills and {len(agents)} agents. Local user only.')
    if action == 'preview':
        print('Already installed' if owned else 'Ready to install')
        return
    if action == 'install' and not owned:
        created = []
        try:
            for target, src in [*targets.items(), (STATE, ROOT / 'manifest.json')]:
                target.parent.mkdir(parents=True, exist_ok=True)
                safe(target)
                with target.open('xb') as out:
                    created.append(target)
                    out.write(src.read_bytes())
                require(digest(target) == digest(src), f'Copy failed: {target}')
        except BaseException:
            for target in reversed(created):
                target.unlink(missing_ok=True)
            raise
        print('Installed. Start a fresh Codex chat.')
        return
    require(owned, 'Community Edition is not installed for this user')
    if action == 'remove':
        for target in targets:
            target.unlink()
        STATE.unlink()
        for folder in sorted({d for t in targets for d in t.parents
                              if d.is_relative_to(HOME / '.agents/skills') and d != HOME / '.agents/skills'},
                             key=lambda d: len(d.parts), reverse=True):
            if not any(folder.iterdir()):
                folder.rmdir()
        print('Removed managed files. User memory retained.')
    else:
        print('PASS. Installed files match this package.')


if __name__ == '__main__':
    main()
