[简体中文](../../../projects/assistant/README.md) · [Contents](../../SUMMARY.md)

# A coding assistant for one comparison

Chapter 158 isolates the upper bound. Here 0 must also fail. Reproduce the original error with 3, rule out the wider fix with 4, then check the lower bound with 0 and 1.

[Workshop · 1.2](../../appendix/studio.md) · [steps.py](../../../projects/assistant/steps.py)

From the repository root

```powershell
python projects/assistant/steps.py 16
```

**Task**　Allow attempts one through three and reject zero and four. The original rejects three. Work in this project directory. Inspect the candidate before granting approval for the fixed change. Your source files remain untouched.

[Main program](main.py) · [MCP client and server](bridge.py) · [Independent tests](test_main.py)

```powershell
python main.py
python main.py --approve-demo
python main.py unknown
python -m unittest -v
```

## Follow the project as it grows

|Chapters|Find this in the code|Check it yourself|
|---|---|---|
|001, 029, 130|main passes the question to run. Move from a fixed script to a CLI argument.|An unknown question ends before testing.|
|138–142|request_model is an optional proposer. The default policy tries four and then three. A model can propose only a number.|Inject a function returning 99 and observe rejection.|
|143–146|SKILL declares capabilities. The tool registry permits retrieval and symbol inspection. Keyword retrieval supplies evidence alongside the source.|Substitute incorrect text under the same ID and check the evidence gate.|
|147–150|A proposer suggests a bound and a deterministic reviewer checks protected cases. observe reads function names and lines from the AST.|Compare symbols with the source. Both roles cooperate within one process.|
|151–153|check writes fixed candidates and tests in a temporary folder. A subprocess checks only these fixtures. Approval binds filename, original and candidate.|Try stale approval and the outside boundary.|
|154–158|Read the events and diff. Distinguish testing from approval and actual deployment.|Only a temporary copy is verified. The folder is cleaned up on exit.|

## Follow one failure

The baseline reports False and input three. The first candidate allows four so the failure moves to four. The next proposal tightens the upper bound and passes all five inputs. Read the diff. The first run ends with Review required. Only the explicit demo approval yields Verified in a temporary copy. With three turns the loop stops before the second patch.

## Optional integrations

The default path has no network or usage fees. The memory flag `--memory` creates or appends to history.sqlite3 in this directory. Read the demo events in rowid order. A receipt cannot grant new authority. Default storage is in memory. Run twice with `--memory`, granting `--approve-demo` only on the first run. A previous approval brings the known candidate forward, but the second run still repeats the tests and requests review.

With a compatible mcp SDK installed separately, `python main.py --mcp` starts the server over standard streams. Follow initialization, discovery and lookup in bridge.py. Keep server diagnostics off the protocol stream. The host rechecks returned evidence.

The optional provider requires a compatible OpenAI Responses SDK and credentials. Supplying `--model` and a valid model name sends the fixed rule and teaching source to the provider and may incur charges. Keep credentials out of source and never substitute private code. Only the numeric bound can influence candidate selection. No model-generated code is executed.


Compare the [source labs](../../appendix/toolkit.md) to this implementation. Verify tool input, reduction and event order separately.
