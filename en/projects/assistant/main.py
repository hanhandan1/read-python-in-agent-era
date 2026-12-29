"""A bounded coding assistant for a single teaching fixture."""
import argparse
import ast
import difflib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory

SOURCE = "def allow(n):\n    return 1 <= n < 3\n"
TEST = """
from rule import allow
for n, expected in [(0, False), (1, True), (2, True), (3, True), (4, False)]:
    if allow(n) is not expected:
        print(n)
        raise SystemExit(1)
print("ok")
"""
DOCS = {"R1": "allow attempts 1 through 3 inclusive", "R2": "report in plain text"}
SKILL = {"name": "boundary", "needs": {"read", "test"}}
MESSAGES = {
    "blocked": "No matching evidence",
    "review": "Review required",
    "passed": "Verified in a temporary copy",
    "limit": "Turn budget exhausted",
}


def retrieve(question):
    words = set(question.lower().split())
    hits = [(len(words & set(text.split())), key) for key, text in DOCS.items()]
    score, key = max(hits)
    return (key, DOCS[key]) if score else None


def observe(source):
    tree = ast.parse(source)
    return [(node.name, node.lineno) for node in tree.body if isinstance(node, ast.FunctionDef)]


def check(source):
    # Only fixed teaching candidates are executable. Model text never becomes code.
    if source not in [SOURCE, candidate(3), candidate(4)]:
        raise ValueError("unknown candidate")
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "rule.py").write_text(source, encoding="utf-8")
        (root / "test_rule.py").write_text(TEST, encoding="utf-8")
        proc = subprocess.run([sys.executable, "-E", "-s", "-B", "test_rule.py"],
                              cwd=root, timeout=5, capture_output=True, text=True)
        if proc.returncode not in (0, 1) or proc.stderr:
            raise RuntimeError(proc.stderr or "test runner failed")
        return proc.returncode == 0, proc.stdout.strip()


def candidate(upper):
    if type(upper) is not int or upper not in (3, 4):
        raise ValueError("unsupported bound")
    return SOURCE.replace("< 3", f"<= {upper}")


def request_model(prompt, model):
    from openai import OpenAI
    with OpenAI(timeout=20, max_retries=0) as client:
        reply = client.responses.create(model=model, input=prompt)
    return int(reply.output_text.strip())


def run(question, approved=None, budget=5, propose=None, memory=":memory:", lookup=retrieve):
    if SKILL["needs"] - {"read", "test"}:
        raise PermissionError("skill")
    events = []
    db = sqlite3.connect(memory)
    try:
        db.execute("CREATE TABLE IF NOT EXISTS history(scope TEXT, event TEXT)")

        def log(action, result):
            events.append([action, result])
            db.execute("INSERT INTO history VALUES (?, ?)", ("demo", json.dumps(events[-1])))
            db.commit()

        # Recall a previously approved candidate, then test and authorize it again.
        prior = db.execute(
            "SELECT event FROM history WHERE scope = ? ORDER BY rowid DESC LIMIT 1",
            ("demo",),
        ).fetchone()
        remembered = prior is not None and json.loads(prior[0]) == ["approval", "rule.py"]
        tools = {"search": lookup, "symbols": observe}
        for turn in range(budget):
            if turn == 0:
                evidence = tools["search"](question)
                log("search", evidence)
                if not isinstance(evidence, (tuple, list)) or tuple(evidence) != ("R1", DOCS["R1"]):
                    return "blocked", events
            elif turn == 1:
                log("symbols", tools["symbols"](SOURCE))
                log("baseline", check(SOURCE))
            else:
                # First try a broad proposal. Reject it with the protected outside case.
                if turn == 2 and propose is not None:
                    upper = propose(f"Return only 3 or 4 for the inclusive upper bound.\n{evidence[1]}\n{SOURCE}")
                else:
                    upper = 4 if turn == 2 and not remembered else 3
                patch = candidate(upper)
                ok, observed = check(patch)
                log("test", [upper, ok, observed])
                if not ok:
                    continue
                diff = "".join(difflib.unified_diff(SOURCE.splitlines(True), patch.splitlines(True),
                                                     "rule.py", "rule.py"))
                log("diff", diff)
                if approved != ("rule.py", SOURCE, patch):
                    return "review", events
                log("approval", "rule.py")
                return "passed", events
        return "limit", events
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default="allow attempts")
    parser.add_argument("--approve-demo", action="store_true")
    parser.add_argument("--model", help="Optional paid model for the fixed fixture")
    parser.add_argument("--memory", action="store_true")
    parser.add_argument("--mcp", action="store_true")
    args = parser.parse_args()
    lookup = retrieve
    if args.mcp:
        from bridge import search
        lookup = search
    grant = ("rule.py", SOURCE, candidate(3)) if args.approve_demo else None
    proposer = (lambda prompt: request_model(prompt, args.model)) if args.model else None
    db = Path(__file__).with_name("history.sqlite3") if args.memory else ":memory:"
    verdict, events = run(args.question, grant, propose=proposer, memory=db, lookup=lookup)
    for name, result in events:
        print(name, result)
    print(MESSAGES[verdict])


if __name__ == "__main__":
    main()
