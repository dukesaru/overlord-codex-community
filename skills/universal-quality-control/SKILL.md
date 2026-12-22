---
name: universal-quality-control
description: Plan and verify Overlord changes through real user workflows, feature maps, independent review and risk-based sign-off. Use before project implementation and at handoff.
---
# Verification protocol
Apply once per authorized change. Advice, bare invocation and read-only assessments never write records. Do not run untrusted code blindly. Preserve local rules, existing edits and required tests.

## Before implementation
Inspect architecture, runtime, entry points, data flow, dependencies, tests and local instructions. Trace the current path. Audit recurring failures and conflicting or duplicate rules. Prefer one source of truth and executable checks for deterministic constraints. For an empty project record proposed boundaries and planned features separately from working features.
Read or create FEATURE_MAP.md at the verified project root. Inventory all major workflows across the repository on first intake, including non-UI entry points. Preserve existing documentation. Add the six-column table described in Protocol.md. Use an existing parent directory as source for planned work. State inaccessible areas. Define observable pass criteria and a failure or regression case before coding. Run plan validation. For a new build or bug reproduce the baseline when possible.

## Ownership
Lead / default independent reviewer: Game gd_game_development / gd_review, Advertising ad_account / ad_editor, R&D rd_department / rd_verification. For new departments designate a lead and qualified reviewer first. The coordinator carries the lead role inline on small changes. Before parallel work prove a verification path works. Split only independent scopes with one writer each, explicit criteria, dependencies and evidence expected. Lead directs assignments through one dispatcher. Workers self-test, return evidence and do not expand scope. A separate non-author must exercise the combined result after delegation or major changes. Choose another reviewer if the default contributed. If unavailable, report pending review. Do not simulate independence.

## Selective checks for all departments
Choose by changed outcome only. Read the matching sibling SKILL.md directly, once. Gameplay → gameplay-testing, brand exports → brand-export-testing, web flows → website-testing, video → video-playback-testing, source tracing or prototype comparisons → research-prototype-testing. No match means no extra skill. For overlaps use scripts/select_checks.py with the explicit outcome keys listed there. Reuse evidence for the same build. Never run the fixture suite on routine tasks. No extra agents solely for testing tools. Preserve required reviews.

## Verification loop
Launch the actual app, use the intended user path and compare observations to criteria. Use safe test data. Exercise adjacent behavior. For command-line tools run the real command, for games the playable build, for advertising open final exports and exercise links, for research verify primary sources and reproduce key claims, for prototypes use the working interaction. For instruction changes also test representative behavior in the target host when available. Static checks cannot replace runtime tests. Fix failures within scope, rerun the failing path and regressions, repeat review after changes. If blocked name the specific gap and never claim completion.
Update affected map rows with every functionality change, including moved or retired paths. Keep the handoff brief with decisions, version, remaining issues and evidence pointers. Run the record check per Protocol.md. Report actual outcomes and separate passed, failed and untested. Reassess repeated failures at close and add a targeted test or lint rule when within scope.

## Human decisions
Routine reversible work stays with the model and lead. Escalate major or critical changes (breaking interfaces, irreversible data changes, sensitive access, production releases, spending, external publication or major shifts in agreed direction). Explain impact, alternatives, evidence and rollback. Obtain user approval before consequential actions and explicit verification of the exact major result before final acceptance. Never substitute an agent verdict. Keep safe local preparation separate from release. A record check cannot authorize an action.
