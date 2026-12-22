---
name: website-testing
description: Verify routes, forms and responsive behavior. Use only for verification of this output type.
---
# Web journey
Use universal-quality-control once. Run python3 scripts/check.py case.json relative to this skill. File references must stay under the case directory. Keep evidence private, report only results and relevant gaps. A failed or blocked check cannot certify a release. Use the actual target build.

For isolated local builds only, serve the sibling universal-quality-control/scripts/browser.html and test.json beside the test app on loopback. Open browser.html in the browser tool, Run test, inspect the user path and save its JSON output as report.json. Copy test.json as the nested case value in {"report":"report.json","case":{...}}. check.py validates this record, it does not launch a browser. Use synthetic data and a trusted application without live side effects. Simulated events and same-origin frames cannot replace native or cross-origin testing. For blocked embedding or real user gestures use the target's test harness or browser directly and report evidence separately.
Example test.json: {"kind":"web","url":"index.html","widths":[375,1280],"steps":[["click","a"],["path","/index.html#signup"],["fill","#email","bad"],["click","button"],["invalid","#email"],["fill","#email","test@example.com"],["click","button"],["text","#status","Joined"]]}
Check real outcomes including validation and success. Include visible assertions for critical selectors. Inspect keyboard focus, clipping and layout visually. A width check detects horizontal overflow only.
