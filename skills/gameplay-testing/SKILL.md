---
name: gameplay-testing
description: Replay input and check movement and screenshots. Use only for verification of this output type.
---
# Gameplay replay
Use universal-quality-control once. Run python3 scripts/check.py case.json relative to this skill. File references must stay under the case directory. Keep evidence private, report only results and relevant gaps. A failed or blocked check cannot certify a release. Use the actual target build.

For isolated local builds only, serve the sibling universal-quality-control/scripts/browser.html and test.json beside the test app on loopback. Open browser.html in the browser tool, Run test, inspect the user path and save its JSON output as report.json. Copy test.json as the nested case value in {"report":"report.json","case":{...}}. check.py validates this record, it does not launch a browser. Use synthetic data and a trusted application without live side effects. Simulated events and same-origin frames cannot replace native or cross-origin testing. For blocked embedding or real user gestures use the target's test harness or browser directly and report evidence separately.
Example test.json: {"kind":"game","url":"play.html","widths":[640],"steps":[["attr","#player","data-x","0"],["key","ArrowRight"],["attr","#player","data-x","10"],["pixel","#canvas",[12,2],"255,0,0,255"]]}
Match controls and fixed seed to the game. Check start, movement, collision or bounds and final state. For visual regression add frame and baseline image paths to case.json at the top level. Compare identical viewport, timing and seed. For native builds use the engine replay or debug tool to exercise the same actions and compare frames via brand-export-testing when useful. Do not equate a web fixture to engine coverage.
