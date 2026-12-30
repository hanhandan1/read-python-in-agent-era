"""Read the Markdown as test fixtures and run each script in a fresh interpreter."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote
import argparse
import json
from html import unescape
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
        "cheatsheets", "solutions", "frameworks", "assets", "en"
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


def read_edition(language):
    html = read("visualizations/index.html")
    start = "const " + language + "="
    return json.loads(html.split(start, 1)[1].splitlines()[0])


def check_paths():
    html = read("visualizations/index.html")
    def embedded(key):
        return json.loads(html.split(f"const {key}=", 1)[1].splitlines()[0])

    paths = embedded("curriculum")["course"]["paths"]
    guides = embedded("guides")
    for lang, prefix in enumerate(("", "en/")):
        sections = read(prefix + "ROADMAP.md").split("\n## ")[1:-1]
        pages = guides[lang]["read-ROADMAP-md"][1].split("<h2>")[1:-1]
        if len(paths) != 6 or len(sections) != 6 or len(pages) != 6:
            raise ValueError("Expected six learning paths")
        for route, section, page in zip(paths, sections, pages, strict=True):
            title = section.splitlines()[0]
            ids = [int(i) for i in re.findall(r"\]\(book/(\d{3})", section)]
            links = [int(i) for i in re.findall(r'href="#(\d+)"', page)]
            if (route[lang] != title or unescape(page.split("</h2>")[0]) != title
                    or not ids or ids != links or ids != route[2] or len(ids) != len(set(ids))):
                raise ValueError(f"Learning path out of sync: {prefix}{title}")


def check_edition(language, frameworks):
    root = ROOT / ("en" if language == "en" else "")
    edition = read_edition(language)
    chapters = sorted((root / "book").glob("*.md"))
    if len(chapters) != len(edition["book"]) or len(chapters) < 158:
        raise ValueError(f"Incomplete {language} edition")
    cases = []
    answers = blocks(read(root / "solutions/README.md"), "text")
    if len(answers) != len(chapters):
        raise ValueError(f"Incomplete {language} answer key")
    for n, (chapter, record) in enumerate(zip(chapters, edition["book"], strict=True), 1):
        if record["n"] != n or not re.fullmatch(rf"{n:03} \S.*", chapter.stem):
            raise ValueError(f"Invalid chapter sequence at {chapter}")
        md = read(chapter)
        source = blocks(md, "python")
        outputs = blocks(md, "text")
        if len(source) != 2 or len(outputs) != 2 or outputs[0] == outputs[1]:
            raise ValueError(f"Chapter {n} requires two distinguishable examples")
        if answers[n-1] != outputs[1] or any(j >= n for j in record.get("req", [])):
            raise ValueError(f"Answer or prerequisite mismatch in {chapter}")
        if language == "en" and re.search("[一-龥]", md.replace("[简体中文]", "")):
            raise ValueError(f"Untranslated material in {chapter}")
        for i, (key, folder) in enumerate([("s", "examples"), ("v", "exercises")]):
            path = root / folder / f"{n:03}.py"
            expected = read(path).rstrip("\n")
            rendered = "\n".join(unescape(re.sub("<[^>]+>", "", line)) for line in record[key+"html"])
            if not source[i] == expected == record[key] == rendered:
                raise ValueError(f"Out of sync: {path}")
            for step, frame in enumerate(record[key+"tr"]):
                if len(frame) != 6 or set(frame[2]) != set(frame[5]):
                    raise ValueError(f"Incomplete type data at {path}, event {step}")
            if not outputs[i] == record[key+"out"] == record[key+"tr"][-1][3]:
                raise ValueError(f"Replay output mismatch in {path}")
            notes = record["vn" if i else "notes"]
            section = md.split("```python\n")[i+1]
            prose = unescape(section).replace(r"\_", "_").replace(r"\|", "|")
            if len(notes) != len(expected.splitlines()):
                raise ValueError(f"Notes missing in {path}")
            for number, note in enumerate(notes, 1):
                if not note.strip() or note not in prose:
                    raise ValueError(f"Note out of sync: {path}, line {number}")
            for term in record[key+"k"]:
                if term not in edition["lex"]:
                    raise ValueError(f"Unknown term {term} in {path}")
            cases.append((path, outputs[i]))
    for name in ["logs", "organize", "api", "workflow"]:
        md = read(root / f"projects/{name}/README.md")
        path = root / f"projects/{name}/main.py"
        if blocks(md, "python")[0] != read(path).rstrip("\n"):
            raise ValueError(path)
        cases.append((path, blocks(md, "text")[0]))
    md = read(root / "appendix/frameworks.md")
    for i, name in enumerate(("pydantic", "fastapi", "httpx", "requests", "sqlalchemy")):
        path = root / f"frameworks/demo_{name}.py"
        if blocks(md, "python")[i] != read(path).rstrip("\n"):
            raise ValueError(path)
        compile(read(path), str(path), "exec")
        if frameworks:
            cases.append((path, blocks(md, "text")[i]))
    for project in ("library", "assistant"):
        subprocess.run([sys.executable, "-B", "-m", "unittest", "-v"],
                       cwd=root / "projects" / project, check=True)
    cases.append((root / "projects/library/main.py",
                  "[R1]weekend self-service returns" if language == "en" else "【R1】周末可自助还书"))
    return cases


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frameworks", action="store_true")
    args = parser.parse_args()
    print("Links checked:", local_links(), flush=True)
    check_paths()
    cases = check_edition("zh", args.frameworks) + check_edition("en", args.frameworks)
    first, second = [read_edition(language)["book"] for language in ("zh", "en")]
    for zh, en in zip(first, second, strict=True):
        for key in ("str", "vtr"):
            if [frame[0] for frame in zh[key]] != [frame[0] for frame in en[key]]:
                raise ValueError(f"Control flow diverged in chapter {zh['n']}")
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = [pool.submit(run, *case) for case in cases]
        for result in results:
            result.result()
    print("Output checks passed:", len(cases))


if __name__ == "__main__":
    main()
