from argparse import ArgumentParser
parser = ArgumentParser()
parser.add_argument("question", nargs="?", default="entry")
args = parser.parse_args(["tests"])
files = {"entry": "main.py", "tests": "test_main.py"}
print(files.get(args.question, "unknown"))
