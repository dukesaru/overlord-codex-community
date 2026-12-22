---
name: project-recovery
description: Prepare checkpoints before substantial edits and recover selected changes safely.
---
# Project Recovery
Identify project root, dirty files, branch and base revision. A commit ID alone omits uncommitted edits. Before risky edits save scoped originals and a manifest of absent targets to a private timestamped folder outside the edited tree, or use existing verified versioned copies. Check hashes and available space. Exclude secrets. Record location, base, changed paths, verification and rollback in checkpoint. For a requested experimental branch isolate changes using workspace conventions.
For recovery compare current state with checkpoint and expected post-edit hashes. Preserve intervening work. Stage recovery separately, preview conflicts and obtain authorization before destructive replacement. Restore only requested paths and rerun checks. No blanket reset, cleaning, commit or push. Disclose unprotected files.
