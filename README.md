# Project Da Vinci content

A content-only snapshot of published site version 3. Put the contents of this directory at the repository root. Start with [catalog.json](catalog.json), [the export report](EXPORT_REPORT.md) and [the SwiftUI integration notes](IOS_INTEGRATION.md). No website, account, analytics, progress or secrets are required to read these files.

The catalog contains 334 courses and two standalone briefings. A published entry describes availability only. All courses are short introductory material. Preserve the kind and completeness labels in client interfaces.

Use Python 3.10+ in a clean virtual environment.

```sh
python -m pip install -r requirements.txt
python scripts/validate.py
```

See [authoring](CONTENT_AUTHORING.md) before editing. Git should preserve LF and binary bytes. External references are links only. The export grants no license to third-party works. Review rights before public distribution.
