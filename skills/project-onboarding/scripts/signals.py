"""Read-only hints from top-level filenames. Never run or parse project code."""
import argparse,json,os
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("root",type=Path)
r=p.parse_args().root
markers={"project.godot":"Godot","package.json":"JavaScript package","pnpm-lock.yaml":"pnpm","package-lock.json":"npm","yarn.lock":"Yarn","pyproject.toml":"Python","requirements.txt":"Python dependencies","index.html":"web entry","Cargo.toml":"Rust","go.mod":"Go","Gemfile":"Ruby","Podfile":"CocoaPods","pubspec.yaml":"Dart","project.json":"project settings","Dockerfile":"container recipe"}
extensions={".uproject":"Unreal",".blend":"Blender",".psd":"Photoshop",".prproj":"Premiere",".aep":"After Effects",".indd":"InDesign",".svg":"vector artwork",".fig":"Figma",".sln":"Visual Studio",".xcodeproj":"Xcode"}
hints=set()
with os.scandir(r) as entries:
 for f in entries:
  if f.name.startswith('.') or f.is_symlink():continue
  if f.is_file(follow_symlinks=False) and f.name in markers:hints.add(markers[f.name])
  if f.name=='ProjectSettings' and f.is_dir(follow_symlinks=False) and (r/f.name/'ProjectVersion.txt').is_file():hints.add('Unity')
  ext=Path(f.name).suffix.lower()
  if ext in extensions:hints.add(extensions[ext])
print(json.dumps({'root_hints_only':sorted(hints)}))
