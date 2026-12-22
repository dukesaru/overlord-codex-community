# Contributing

Fork this public repository, make a focused change on a branch and open a pull request describing the user workflow, tests and known limitations. Use synthetic fixtures only. Never include user logs, private projects, credentials, device records or personal preferences.

Keep onboarding read-only, delegation selective and the dashboard optional. Retain upstream licenses and source links. Review changes to scripts and permissions explicitly.

Run the following with Python 3.11+ (substitute py -3 on Windows). The tests use disposable homes and fixtures.

```sh
python3 -I -B test_community.py
python3 -B test_hq.py
```

For a changed managed file, review the diff and update its SHA-256 in manifest.json from the exact LF bytes. Review any additions or removals against the installer allowlist and expected counts. Do not refresh the manifest from a live installation.
