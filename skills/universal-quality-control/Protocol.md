# Running verification
Use a private local project folder for records and redacted evidence. Keep secrets out of logs. Paths in the record are relative to the project root. Run python3 ~/.agents/skills/universal-quality-control/scripts/verify.py STAGE ROOT RECORD.json. Only map omits the record. Keep existing maps and append an index if needed.

| Feature | Purpose | Navigation | Source | Dependencies | Verification |
|---|---|---|---|---|---|
| Search | Find products | Home → Search → type tea | src | Catalog | Query tea returns the seeded product |

Start with this shape, replacing example values. Include every changed output in files. A deleted file is verified through a surviving test or manifest and a direct absence check. Keep evidence and the record outside files. Use the actual department lead ID, distinct worker IDs and one result per task in order.

```json
{
  "lead":"ad_account","risk":"routine","delegated":false,
  "architecture":"Catalog UI calls the search endpoint",
  "audit":"Repeated empty results need a seeded regression test",
  "tasks":[{"owner":"ad_account","feature":"Search","files":["src/search.js"],"criterion":"one tea result","workflow":"Open Home, search tea"}],
  "stamp":"replace after testing",
  "results":[{"criterion":"one tea result","actual":"one seed product appeared","status":"pass","evidence":"checks/search.log"}],
  "regression":"No-match query displayed empty state",
  "integrated":"checks/run.log","lead_verdict":"pass"
}
```

1. Run map and plan before editing. Preserve a baseline. Use risk routine, major or critical. Set delegated true if any implementation is delegated.
2. Run stamp after changes and final map edits. Capture that digest before runtime tests. Any changed input invalidates it. Record observations and run evidence against that build.
3. For delegation, any writer other than the lead, multiple writers or elevated risk add reviewer, review_result (pass only after independent verification) and review (a separate local review report path). Use unique identities, never aliases for the same actor.
4. Run check. Exit 1 blocks incomplete evidence, exit 2 reserves the decision for the user even after technical success. Record the user's actual decision separately against the stamp. Exit 0 validates record structure only. Never invent evidence or lower risk to clear a check.

The script checks declared scope, not completeness of the inventory or truth of the report. It runs on invocation. For repeated project-specific failures add the real interaction test to the existing test suite when authorized. Do not silently install hooks.
