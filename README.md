# Project Da Vinci content

A portable reading library based on published site version 3. Put the contents of this directory at the repository root. Start with [catalog.json](catalog.json), [the export report](EXPORT_REPORT.md) and [the SwiftUI integration notes](IOS_INTEGRATION.md). No website, account, analytics, progress or secrets are required to read these files.

The catalog contains 334 courses and two standalone briefings. A published entry describes availability only. The introductory readings include worked examples and attributed background texts. See [credits and licensing](CONTENT_CREDITS.md). Preserve the kind and completeness labels in client interfaces.

Use Python 3.10+ in a clean virtual environment.

```sh
python -m pip install -r requirements.txt
python scripts/validate.py
```

See [authoring](CONTENT_AUTHORING.md) before editing. Git should preserve LF and binary bytes. Preserve the license notices and revision links in all distributed copies.
