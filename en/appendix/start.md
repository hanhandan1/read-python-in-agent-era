[简体中文](../../appendix/start.md) · [Contents](../SUMMARY.md)

# Opening a Python file for the first time

An editor saves a file. PowerShell launches programs from a directory. A Python prompt marked `>>>` evaluates Python expressions. Never paste the prompt itself or a PowerShell command at `>>>`.

## Use IDLE

1. Open IDLE for Python 3.13 and choose **File → New File**.
2. Copy just the two source lines in [the first example](../examples/001.py). Leave out the line numbers, Markdown fences and printed output.
3. Save as `read_first.py` in a practice folder. Choose **Run → Run Module**. Only Searching sources appears in the shell.
4. Edit the message inside print, save and run again. Changing the opening string alone leaves the output unchanged.

## Use Notepad and PowerShell

Save plain text as UTF-8. Choose All files and check the extension in Explorer. A hidden .txt extension can turn a Python script into a text file. Open a terminal in the repository root. Run one line at a time.

```powershell
Get-Location
Get-ChildItem .\en\examples\001.py
python --version
python .\en\examples\001.py
```

A single dot means the current directory and two dots its parent. Backslashes separate Windows components. Quote paths containing spaces. The script path follows the interpreter command. If the launcher is available, `py -3.13` selects that version.

## Reading errors

Try `int("three")` at the Python prompt. ValueError tells you the operation understands strings but cannot parse this value. Read the last line, find the nearest frame in your own code and inspect the input before changing it.

|Symptom|First check|
|---|---|
|Command unavailable|Check the interpreter or launcher and the selected environment.|
|Cannot open file|Compare Get-Location with the actual saved name and extension.|
|SyntaxError|Check quotes, parentheses and the preceding line.|
|IndentationError|Keep a consistent block indentation when copying.|
|ModuleNotFoundError|Confirm which interpreter owns the package.|
|TypeError|Inspect the received type and argument count.|
|KeyError|Check required fields before choosing defaults.|
|UnicodeDecodeError|Check the data's actual encoding before decoding it.|

## Reading symbols and names

`=` binds and `==` compares. A dot selects an attribute. Parentheses after a callable invoke it. Brackets select, braces can build a mapping and a colon can introduce a suite. In a signature `*` can mark keyword-only parameters while `**kwargs` collects named arguments. Use the [full symbol index](../cheatsheets/README.md) for examples.

## Python 3.13 keywords

`False` · `None` · `True` · `and` · `as` · `assert` · `async` · `await` · `break` · `class` · `continue` · `def` · `del` · `elif` · `else` · `except` · `finally` · `for` · `from` · `global` · `if` · `import` · `in` · `is` · `lambda` · `nonlocal` · `not` · `or` · `pass` · `raise` · `return` · `try` · `while` · `with` · `yield`

Soft keywords depend on context. `_`, `case`, `match`, `type`.

## From a name to its job

|Name|Read it as|Look for|
|---|---|---|
|cfg, env|configuration, environment|Where is the default overridden?|
|req, resp|request, response|Which field crosses the boundary?|
|idx, key, val|position, lookup key, associated value|What happens on a miss?|
|args, kwargs|positional and named arguments|Who binds them?|
|ctx, state|context and current state|What survives the next step?|
|retriever, chunk|search component and evidence fragment|Which source ID backs the claim?|
|prompt, token|model input and one encoded unit|What fits the budget?|
|tool, call_id|operation and request identity|Which host authorizes and matches the result?|
|trace, diff|execution history and source changes|Which test demonstrates the difference?|

[Windows setup](https://docs.python.org/3.13/using/windows.html) · [IDLE](https://docs.python.org/3.13/library/idle.html)
