"""Read the Markdown as test fixtures and run each script in a fresh interpreter."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote
import argparse
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def run(script, expected):
    command = [sys.executable, "-X", "utf8", "-B", str(ROOT / script)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, encoding="utf-8", timeout=30)
    if result.returncode or result.stdout.rstrip("\n") != expected:
        raise RuntimeError(f"{script}\nExpected {expected!r}\nGot {result.stdout!r}\n{result.stderr}")


def local_links():
    count = 0
    for folder in [ROOT, *(ROOT / name for name in (
        "appendix", "projects", "visualizations", "book", "examples", "exercises",
        "cheatsheets", "solutions", "frameworks", "assets"
    ))]:
        paths = folder.glob("*.md") if folder == ROOT else folder.rglob("*.md")
        for path in paths:
            text = re.sub(r"```.*?```|`[^`\n]*`", "", path.read_text(encoding="utf-8"), flags=re.S)
            for dest in re.findall(r"\]\(([^()\s]+)\)", text):
                if dest.startswith(("https:", "http:")):
                    continue
                name, _, fragment = dest.partition("#")
                target = (path.parent / unquote(name)).resolve()
                if not target.is_relative_to(ROOT) or not target.is_file():
                    raise ValueError(f"Broken link: {path} -> {dest}")
                if fragment and f'id="{fragment}"' not in target.read_text(encoding="utf-8"):
                    raise ValueError(f"Broken anchor: {path} -> {dest}")
                count += 1
    return count


def blocks(md, lang):
    return re.findall(r"```" + lang + r"\n(.*?)\n```", md, re.S)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frameworks", action="store_true")
    args = parser.parse_args()
    print("Links checked:", local_links())
    chapters = sorted((ROOT / "book").glob("*.md"))
    if len(chapters) != 126:
        raise ValueError(f"Expected 126 chapters, found {len(chapters)}")
    cases = []
    for n, chapter in enumerate(chapters, 1):
        if not re.fullmatch(rf"{n:03} \S.*", chapter.stem):
            raise ValueError(f"Expected chapter {n:03} followed by keywords: {chapter.name}")
        md = read(chapter)
        source = blocks(md, "python")
        outputs = blocks(md, "text")
        if len(source) != 2 or len(outputs) != 2 or outputs[0] == outputs[1]:
            raise ValueError(f"Chapter {n} requires two distinguishable examples")
        for i, folder in enumerate(("examples", "exercises")):
            path = f"{folder}/{n:03}.py"
            if source[i] != read(path).rstrip("\n"):
                raise ValueError(f"Out of sync: {path}")
            cases.append((path, outputs[i]))
    for name in ["logs", "organize", "api", "workflow"]:
        md = read(f"projects/{name}/README.md")
        path = f"projects/{name}/main.py"
        if blocks(md, "python")[0] != read(path).rstrip("\n"):
            raise ValueError(path)
        cases.append((path, blocks(md, "text")[0]))
    if args.frameworks:
        md = read("appendix/frameworks.md")
        for i, name in enumerate(("pydantic", "fastapi", "httpx", "requests", "sqlalchemy")):
            path = f"frameworks/demo_{name}.py"
            if blocks(md, "python")[i] != read(path).rstrip("\n"):
                raise ValueError(path)
            cases.append((path, blocks(md, "text")[i]))
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = [pool.submit(run, *case) for case in cases]
        for result in results:
            result.result()
    print("Output checks passed:", len(cases))
    subprocess.run([sys.executable, "-B", "-m", "unittest", "-v"], cwd=ROOT / "projects/library", check=True)
    run("projects/library/main.py", "【R1】周末可自助还书")


if __name__ == "__main__":
    main()
