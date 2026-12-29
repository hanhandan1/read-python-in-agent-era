from pathlib import PurePosixPath
root = PurePosixPath("notes")
path = root / "report.tar.gz"
print(path.parent, path.name)
print(path.stem, path.suffixes)
print(path.with_suffix("").with_suffix(".md"))
