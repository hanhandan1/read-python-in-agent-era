[简体中文](../../appendix/toolkit.md) · [Contents](../SUMMARY.md)

# Reading libraries through a task

[Workshop · 1.2](../appendix/studio.md)

Run the standard-library lesson first. This is a selection and source-reading guide. Choose the component you need.

[Five runnable framework labs](frameworks.md)

## Processes and files

`os` · `sys` · `pathlib` · `subprocess` · `psutil`

Write down the working directory and argument list. Choose the interpreter with sys.executable. Inspect the status from subprocess.run. Use psutil to separate CPU time from waiting and pathlib to name paths before checking the environment through os.

[129 Linux pipes and exit codes](../book/129%20Linux%20pipes%20and%20exit%20codes.md)

## Command line

`argparse` · `rich` · `typer`

Turn tokens into fields before formatting results with Rich outside business logic. Typer declares commands from signatures. Test empty input and check a nonzero exit on usage errors.

[130 From a script to a command-line question](../book/130%20From%20a%20script%20to%20a%20command%20line%20question.md)

## From signature to lifetime

`inspect` · `importlib` · `functools` · `contextlib` · `abc` · `typing` · `dataclasses` · `enum`

Check distribution metadata, inspect.signature and the __wrapped__ chain retained by functools.wraps. Use abc for requirements, typing for contracts, dataclasses for fields and enum for named states. Follow contextlib to cleanup under failure.

[133 Binding tool arguments with inspect](../book/133%20Binding%20tool%20arguments%20with%20inspect.md)

## Loading configuration

`pydantic` · `pydantic-settings` · `python-dotenv` · `PyYAML` · `jsonschema`

Start with the five labs. Read key-value pairs with dotenv_values and YAML with yaml.safe_load. Follow BaseSettings through source precedence. Compare a string three and integer eleven to separate strictness from range. Use jsonschema.validate for external contracts and test a missing required field.

[134 Environments and dependency constraints](../book/134%20Environments%20and%20dependency%20constraints.md)

## Network boundaries

`json` · `re` · `fastapi` · `uvicorn` · `requests` · `httpx` · `websockets`

Trace the route decorator to the parameter model and the ASGI handoff from Uvicorn. Use Requests for synchronous calls or inject an HTTPX mock. WebSockets carry two-way messages. Parse documents with json and use re only for constrained fields.

