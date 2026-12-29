[简体中文](../../frameworks/README.md) · [Contents](../SUMMARY.md)

# Optional framework environment

[Walkthrough and expected results](../appendix/frameworks.md) · [Direct dependency pins](../../frameworks/requirements.txt)

The core book and local projects use the standard library. From the repository root, choose an unused virtual environment directory. Installation uses the configured package index and requires network access. The file pins five direct dependencies only.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r frameworks/requirements.txt
.\.venv\Scripts\python.exe tests/check.py --frameworks
```
