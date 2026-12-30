"""A small, offline coding assistant in eighteen independently runnable steps."""
import argparse
import ast
from dataclasses import dataclass
from pathlib import Path
import json
import sqlite3

import main as core

QUESTION = "allow attempts"
RULE = core.DOCS["R1"]


def stage01():
    return "Ready"


def stage02():
    def answer(question):
        return "Topic: " + question.strip()

    return answer(QUESTION)


def stage03():
    settings = json.loads(Path(__file__).with_name("settings.json").read_text(encoding="utf-8"))
    if not isinstance(settings.get("question"), str):
        raise ValueError("question")
    return settings["question"]


def stage04():
    def ask(text, send):
        return send({"input": text})["answer"]

    def fixture(payload):
        return {"answer": RULE if payload["input"] == QUESTION else "unknown"}

    return ask(stage03(), fixture)


def stage05():
    def stream(text):
        for word in text.split():
            yield word

    chunks = list(stream(stage04()))
    return " · ".join(chunks)


def stage06():
    observation = None
    for turn in range(2):
        if observation is not None:
            return f"turn {turn + 1}: {observation}"
        observation = core.retrieve(QUESTION)
    raise RuntimeError("budget exhausted")


def stage07():
    tools = {"lookup": core.retrieve}
    proposal = {"name": "lookup", "args": {"question": QUESTION}}
    if proposal["name"] not in tools:
        raise LookupError(proposal["name"])
    if set(proposal["args"]) != {"question"}:
        raise ValueError("arguments")
    return tools[proposal["name"]](**proposal["args"])[1]


def stage08():
    # Local JSON-RPC fixture. The optional stdio transport lives in bridge.py.
    request = {"jsonrpc": "2.0", "id": 8, "method": "tools/call",
               "params": {"name": "lookup", "arguments": {"question": QUESTION}}}

    def respond(message):
        if message["method"] != "tools/call" or message["params"]["name"] != "lookup":
            raise LookupError("operation")
        hit = core.retrieve(**message["params"]["arguments"])
        return {"jsonrpc": "2.0", "id": message["id"],
                "result": {"content": [{"type": "text", "text": json.dumps(hit)}]}}

    reply = respond(request)
    if reply["id"] != request["id"]:
        raise ValueError("mismatched response")
    return reply["result"]["content"][0]["text"]


def stage09():
    grants = {"read", "test"}
    missing = core.SKILL["needs"] - grants
    if missing:
        raise PermissionError(sorted(missing))
    return core.SKILL["name"] + ": " + ", ".join(sorted(grants))


def stage10():
    key, text = json.loads(stage08())
    if key not in core.DOCS or core.DOCS[key] != text:
        raise ValueError("stale evidence")
    return f"[{key}] {text}"


def stage11():
    # A temporary on-disk database simulates restarting a process.
    from tempfile import TemporaryDirectory
    from contextlib import closing
    with TemporaryDirectory() as folder:
        filename = Path(folder) / "receipts.db"
        with closing(sqlite3.connect(filename)) as db, db:
            db.execute("CREATE TABLE memo(owner TEXT, note TEXT)")
            db.execute("INSERT INTO memo VALUES(?,?)", ("demo", stage10()))
        with closing(sqlite3.connect(filename)) as reopened:
            return reopened.execute("SELECT note FROM memo WHERE owner=?", ("demo",)).fetchone()[0]


def stage12():
    @dataclass(frozen=True)
    class Handoff:
        source: str
        evidence: str
        upper: int

    def planner():
        return Handoff(core.SOURCE, stage11(), 3)

    def reviewer(job):
        if job.source != core.SOURCE or job.evidence != "[R1] " + RULE:
            raise ValueError("stale handoff")
        return str(job.upper)

    return "review " + reviewer(planner())


def stage13():
    tree = ast.parse(core.SOURCE)
    definitions = [(node.name, node.lineno) for node in tree.body
                   if isinstance(node, ast.FunctionDef)]
    return repr(definitions)


def stage14():
    from difflib import unified_diff
    old = core.SOURCE
    new = core.candidate(3)
    return "".join(unified_diff(old.splitlines(True), new.splitlines(True),
                                "rule.py", "rule.py")).strip()


def stage15():
    grant = ("rule.py", core.SOURCE, core.candidate(3))

    def permitted(upper):
        return ("rule.py", core.SOURCE, core.candidate(upper)) == grant

    return f"candidate 4: {permitted(4)}, candidate 3: {permitted(3)}"


def stage16():
    results = []
    for upper in (4, 3):
        ok, reason = core.check(core.candidate(upper))
        results.append(f"{upper}: {reason}")
        if ok:
            break
    return "\n".join(results)


def stage17():
    status, events = core.run(QUESTION)
    return display(status, events)


def stage18():
    status, events = core.run(QUESTION, approved=("rule.py", core.SOURCE, core.candidate(3)))
    return display(status, events)


def display(status, events):
    return " → ".join(name for name, result in events) + "\n" + status


def desktop():
    import tkinter as tk
    from tkinter import ttk
    root = tk.Tk()
    root.title("Py.Read · 1.2")
    prompt = tk.StringVar(value=QUESTION)
    ttk.Entry(root, textvariable=prompt, width=54).pack(fill="x", padx=14, pady=12)
    text = tk.Text(root, width=76, height=18, wrap="word")
    text.pack(fill="both", expand=True, padx=14)

    def preview():
        status, events = core.run(prompt.get())
        text.delete("1.0", "end")
        text.insert("end", display(status, events))
        for name, value in events:
            if name == "diff":
                text.insert("end", "\n\n" + value)

    ttk.Button(root, text="Preview · local demo", command=preview).pack(pady=12)
    root.mainloop()


STAGES = {i: globals()[f"stage{i:02}"] for i in range(1, 19)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("step", type=int, choices=STAGES)
    parser.add_argument("--gui", action="store_true")
    options = parser.parse_args()
    if options.gui:
        if options.step != 17:
            parser.error("--gui requires step 17")
        desktop()
    else:
        print(STAGES[options.step]())