[136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

## Storage boundaries

`sqlite3` · `sqlalchemy` · `alembic` · `redis` · `aiosqlite` · `asyncpg` · `pymongo`

Separate the SQLAlchemy Session from the transaction after trying SQLite. Alembic versions schema changes. Locate awaits in aiosqlite or asyncpg. Compare expiring Redis keys with document queries via PyMongo. Repeat a write and reconnect to test durability.

[137 Unique constraints and duplicate writes](../book/137%20Unique%20constraints%20and%20duplicate%20writes.md)

## Local inference

`numpy` · `pandas` · `torch` · `transformers` · `llama-cpp-python` · `safetensors`

Verify arithmetic with lists and shapes with NumPy. Align evaluation rows by ID in pandas. Check tensor devices in PyTorch and separate evaluation mode from disabling gradients. Transformers loads tokenizers and models separately. safetensors stores tensors. llama-cpp-python can use compatible local GGUF weights.

[139 Local inference and output projection](../book/139%20Local%20inference%20and%20output%20projection.md)

## Model clients

`openai` · `anthropic` · `litellm` · `tiktoken`

Test adapters with fixed replies. Follow responses.create in OpenAI and messages.create in Anthropic. LiteLLM can centralize provider adapters. Check tool events and stop fields individually. Match the tiktoken encoding to the model and avoid pricing from character counts.

[140 Model SDK response adapters](../book/140%20Model%20SDK%20response%20adapters.md)

## Concurrency and protocol

`mcp` · `asyncio` · `concurrent.futures`

Initialize the async client, list tools, validate against inputSchema and then call the chosen tool. Register typed server functions first. Trace async context exit. Cancelling a wait for thread-pool work does not guarantee that the worker stopped.

[144 MCP client and server roles](../book/144%20MCP%20client%20and%20server%20roles.md)

## Document extraction

`pypdf` · `python-docx` · `openpyxl` · `beautifulsoup4` · `markdown-it-py`

Extract PDF text by page, Word paragraphs, Excel rows per sheet, selected HTML nodes and Markdown heading structure. Attach source and page or row IDs. Flag scanned pages with no text layer instead of indexing empty evidence.

[146 Vector retrieval with an evidence threshold](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)

## Retrieval components

`sentence-transformers` · `faiss-cpu` · `chromadb` · `qdrant-client` · `rank-bm25` · `llama-index`

Encode documents and queries in a shared space. Map FAISS distances and row indices back to source IDs. Apply metadata filters in Chroma or Qdrant. Compare BM25 on exact terms. Trace loading into retrieval in LlamaIndex. Keep no-hit cases.

[146 Vector retrieval with an evidence threshold](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)

## Framework reading

`langchain` · `langgraph` · `openai-agents` · `pydantic-ai` · `crewai`

Start with tool arguments in LangChain and locate nodes, edges and reducers in LangGraph. Follow one Runner turn in the Agents SDK through tool results and handoffs. Compare structured results in Pydantic AI with roles and tasks in CrewAI. Identify the retry owner on each failure path.

[148 Reading framework scheduling through state graphs](../book/148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)

## Automation

`playwright` · `watchdog` · `Pillow` · `paramiko`

Verify unique browser targets. Coalesce bursts of watchdog events by path. Inspect image dimensions with Pillow. A screenshot alone is weak evidence of success. Paramiko crosses a remote boundary. Verify the host first. These exercises make no remote connection.

[149 Previewing browser and file actions](../book/149%20Previewing%20browser%20and%20file%20actions.md)

## Code navigation

`ast` · `tree-sitter` · `libcst` · `GitPython` · `ripgrep` · `LSP`

Narrow the file set with ripgrep. Use ast for structure, Tree-sitter for incremental parsing, LibCST for formatting and LSP for definitions and references. Include untracked files in a GitPython review.

[150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md)

## Inputs and authorization

`cryptography` · `keyring` · `PyJWT` · `casbin` · `bandit` · `pip-audit` · `markupsafe` · `defusedxml`

Use system credential storage and maintained cryptography libraries. Verify token issuer, audience, lifetime and allowed algorithms. Casbin evaluates subject, object and action. Review code with Bandit and dependencies with pip-audit. Use MarkupSafe for HTML text and defusedxml for untrusted XML.

[151 Binding approval to a specific edit](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md)

## Retry limits

`tenacity` · `datetime` · `uuid`

Keep a stable UUID per task and timezone-aware timestamps. In Tenacity inspect retry, stop and wait separately. Bound exponential backoff and retry only transient failures. Test the last attempt and deadline with a fake clock.

[152 Checkpoints and failure recovery](../book/152%20Checkpoints%20and%20failure%20recovery.md)

## Testing and debugging

`pytest` · `pytest-asyncio` · `pytest-cov` · `respx` · `ruff` · `mypy` · `debugpy` · `unittest`

Parameterize both sides of a boundary. Await coroutines with pytest-asyncio, mock HTTPX with respx and inspect uncovered branches with pytest-cov. Use Ruff for linting, mypy for types and local debugpy breakpoints for arguments. Keep an offline unittest regression.

[153 Evaluation sets and false approvals](../book/153%20Evaluation%20sets%20and%20false%20approvals.md)

## Operations

`logging` · `structlog` · `opentelemetry-sdk` · `docker` · `collections`

Set levels with logging and bind task IDs in structlog. Correlate spans with OpenTelemetry and count outcomes with collections.Counter. Leave secrets and prompts out. Pin dependencies in Docker images and configure health checks and resource limits at runtime.

[155 Deployment and tail latency](../book/155%20Deployment%20and%20tail%20latency.md)

## Follow the installed implementation

Use only trusted environments. Start with a bundled function and substitute an installed public entry to inspect your actual version. Native extensions may lack Python source.

```python
import inspect
from contextlib import contextmanager
print(inspect.signature(contextmanager))
print(inspect.getsourcefile(contextmanager))
```

Record inputs, failure branches and results at the call site. Test success, a missing field and a timeout to see whether the framework repeats the action.


## 01 · From a tool declaration to dispatch

Start with chapter 133. This optional lab needs a compatible LangChain Core environment. Wrap a function, inspect its call log, then invoke once. Expect an empty list followed by four and a single book entry. If the log already contains an entry, inspect parentheses evaluated during registration.

```python
from langchain_core.tools import tool

calls = []

@tool
def count(text: str) -> int:
    """Count characters in one label."""
    calls.append(text)
    return len(text)

print(calls)
print(count.invoke({"text": "book"}), calls)
```

Inspect type(count) and count.args_schema. Locate the implementation with inspect.getsourcefile(type(count).invoke). Follow input validation into the function. Compare an empty string with a missing text key. Only the latter omits a field.

## 02 · Checking a LangGraph reducer with one node

Chapter 148 added a delta to prior steps. Attach that rule as field metadata in a compatible langgraph environment. Seed read and let the node return only test. Expect both events in order.

```python
from operator import add
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    steps: Annotated[list[str], add]

def verify(state: State):
    return {"steps": ["test"]}

builder = StateGraph(State)
builder.add_node("verify", verify)
builder.add_edge(START, "verify")
builder.add_edge("verify", END)
app = builder.compile()
print(app.invoke({"steps": ["read"]})["steps"])
```

Find the mapping populated by StateGraph.add_node. Inspect the object returned by compile. Start at type(app).invoke and follow the execution stream to the node update. Replacing the annotation with plain list[str] removes the additive reducer. Expect just test after a single write.

## 03 · Tracing Runner without a model call

With a compatible openai-agents installation, inspect the local runner without constructing a model client. Check that the source file belongs to your chosen environment before tracing the loop and its exits.

```python
import inspect
from agents import Runner

entry = inspect.unwrap(Runner.run)
print(inspect.signature(entry))
print(inspect.getsourcefile(entry))
lines, first = inspect.getsourcelines(entry)
for number, line in enumerate(lines, first):
    if "await " in line or "return " in line:
        print(number, line.strip())
```

Locations vary by installed version. If the method delegates, follow the awaited callable. Diagram final output, continuation with tool results, a handoff and the turn limit. Compare chapter 141 to separate proposals from effects. A text match may land inside a docstring. Verify it in context.

## 04 · Move chapter 154 into a TypeScript view

Treat incoming browser and desktop WebView events as unknown values. Narrow the type before reading fields. Return the prior view for invalid events.

```typescript
function accept(current: number, view: string, event: unknown): string {
  if (typeof event !== "object" || event === null) return view
  if (!("id" in event) || event.id !== current) return view
  if (!("text" in event) || typeof event.text !== "string") return view
  return event.text
}

let view = "loading"
view = accept(2, view, { id: 2, text: "new" })
view = accept(2, view, { id: 1, text: "old" })
console.log(view)
```

Expect new. Changing the second ID to two lets both events through and leaves old. That exposes a separate ordering problem within a single request. Test this pure function separately. Render the result with textContent and enforce privileges in the desktop host.
