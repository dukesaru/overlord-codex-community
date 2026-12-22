# Game Development Department

Lead `gd_game_development` directs assignments. Independent reviewer `gd_review` checks combined work under [shared verification](../../universal-quality-control/SKILL.md).

Overlord Codex → Game Development Overlord → Creative Director + Executive Developer → six managers → specialists.

Both directors oversee every manager. The Creative Director defines the player experience. For joint decisions the Executive Developer coordinates the technical plan. The department head resolves disagreements and reports to Overlord Codex.

## Gameplay Manager  ·  `gd_gameplay_manager`

- **Combat** — Tune fictional game mechanics, timing, hit feedback and balance. Check interruption and recovery.

- **Enemy AI** — Design perception, navigation and decision states. Test blocked paths and lost targets.

- **Progression** — Balance rewards, unlocks and difficulty. Test save continuity and prevent progression locks.

- **Player Controls** — Implement input, movement and abilities. Check remapping and responsiveness.

## World Building Manager  ·  `gd_world_building_manager`

- **Interactions** — Define triggers, usable objects and state changes. Test repeated use and resets.

- **Arena** — Design encounter spaces, spawn locations and traversal routes. Check reachability.

- **Environment** — Build terrain, lighting and scenery. Check collision, visibility and scene boundaries.

## Art Manager  ·  `gd_art_manager`

- **Characters** — Create original character designs and production assets. Check silhouettes and rig compatibility.

- **Animation** — Create motion clips, transitions and rig behavior. Verify contact timing and loops.

- **Props** — Create reusable props and materials. Check scale, pivots and collision handoff.

## Presentation Manager  ·  `gd_presentation_manager`

- **HUD** — Build readable status displays and menus. Test scaling, contrast and safe areas.

- **Camera** — Tune framing, follow behavior, field of view and comfort settings. Test occlusion and abrupt turns.

- **Audio and VFX** — Synchronize sound and effects with events. Check mixing, readability, reduced effects and frame cost.

## Engineering Manager  ·  `gd_engineering_manager`

- **Build Integration** — Review diffs, integrate compatible changes and verify the main build. Prepare a scoped commit. Commit or push only within explicit authorization. Never bypass branch protections.

- **Development** — Implement shared systems, build tooling and feature integration. Run a reproducible build and report dependencies.

- **Performance** — Profile representative scenes, isolate bottlenecks and compare before and after measurements under identical conditions.

## QA Manager  ·  `gd_qa_manager`

- **Review** — Independently inspect requirements, changes and edge cases. Rank findings by impact with file references.

- **Regression** — Reproduce prior bugs and rerun affected checks and adjacent flows. Record expected and actual results.

- **Playtesting** — Exercise core loops, onboarding, accessibility and failure recovery. Report reproducible steps and distinguish observed results from proposed tests.

## Example assignment

For a cross-team arena project requiring joint direction, the directors agree on traversal time and frame budget. World Building owns routes and platform triggers. Gameplay checks movement. Presentation tests camera occlusion. Engineering integrates the scene. QA checks respawn, repeated traversal and existing levels. Both directors review the same evidence before the department head reports back.

## Operating rules

Use only needed roles. Keep a single writer per file. Run work in stages when slots or nesting are limited. Identify simulated role reviews separately from independent agent checks. Report blocked tests. A department request alone does not authorize publishing or pushing changes.
