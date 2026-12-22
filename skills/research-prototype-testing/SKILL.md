---
name: research-prototype-testing
description: Trace claims and compare prototype metrics. Use only for verification of this output type.
---
# Evidence and variants
Use universal-quality-control once. Run python3 scripts/check.py case.json relative to this skill. File references must stay under the case directory. Keep evidence private, report only results and relevant gaps. A failed or blocked check cannot certify a release. Use the actual target build.

Use a local reviewed text snapshot with origin, version and one-based inclusive line locators. Example: {"sources":[{"id":"S","origin":"source URL or document ID","file":"notes.txt","sha256":"actual digest"}],"claims":[{"claim":"One finding","evidence":[{"source":"S","lines":[2,3],"excerpt":"exact fragment"}]}]}
For comparisons add variants with at least two objects, each with id, scenario, artifact and metrics (same numeric keys including units). The output is each difference from the first variant. Either claims or variants can run alone. Validate original access, speaker, context, credibility and entailment manually. Verify comparable conditions and actual prototype interactions before ranking. Never infer causation from a metric delta.
