[简体中文](../../appendix/studio.md) · [Contents](../SUMMARY.md)

# Workshop · 1.1

[Open the local reader](../../visualizations/index.html)

Open Studio and Paths. Select a token to inspect it, a line number to toggle a breakpoint or use arrow keys to step. Predict the outcome before switching examples. In My study, export notes, missed tasks and mastery. Import merges learning data and retains prior notes.

The 115 labs use 115 chapters of recorded Python main-thread events. Of these, 29 also offer adjustable simulations. The original 16 walkthroughs remain in their labs. The editor simulates a small syntax subset. Save a .py file for full local Python. Models, services and approvals use fixtures. Export before moving the reader, since storage may depend on the path.

## Four starting points

**038** · [019 Missing fields in dictionaries](../book/019%20Missing%20fields%20in%20dictionaries.md)　Missing score or explicit None?

**005** · [045 Why do two sessions share a history?](../book/045%20Why%20do%20two%20sessions%20share%20a%20history.md)　Which history do the sessions share?

**014** · [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)　Which bytes remain in the buffer?

**016** · [158 Closing the repair loop](../book/158%20Closing%20the%20repair%20loop.md)　Why test 4 after fixing 3?

## Eight levels of code review

### Read a symbol

Mark assignment, lookup and comparison. Test a null score and an absent key. Report membership, value and whether adding ten succeeds.

[003 What happens to the old value when a name changes?](../book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md) · [019 Missing fields in dictionaries](../book/019%20Missing%20fields%20in%20dictionaries.md)

### Follow a branch

Place a valid record after a bad one. Predict the last output with continue and break. Identify skipped lines.

[022 Which matching rule wins?](../book/022%20Which%20matching%20rule%20wins.md) · [023 Tracking a growing list of results](../book/023%20Tracking%20a%20growing%20list%20of%20results.md) · [026 Skip one item or stop the search?](../book/026%20Skip%20one%20item%20or%20stop%20the%20search.md)

### Trace a value

Tabulate arguments, local names and return values. Add a row for each recursive call. Check returns in reverse.

[029 When does a function run?](../book/029%20When%20does%20a%20function%20run.md) · [031 How a default list remembers the previous user](../book/031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md) · [035 Following recursion through the call stack](../book/035%20Following%20recursion%20through%20the%20call%20stack.md)

### Read a file

Start at the entry guard. Separate work done on import from work triggered by the command.

[064 Which name does import introduce?](../book/064%20Which%20name%20does%20import%20introduce.md) · [066 What does the main guard prevent?](../book/066%20What%20does%20the%20main%20guard%20prevent.md) · [113 Following calls from entry point to data source](../book/113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

### Read across modules

Follow answer and then search below. Identify the citation owner. Trace a miss as well.

[113 Following calls from entry point to data source](../book/113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md) · [121 Library assistant 2 · Filtering by access rights](../book/121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md) · [126 Library assistant 7 · Rerunning tests after a merge](../book/126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md)

### Enter a framework

Find the entry point, signature, callback and state reducer. Write a two-call assertion that separates replacement from append.

[133 Binding tool arguments with inspect](../book/133%20Binding%20tool%20arguments%20with%20inspect.md) · [135 Adapters and dependency injection](../book/135%20Adapters%20and%20dependency%20injection.md) · [148 Reading framework scheduling through state graphs](../book/148%20Reading%20framework%20scheduling%20through%20state%20graphs.md) · [156 Following entry points in an open-source package](../book/156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

### Review a proposed patch

Label the target, inputs, write scope, grant and effects. List every boundary whose behavior changes with the comparator.

[116 Spotting behavior changes in a Git diff](../book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md) · [119 Following tool permissions to side effects](../book/119%20Following%20tool%20permissions%20to%20side%20effects.md) · [150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md) · [151 Binding approval to a specific edit](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md)

### Verify independently

Reproduce failure first, then prove a wrong candidate fails. Record the failing example, diff, regression result and limitations.

[117 Turning a bug into a regression test](../book/117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · [153 Evaluation sets and false approvals](../book/153%20Evaluation%20sets%20and%20false%20approvals.md) · [157 Reviewing an AI-generated change](../book/157%20Reviewing%20an%20AI%20generated%20change.md) · [158 Closing the repair loop](../book/158%20Closing%20the%20repair%20loop.md)

## Deep dives

### CPU, memory and files

The OS resolves the path. Bytes enter a buffer before decoding. AπB takes four UTF-8 bytes. Two bytes split a character. Three decode correctly but omit B. Compare these failures.

[007 From source code to bytecode](../book/007%20From%20source%20code%20to%20bytecode.md) · [127 Bytes in memory and files on disk](../book/127%20Bytes%20in%20memory%20and%20files%20on%20disk.md) · [128 Linux paths and working directories](../book/128%20Linux%20paths%20and%20working%20directories.md) · [129 Linux pipes and exit codes](../book/129%20Linux%20pipes%20and%20exit%20codes.md)

### Processes, threads and frames

Processes have separate address spaces. Threads normally share one while keeping separate stacks. Returning removes one active frame. Objects can outlive it through other references. Compare serialized and shallow copies of nested data.

[035 Following recursion through the call stack](../book/035%20Following%20recursion%20through%20the%20call%20stack.md) · [085 Who is waiting for whom?](../book/085%20Who%20is%20waiting%20for%20whom.md) · [086 Collecting results from a thread pool](../book/086%20Collecting%20results%20from%20a%20thread%20pool.md) · [087 Process boundaries and the GIL](../book/087%20Process%20boundaries%20and%20the%20GIL.md)

### Identity and collection

Use is for identity and == for equality. Remove one path to a list and count remaining paths. CPython reference counting handles many objects. Cyclic collection checks reachability of cycles. Close resources explicitly.

[003 What happens to the old value when a name changes?](../book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md) · [021 Why did the backup change too?](../book/021%20Why%20did%20the%20backup%20change%20too.md) · [045 Why do two sessions share a history?](../book/045%20Why%20do%20two%20sessions%20share%20a%20history.md) · [132 Closure cells in bytecode](../book/132%20Closure%20cells%20in%20bytecode.md)

### Bytecode and closures

Check whether the outer call returns a value or a function. Inspect co_freevars for captured names. Replace the expression with a constant and compare. Interpret the operation instead of memorizing version-specific opcodes.

[007 From source code to bytecode](../book/007%20From%20source%20code%20to%20bytecode.md) · [034 How a closure remembers the last call](../book/034%20How%20a%20closure%20remembers%20the%20last%20call.md) · [132 Closure cells in bytecode](../book/132%20Closure%20cells%20in%20bytecode.md)

### Lists, trees and graphs

A linked list follows successors. Trees branch. Graphs can revisit vertices and form cycles. In unweighted BFS, mark distance on discovery before enqueueing. Each vertex enters once. Adjacency-list traversal costs O(V + E).

[017 When does a list change in place?](../book/017%20When%20does%20a%20list%20change%20in%20place.md) · [020 Finding duplicates and gaps with sets](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [090 Who takes a task from the queue?](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md) · [131 A queue for shortest dependency paths](../book/131%20A%20queue%20for%20shortest%20dependency%20paths.md)

### Search and sort costs

A scan can inspect n items. A sorted-array binary search halves the remaining range. Sorting first may cost more for one query. For repeated queries account for index maintenance too. Try missing keys beyond both ends.

[040 The key function behind a sort](../book/040%20The%20key%20function%20behind%20a%20sort.md) · [077 The most frequent tool and the first tool](../book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md) · [083 Who fills in SQL placeholders?](../book/083%20Who%20fills%20in%20SQL%20placeholders.md) · [131 A queue for shortest dependency paths](../book/131%20A%20queue%20for%20shortest%20dependency%20paths.md)

### Generators, decorators and descriptors

Yield suspends a generator with locals intact. Decoration replaces a name at definition time. A function on a class binds through the descriptor protocol. Compare obj.run(x) with type(obj).run(obj, x), then verify the wrapper returns the result.

[044 Who supplies self in a method call?](../book/044%20Who%20supplies%20self%20in%20a%20method%20call.md) · [051 Where does execution resume after yield?](../book/051%20Where%20does%20execution%20resume%20after%20yield.md) · [053 Where does a decorated name point?](../book/053%20Where%20does%20a%20decorated%20name%20point.md) · [054 How a decorator with arguments is built](../book/054%20How%20a%20decorator%20with%20arguments%20is%20built.md)

### How classes are built

The class body populates a namespace. The metaclass uses the name, bases and namespace to construct the class. Usually that metaclass is type. Compare type(Chat) and type(Chat()) and locate the creation of history.

[043 Why create two instances of the same class?](../book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md) · [045 Why do two sessions share a history?](../book/045%20Why%20do%20two%20sessions%20share%20a%20history.md) · [046 Finding the next implementation with super()](../book/046%20Finding%20the%20next%20implementation%20with%20super.md) · [049 What can an abstract class enforce?](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

### Cancellation and cleanup

Coroutines can yield at suspension points. Requested cancellation may surface at a later suspension point. Clean up in finally and propagate cancellation. Compare elapsed time, outcomes and resource cleanup separately.

[028 Who releases resources when a read fails?](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [055 What happens when a with block ends?](../book/055%20What%20happens%20when%20a%20with%20block%20ends.md) · [088 When does a coroutine start running?](../book/088%20When%20does%20a%20coroutine%20start%20running.md) · [089 Waiting for tasks with gather()](../book/089%20Waiting%20for%20tasks%20with%20gather.md)

### Layers and dependency injection

Pass a reader to the business rule. A fixture and a real provider adapt different formats to the same shape. Test success, absence and timeout first. Test adapter format failures separately.

[048 Composition with a retriever and an assistant](../book/048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [061 Expressing caller requirements with Protocol](../book/061%20Expressing%20caller%20requirements%20with%20Protocol.md) · [100 Where does a model call begin and end?](../book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [135 Adapters and dependency injection](../book/135%20Adapters%20and%20dependency%20injection.md)

### Network boundaries

For a fresh HTTPS connection over TCP, resolve the host, establish TCP and negotiate TLS before exchanging HTTP content. Status describes only one layer. Decode, parse and validate the body independently.

[078 What happens to & in a search query?](../book/078%20What%20happens%20to%20in%20a%20search%20query.md) · [079 When is an HTTP request actually sent?](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · [080 Is HTTP 200 enough to trust an answer?](../book/080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md) · [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

### Byte streams, SSE and WebSocket

A read can contain part of a message or several. Newline-delimited JSON separates records by line. SSE dispatches at blank lines and joins data fields. Bidirectional WebSocket messages can span frames. Count application events rather than reads.

[079 When is an HTTP request actually sent?](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · [100 Where does a model call begin and end?](../book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md) · [140 Model SDK response adapters](../book/140%20Model%20SDK%20response%20adapters.md)

### Transactions and connection pools

Group both transfer updates in one transaction. Roll back if the second fails. Uniqueness protects identifiers and isolation determines visibility. End a transaction before returning the connection to a pool.

[083 Who fills in SQL placeholders?](../book/083%20Who%20fills%20in%20SQL%20placeholders.md) · [084 Using two reads to see transaction boundaries](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md) · [137 Unique constraints and duplicate writes](../book/137%20Unique%20constraints%20and%20duplicate%20writes.md)

### Embeddings to attention

Look up vectors by token ID and incorporate position. Scale QKᵀ by the square root of key width, mask, apply row-wise softmax and multiply by V. Try weights [1, 0] and verify that the output equals the first value.

[092 How many tokens are in a sentence?](../book/092%20How%20many%20tokens%20are%20in%20a%20sentence.md) · [095 How attention combines clues](../book/095%20How%20attention%20combines%20clues.md) · [138 Vector shapes and embedding lookup](../book/138%20Vector%20shapes%20and%20embedding%20lookup.md) · [139 Local inference and output projection](../book/139%20Local%20inference%20and%20output%20projection.md)

### One transformer block

A common pre-normalized block applies multi-head attention to normalized input, adds a residual, then applies normalization, a feed-forward network and another residual. Check shapes at both additions. A final vocabulary projection maps hidden states to scores.

[095 How attention combines clues](../book/095%20How%20attention%20combines%20clues.md) · [096 From candidate scores to the next token](../book/096%20From%20candidate%20scores%20to%20the%20next%20token.md) · [139 Local inference and output projection](../book/139%20Local%20inference%20and%20output%20projection.md)

### KV cache and quantization

Autoregressive decoding can retain earlier keys and values. Project the new position while still reading history. Per layer and sequence, count about 2 × positions × KV heads × head width elements. Lower precision saves space but introduces error. Re-evaluate on fixed cases.

[093 Dividing up the context window](../book/093%20Dividing%20up%20the%20context%20window.md) · [138 Vector shapes and embedding lookup](../book/138%20Vector%20shapes%20and%20embedding%20lookup.md) · [139 Local inference and output projection](../book/139%20Local%20inference%20and%20output%20projection.md)

### Plans, context and memory

Break plans into verifiable steps with budgets. Preserve goals, outstanding work and evidence IDs during compression. Scope memory by user, task and expiration. Verify with another identity and the exact expiry boundary.

[099 Who chooses the agent’s next step?](../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · [105 Memory, planning and stopping conditions](../book/105%20Memory%20planning%20and%20stopping%20conditions.md) · [141 Writing an agent observation loop](../book/141%20Writing%20an%20agent%20observation%20loop.md) · [142 Choosing prompt context](../book/142%20Choosing%20prompt%20context.md) · [143 Memory isolation and expiry](../book/143%20Memory%20isolation%20and%20expiry.md)

### Recovery and deployment

Pin dependencies and build a reproducible image. Run offline regression in CI before staging. Record revision, request IDs, failure rate, tail latency and rollback criteria. Simulate a timeout and verify that a receipt prevents duplicate writes.

[111 Retries, budgets and duplicate charges](../book/111%20Retries%20budgets%20and%20duplicate%20charges.md) · [152 Checkpoints and failure recovery](../book/152%20Checkpoints%20and%20failure%20recovery.md) · [153 Evaluation sets and false approvals](../book/153%20Evaluation%20sets%20and%20false%20approvals.md) · [155 Deployment and tail latency](../book/155%20Deployment%20and%20tail%20latency.md)

## Reading libraries

The first eleven units use Pydantic v2. Follow the complete local example in [validated_call.py](../../frameworks/validated_call.py)

### 01 · Validation boundaries

Annotations alone do not check dictionary values. In the complete example below, follow raw to lookup and compare field types before and after model_validate.

[057 What do type annotations guarantee?](../book/057%20What%20do%20type%20annotations%20guarantee.md) · [063 Validating an unknown page count](../book/063%20Validating%20an%20unknown%20page%20count.md)

### 02 · BaseModel

Annotations declare fields. Arguments describes a tool input and each instance holds one call. Remove page entirely and compare the error with an explicit None.

[043 Why create two instances of the same class?](../book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md) · [062 Where do dataclass methods come from?](../book/062%20Where%20do%20dataclass%20methods%20come%20from.md)

### 03 · Field

ge and le include the endpoints. min_length checks length. Try pages 0, 1, 10 and 11. Both boundary values must pass.

[012 Will a request at the limit pass?](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md) · [058 Optional arguments and nullable values](../book/058%20Optional%20arguments%20and%20nullable%20values.md)

### 04 · Conversion

Pass the string 3 in default mode. Inspect the result type. A normalized integer does not prove the sender supplied an integer.

[004 Why does typing 3 give us 33?](../book/004%20Why%20does%20typing%203%20give%20us%2033.md) · [057 What do type annotations guarantee?](../book/057%20What%20do%20type%20annotations%20guarantee.md)

### 05 · Strict input

Use strict=True for the same Python mapping. Pass text 3, integer 3 and True to page. Only the integer should pass.

[063 Validating an unknown page count](../book/063%20Validating%20an%20unknown%20page%20count.md) · [098 Checking structured output](../book/098%20Checking%20structured%20output.md)

### 06 · Nested input

Call contains a name and an Arguments object. Break args.page. Follow the error location tuple from the envelope down to the leaf.

[059 Describing a dictionary with TypedDict](../book/059%20Describing%20a%20dictionary%20with%20TypedDict.md) · [101 Required fields in a tool description](../book/101%20Required%20fields%20in%20a%20tool%20description.md)

### 07 · Custom validation

A space satisfies a minimum length of one. trim_topic checks again after stripping and returns the normalized string. Dropping return would break the contract.

[016 Splitting and rejoining a configuration line](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [053 Where does a decorated name point?](../book/053%20Where%20does%20a%20decorated%20name%20point.md)

### 08 · Serialization

model_dump supplies Python arguments. model_dump_json creates text. Round-trip through model_validate_json and compare the resulting model.

[073 What do the quotes in JSON contain?](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · [101 Required fields in a tool description](../book/101%20Required%20fields%20in%20a%20tool%20description.md)

### 09 · Error locations

Report loc and type. The sample selects the first issue. For a batch, enumerate issues without exposing raw private values.

[027 How exceptions change control flow](../book/027%20How%20exceptions%20change%20control%20flow.md) · [115 Finding the error in a traceback](../book/115%20Finding%20the%20error%20in%20a%20traceback.md)

### 10 · Trace the implementation

Locate local source with inspect.getsourcefile(BaseModel). Follow the arguments and return path of model_validate. At a native boundary, record the inputs and observed errors.

[132 Closure cells in bytecode](../book/132%20Closure%20cells%20in%20bytecode.md) · [133 Binding tool arguments with inspect](../book/133%20Binding%20tool%20arguments%20with%20inspect.md) · [156 Following entry points in an open-source package](../book/156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

### 11 · Tool dispatch

Valid arguments do not grant permission. Change name to edit and verify the allowlist rejects a well-formed call. Add an unexpected args key to test the extra-field rule.

[102 Resolving a tool name to a function](../book/102%20Resolving%20a%20tool%20name%20to%20a%20function.md) · [145 Skill manifests and capabilities](../book/145%20Skill%20manifests%20and%20capabilities.md)

```python
"""Pydantic v2. Every case stays local. No tools run until validation succeeds."""
import inspect

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator


class Arguments(BaseModel):
    model_config = ConfigDict(extra="forbid")
    page: int = Field(ge=1, le=10)
    topic: str = Field(min_length=1)

    @field_validator("topic")
    @classmethod
    def trim_topic(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("blank topic")
        return value.strip()


class Call(BaseModel):
    name: str
    args: Arguments


def lookup(topic: str, page: int) -> str:
    return f"{topic} / {page}"


def dispatch(raw):
    call = Call.model_validate(raw, strict=True)
    if call.name != "lookup":
        raise LookupError(call.name)
    return lookup(**call.args.model_dump())


def main():
    sample = {"name": "lookup", "args": {"page": 3, "topic": "  Python "}}
    model = Call.model_validate(sample)
    assert Call.model_validate_json(model.model_dump_json()) == model
    assert Arguments.model_validate({"page": "3", "topic": "A"}).page == 3
    assert inspect.isfunction(BaseModel.model_validate.__func__)
    print(dispatch(sample))
    for change in [{"page": "3"}, {"page": True}, {"page": 11}, {"topic": " "}, {"extra": 1}]:
        try:
            dispatch({"name": "lookup", "args": sample["args"] | change})
        except ValidationError as error:
            issue = error.errors()[0]
            print(".".join(issue["loc"]), issue["type"])
        else:
            raise AssertionError(change)
    try:
        dispatch(sample | {"name": "edit"})
    except LookupError:
        print("blocked")
    else:
        raise AssertionError("tool gate")


if __name__ == "__main__":
    main()
```

### pathlib, json and re

Read text through Path. Parse JSON before applying a pattern to a single field. Separate a missing file, malformed JSON and a field mismatch by their earliest failure.

[071 Reading path components with pathlib](../book/071%20Reading%20path%20components%20with%20pathlib.md) · [073 What do the quotes in JSON contain?](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · [074 Extracting an ID from a log with a regex](../book/074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)

### inspect, ast and dis

Use signatures for contracts, syntax trees for definitions and bytecode for value access. Rename a function and then change a constant. Compare the three views.

[007 From source code to bytecode](../book/007%20From%20source%20code%20to%20bytecode.md) · [132 Closure cells in bytecode](../book/132%20Closure%20cells%20in%20bytecode.md) · [133 Binding tool arguments with inspect](../book/133%20Binding%20tool%20arguments%20with%20inspect.md) · [150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md)

### asyncio and logging

Log creation, first execution and completion with request IDs. Compare chronology with gather result order.

[075 Why is the log message missing?](../book/075%20Why%20is%20the%20log%20message%20missing.md) · [088 When does a coroutine start running?](../book/088%20When%20does%20a%20coroutine%20start%20running.md) · [089 Waiting for tasks with gather()](../book/089%20Waiting%20for%20tasks%20with%20gather.md)

### dataclasses and TypedDict

Use TypedDict to describe mapping shape. Inspect dataclass for instance methods and default factories. Validate untrusted data separately.

[059 Describing a dictionary with TypedDict](../book/059%20Describing%20a%20dictionary%20with%20TypedDict.md) · [062 Where do dataclass methods come from?](../book/062%20Where%20do%20dataclass%20methods%20come%20from.md)

### requests, HTTPX and aiohttp

Trace session lifetime through send, timeout, read and close. Compare synchronous requests with async context management. Test invalid JSON in a successful reply and cancellation during streaming.

[079 When is an HTTP request actually sent?](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · [080 Is HTTP 200 enough to trust an answer?](../book/080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md) · [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

### FastAPI, Uvicorn and WebSocket

Separate connection handling, routing and application logic. Check method and path before model validation. For persistent connections, handle disconnects and cancel pending work.

[082 Mapping a route to a handler](../book/082%20Mapping%20a%20route%20to%20a%20handler.md) · [135 Adapters and dependency injection](../book/135%20Adapters%20and%20dependency%20injection.md) · [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

### SQLite, SQLAlchemy and Redis

Verify commit and rollback in SQLite. Find the ORM session and the actual commit. Give cached entries separate keys and expiry. Simulate a stale cache after a database change.

[083 Who fills in SQL placeholders?](../book/083%20Who%20fills%20in%20SQL%20placeholders.md) · [084 Using two reads to see transaction boundaries](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md) · [137 Unique constraints and duplicate writes](../book/137%20Unique%20constraints%20and%20duplicate%20writes.md) · [143 Memory isolation and expiry](../book/143%20Memory%20isolation%20and%20expiry.md)

### OpenAI, Anthropic and LiteLLM

Start with fixtures for text, proposed calls and empty responses. Normalize at the adapter, retaining the stop reason and keeping tool calls distinct from text.

[100 Where does a model call begin and end?](../book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [135 Adapters and dependency injection](../book/135%20Adapters%20and%20dependency%20injection.md) · [140 Model SDK response adapters](../book/140%20Model%20SDK%20response%20adapters.md)

### MCP SDK

Find initialization, discovery and invocation in bridge.py. Trace where a mismatched reply must stop. Validate the result shape separately.

[104 Tracing MCP messages to a tool](../book/104%20Tracing%20MCP%20messages%20to%20a%20tool.md) · [144 MCP client and server roles](../book/144%20MCP%20client%20and%20server%20roles.md)

### LangChain, LangGraph and Agents SDK

Trace a wrapped tool, a state node and the runner entry. Identify who owns retry limits, merges messages and performs calls. Replay a duplicate result.

[099 Who chooses the agent’s next step?](../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · [141 Writing an agent observation loop](../book/141%20Writing%20an%20agent%20observation%20loop.md) · [148 Reading framework scheduling through state graphs](../book/148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)

### FAISS, Chroma and Qdrant

Fix three labeled vectors. Compute similarity manually before comparing metric direction and filtering. Hide the best match and count survivors.

[097 How embedding directions capture similarity](../book/097%20How%20embedding%20directions%20capture%20similarity.md) · [106 Chunking evidence for RAG](../book/106%20Chunking%20evidence%20for%20RAG.md) · [107 Why ranking can miss the answer](../book/107%20Why%20ranking%20can%20miss%20the%20answer.md) · [146 Vector retrieval with an evidence threshold](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)

### Playwright and GitPython

Assert locator uniqueness before UI actions. Inspect working state and diff before repository operations. Change the button count or proposed patch to invalidate a plan.

[116 Spotting behavior changes in a Git diff](../book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md) · [149 Previewing browser and file actions](../book/149%20Previewing%20browser%20and%20file%20actions.md) · [151 Binding approval to a specific edit](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md)

### LibCST and tree-sitter

Use a file with comments, nested functions and duplicate names. Compare concrete syntax with AST. Record scope, ranges and formatting preservation.

[150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md) · [156 Following entry points in an open-source package](../book/156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

### pytest, Ruff, mypy and debugpy

Prepare a boundary failure, unused import, type mismatch and overwritten state. Use regression tests, linting, type checking and a breakpoint respectively. Each answers a different question.

[115 Finding the error in a traceback](../book/115%20Finding%20the%20error%20in%20a%20traceback.md) · [117 Turning a bug into a regression test](../book/117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · [153 Evaluation sets and false approvals](../book/153%20Evaluation%20sets%20and%20false%20approvals.md)

## The coding assistant in 18 stages

[steps.py](../../projects/assistant/steps.py) · [settings.json](../../projects/assistant/settings.json) · [main.py](../../projects/assistant/main.py)

From the repository root run a stage by number. Each can run independently with its shared modules. Replace 1 with any number through 18. Step 17 also accepts --gui. The examples use fixtures. Step 18 approves one fixed candidate only in a temporary copy.

```powershell
python projects/assistant/steps.py 1
python projects/assistant/steps.py 17 --gui
```

### 01 · First response

Return Ready and let the caller print it. Remove the CLI print and compare the terminal.

[001 Who reads the first line of code?](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md)

```python
def stage01():
    return "Ready"
```

### 02 · Question input

Add surrounding spaces. Locate trimming and formatting. Try a different positional question in main.py.

[002 Reading a call from its parentheses](../book/002%20Reading%20a%20call%20from%20its%20parentheses.md) · [029 When does a function run?](../book/029%20When%20does%20a%20function%20run.md) · [130 From a script to a command-line question](../book/130%20From%20a%20script%20to%20a%20command%20line%20question.md)

```python
def stage02():
    def answer(question):
        return "Topic: " + question.strip()

    return answer(QUESTION)
```

### 03 · Configuration

Locate settings.json beside the script. What breaks if the path depends on the working directory?

[071 Reading path components with pathlib](../book/071%20Reading%20path%20components%20with%20pathlib.md) · [073 What do the quotes in JSON contain?](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

```python
def stage03():
    settings = json.loads(Path(__file__).with_name("settings.json").read_text(encoding="utf-8"))
    if not isinstance(settings.get("question"), str):
        raise ValueError("question")
    return settings["question"]
```

### 04 · Model adapter

Use the fixture to inspect the payload and extracted reply. The real provider boundary in main.py is request_model and stays off by default.

[100 Where does a model call begin and end?](../book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [135 Adapters and dependency injection](../book/135%20Adapters%20and%20dependency%20injection.md) · [140 Model SDK response adapters](../book/140%20Model%20SDK%20response%20adapters.md)

```python
def stage04():
    def ask(text, send):
        return send({"input": text})["answer"]

    def fixture(payload):
        return {"answer": RULE if payload["input"] == QUESTION else "unknown"}

    return ask(stage03(), fixture)
```

### 05 · Streamed fragments

Yield words as a display fixture. Space splitting does not represent network or token boundaries. Compare chapter 136.

[051 Where does execution resume after yield?](../book/051%20Where%20does%20execution%20resume%20after%20yield.md) · [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

```python
def stage05():
    def stream(text):
        for word in text.split():
            yield word

    chunks = list(stream(stage04()))
    return " · ".join(chunks)
```

### 06 · Decide and observe

Look up evidence on the first turn and respond on the second. Which step disappears with a budget of one?

[099 Who chooses the agent’s next step?](../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · [141 Writing an agent observation loop](../book/141%20Writing%20an%20agent%20observation%20loop.md)

```python
def stage06():
    observation = None
    for turn in range(2):
        if observation is not None:
            return f"turn {turn + 1}: {observation}"
        observation = core.retrieve(QUESTION)
    raise RuntimeError("budget exhausted")
```

### 07 · Tool dispatch

Try an unknown name. Check that lookup stops before dispatch and argument keys are validated.

[101 Required fields in a tool description](../book/101%20Required%20fields%20in%20a%20tool%20description.md) · [102 Resolving a tool name to a function](../book/102%20Resolving%20a%20tool%20name%20to%20a%20function.md)

```python
def stage07():
    tools = {"lookup": core.retrieve}
    proposal = {"name": "lookup", "args": {"question": QUESTION}}
    if proposal["name"] not in tools:
        raise LookupError(proposal["name"])
    if set(proposal["args"]) != {"question"}:
        raise ValueError("arguments")
    return tools[proposal["name"]](**proposal["args"])[1]
```

### 08 · MCP pairing

The fixture models one tools/call. Compare initialization, discovery, invocation and errors in bridge.py.

[104 Tracing MCP messages to a tool](../book/104%20Tracing%20MCP%20messages%20to%20a%20tool.md) · [144 MCP client and server roles](../book/144%20MCP%20client%20and%20server%20roles.md)

```python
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
```

### 09 · Skill capabilities

Subtract grants from requirements. Add a missing capability and expect rejection before startup.

[145 Skill manifests and capabilities](../book/145%20Skill%20manifests%20and%20capabilities.md)

```python
def stage09():
    grants = {"read", "test"}
    missing = core.SKILL["needs"] - grants
    if missing:
        raise PermissionError(sorted(missing))
    return core.SKILL["name"] + ": " + ", ".join(sorted(grants))
```

### 10 · Retrieval with citations

Retrieve a fixed document by keywords. Validate its reference and contents before citation. Try a stale reference.

[106 Chunking evidence for RAG](../book/106%20Chunking%20evidence%20for%20RAG.md) · [108 Tracing a citation to the original sentence](../book/108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md) · [146 Vector retrieval with an evidence threshold](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)

```python
def stage10():
    key, text = json.loads(stage08())
    if key not in core.DOCS or core.DOCS[key] != text:
        raise ValueError("stale evidence")
    return f"[{key}] {text}"
```

### 11 · Scoped memory

Write and reopen a temporary SQLite file. The fixture cleans up. See the memory parameter in main.py for persistent runs.

[084 Using two reads to see transaction boundaries](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md) · [143 Memory isolation and expiry](../book/143%20Memory%20isolation%20and%20expiry.md)

```python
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
```

### 12 · Role handoff

The planner hands off a frozen proposal. The reviewer checks source and evidence. Both roles run locally without a second model.

[110 What agents pass to one another](../book/110%20What%20agents%20pass%20to%20one%20another.md) · [147 Versioned handoffs between agents](../book/147%20Versioned%20handoffs%20between%20agents.md)

```python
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
```

### 13 · Inspect source

Check top-level names and lines. Then try a nested function with the same name.

[150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md)

```python
def stage13():
    tree = ast.parse(core.SOURCE)
    definitions = [(node.name, node.lineno) for node in tree.body
                   if isinstance(node, ast.FunctionDef)]
    return repr(definitions)
```

### 14 · Minimal diff

Compare old and proposed lines. Minus removes and plus adds. Confirm only the upper check changes.

[116 Spotting behavior changes in a Git diff](../book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

```python
def stage14():
    from difflib import unified_diff
    old = core.SOURCE
    new = core.candidate(3)
    return "".join(unified_diff(old.splitlines(True), new.splitlines(True),
                                "rule.py", "rule.py")).strip()
```

### 15 · Approval and audit

Bind the grant to the path, original and proposal. A bound of four invalidates the receipt.

[119 Following tool permissions to side effects](../book/119%20Following%20tool%20permissions%20to%20side%20effects.md) · [151 Binding approval to a specific edit](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md)

```python
def stage15():
    grant = ("rule.py", core.SOURCE, core.candidate(3))

    def permitted(upper):
        return ("rule.py", core.SOURCE, core.candidate(upper)) == grant

    return f"candidate 4: {permitted(4)}, candidate 3: {permitted(3)}"
```

### 16 · Test and repair

Compare bounds four and three. Four wrongly passes input four. Three passes all five protected tests.

[117 Turning a bug into a regression test](../book/117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · [153 Evaluation sets and false approvals](../book/153%20Evaluation%20sets%20and%20false%20approvals.md)

```python
def stage16():
    results = []
    for upper in (4, 3):
        ok, reason = core.check(core.candidate(upper))
        results.append(f"{upper}: {reason}")
        if ok:
            break
    return "\n".join(results)
```

### 17 · Desktop preview

Print events by default. Add --gui for a desktop view. Its button previews a question and patch without granting permission.

[154 Ordering web and desktop events](../book/154%20Ordering%20web%20and%20desktop%20events.md)

```python
def stage17():
    status, events = core.run(QUESTION)
    return display(status, events)

def desktop():
    import tkinter as tk
    from tkinter import ttk
    root = tk.Tk()
    root.title("Py.Read · 1.1")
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
```

### 18 · Final acceptance

Compare review and approved-demo traces. Inspect the workspace. A passing temporary copy says nothing about deployment.

[157 Reviewing an AI-generated change](../book/157%20Reviewing%20an%20AI%20generated%20change.md) · [158 Closing the repair loop](../book/158%20Closing%20the%20repair%20loop.md)

```python
def stage18():
    status, events = core.run(QUESTION, approved=("rule.py", core.SOURCE, core.candidate(3)))
    return display(status, events)
```

## Lab directory

- **001**　[003 What happens to the old value when a name changes?](../book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md) · When do two names diverge? · Adjustable
- **002**　[023 Tracking a growing list of results](../book/023%20Tracking%20a%20growing%20list%20of%20results.md) · Which iteration appends a value? · Adjustable
- **003**　[035 Following recursion through the call stack](../book/035%20Following%20recursion%20through%20the%20call%20stack.md) · When does recursion unwind? · Adjustable
- **004**　[021 Why did the backup change too?](../book/021%20Why%20did%20the%20backup%20change%20too.md) · Which nested object is shared? · Adjustable
- **005**　[045 Why do two sessions share a history?](../book/045%20Why%20do%20two%20sessions%20share%20a%20history.md) · Which history do the sessions share? · Adjustable
- **006**　[053 Where does a decorated name point?](../book/053%20Where%20does%20a%20decorated%20name%20point.md) · Who receives the decorated call?
- **007**　[089 Waiting for tasks with gather()](../book/089%20Waiting%20for%20tasks%20with%20gather.md) · How much waiting can overlap? · Adjustable
- **008**　[079 When is an HTTP request actually sent?](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · How does a request travel? · Adjustable
- **009**　[099 Who chooses the agent’s next step?](../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · When does a proposal become an action? · Adjustable
- **010**　[106 Chunking evidence for RAG](../book/106%20Chunking%20evidence%20for%20RAG.md) · Which evidence reaches the answer? · Adjustable
- **011**　[126 Library assistant 7 · Rerunning tests after a merge](../book/126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md) · Which modules take part?
- **012**　[129 Linux pipes and exit codes](../book/129%20Linux%20pipes%20and%20exit%20codes.md) · Does output imply a successful exit?
- **013**　[131 A queue for shortest dependency paths](../book/131%20A%20queue%20for%20shortest%20dependency%20paths.md) · Which nodes are reached first? · Adjustable
- **014**　[136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md) · Which bytes remain in the buffer? · Adjustable
- **015**　[144 MCP client and server roles](../book/144%20MCP%20client%20and%20server%20roles.md) · Which request owns each reply? · Adjustable
- **016**　[158 Closing the repair loop](../book/158%20Closing%20the%20repair%20loop.md) · Why test 4 after fixing 3? · Adjustable
- **017**　[001 Who reads the first line of code?](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md) · When does text reach the screen?
- **018**　[002 Reading a call from its parentheses](../book/002%20Reading%20a%20call%20from%20its%20parentheses.md) · How does argument order shape the output?
- **019**　[004 Why does typing 3 give us 33?](../book/004%20Why%20does%20typing%203%20give%20us%2033.md) · What does plus mean for strings and numbers?
- **020**　[008 Where did the last batch go?](../book/008%20Where%20did%20the%20last%20batch%20go.md) · How many jobs are left in the last batch?
- **021**　[009 Why does the total cost look slightly off?](../book/009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md) · Where does rounding occur?
- **022**　[010 How many lines are in the log?](../book/010%20How%20many%20lines%20are%20in%20the%20log.md) · How long is a newline?
- **023**　[011 Putting a variable in a progress message](../book/011%20Putting%20a%20variable%20in%20a%20progress%20message.md) · When does the expression turn into text?
- **024**　[013 How a default turns zero retries into three](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · How do we keep an explicit zero?
- **025**　[014 Telling None, zero and the empty string apart](../book/014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md) · Are None, zero and empty text interchangeable?
- **026**　[006 Where does a script start?](../book/006%20Where%20does%20a%20script%20start.md) · Does the entry guard run?
- **027**　[012 Will a request at the limit pass?](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md) · Is the boundary included?
- **028**　[022 Which matching rule wins?](../book/022%20Which%20matching%20rule%20wins.md) · Which branch wins?
- **029**　[025 Finding the exit from a while loop](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · Which iteration ends the loop?
- **030**　[026 Skip one item or stop the search?](../book/026%20Skip%20one%20item%20or%20stop%20the%20search.md) · Skip one item or end the search?
- **031**　[027 How exceptions change control flow](../book/027%20How%20exceptions%20change%20control%20flow.md) · Which line does the exception skip?
- **032**　[028 Who releases resources when a read fails?](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · Who performs cleanup after failure?
- **033**　[042 Matching the shape of a message](../book/042%20Matching%20the%20shape%20of%20a%20message.md) · Which message pattern matches?
- **034**　[015 Reading slices with two boundaries](../book/015%20Reading%20slices%20with%20two%20boundaries.md) · Does the slice include the end?
- **035**　[016 Splitting and rejoining a configuration line](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · What survives trimming and splitting?
- **036**　[017 When does a list change in place?](../book/017%20When%20does%20a%20list%20change%20in%20place.md) · Which item is removed first?
- **037**　[018 Why does a one-item tuple need a comma?](../book/018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md) · What makes a one-item tuple?
- **038**　[019 Missing fields in dictionaries](../book/019%20Missing%20fields%20in%20dictionaries.md) · Missing score or explicit None? · Adjustable
- **039**　[020 Finding duplicates and gaps with sets](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · Which set members are missing?
- **040**　[037 Which records disappear in a dictionary?](../book/037%20Which%20records%20disappear%20in%20a%20dictionary.md) · Which duplicate wins?
- **041**　[038 Capturing the middle items with a star](../book/038%20Capturing%20the%20middle%20items%20with%20a%20star.md) · What lands in the starred variable?
- **042**　[040 The key function behind a sort](../book/040%20The%20key%20function%20behind%20a%20sort.md) · How does the sort key affect order?
- **043**　[077 The most frequent tool and the first tool](../book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md) · Which count wins a tie?
- **044**　[090 Who takes a task from the queue?](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md) · Which end supplies the next job? · Adjustable
- **045**　[029 When does a function run?](../book/029%20When%20does%20a%20function%20run.md) · Does a definition run its body?
- **046**　[030 Matching positional and keyword arguments](../book/030%20Matching%20positional%20and%20keyword%20arguments.md) · Which value binds to each parameter?
- **047**　[032 Checking every return path](../book/032%20Checking%20every%20return%20path.md) · Which path has no explicit return?
- **048**　[034 How a closure remembers the last call](../book/034%20How%20a%20closure%20remembers%20the%20last%20call.md) · What survives in the closure?
- **049**　[039 Reading * and ** in tool calls](../book/039%20Reading%20and%20in%20tool%20calls.md) · How are keyword arguments unpacked?
- **050**　[051 Where does execution resume after yield?](../book/051%20Where%20does%20execution%20resume%20after%20yield.md) · Where does the generator resume?
- **051**　[054 How a decorator with arguments is built](../book/054%20How%20a%20decorator%20with%20arguments%20is%20built.md) · What runs first in the factory?
- **052**　[133 Binding tool arguments with inspect](../book/133%20Binding%20tool%20arguments%20with%20inspect.md) · What does argument binding reject?
- **053**　[031 How a default list remembers the previous user](../book/031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md) · Why does the default retain state?
- **054**　[033 What does a name mean inside a function?](../book/033%20What%20does%20a%20name%20mean%20inside%20a%20function.md) · Which scope owns this name?
- **055**　[050 How for uses iter() and next()](../book/050%20How%20for%20uses%20iter%20and%20next.md) · When does iteration end?
- **056**　[052 Does a lazy pipeline remember an old condition?](../book/052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md) · Which value does lazy evaluation read?
- **057**　[070 Why a second import reuses the module](../book/070%20Why%20a%20second%20import%20reuses%20the%20module.md) · Which module survives a second import?
- **058**　[127 Bytes in memory and files on disk](../book/127%20Bytes%20in%20memory%20and%20files%20on%20disk.md) · Where are the bytes read from?
- **059**　[132 Closure cells in bytecode](../book/132%20Closure%20cells%20in%20bytecode.md) · Where does the free variable live? · Adjustable
- **060**　[043 Why create two instances of the same class?](../book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md) · Are the instances independent?
- **061**　[044 Who supplies self in a method call?](../book/044%20Who%20supplies%20self%20in%20a%20method%20call.md) · Who supplies self?
- **062**　[046 Finding the next implementation with super()](../book/046%20Finding%20the%20next%20implementation%20with%20super.md) · Where does super continue?
- **063**　[047 One call, different objects and behaviors](../book/047%20One%20call%20different%20objects%20and%20behaviors.md) · Why does dispatch change the result?
- **064**　[048 Composition with a retriever and an assistant](../book/048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · Where does the retriever enter?
- **065**　[049 What can an abstract class enforce?](../book/049%20What%20can%20an%20abstract%20class%20enforce.md) · Which class cannot be instantiated?
- **066**　[056 The special methods behind len() and if](../book/056%20The%20special%20methods%20behind%20len%20and%20if.md) · What does a truth test call?
- **067**　[085 Who is waiting for whom?](../book/085%20Who%20is%20waiting%20for%20whom.md) · Which waits can overlap?
- **068**　[086 Collecting results from a thread pool](../book/086%20Collecting%20results%20from%20a%20thread%20pool.md) · Do submissions predict finish order?
- **069**　[087 Process boundaries and the GIL](../book/087%20Process%20boundaries%20and%20the%20GIL.md) · What crosses the process boundary?
- **070**　[088 When does a coroutine start running?](../book/088%20When%20does%20a%20coroutine%20start%20running.md) · Does creating a coroutine run it?
- **071**　[091 How an update gets lost](../book/091%20How%20an%20update%20gets%20lost.md) · Why is one update lost? · Adjustable
- **072**　[111 Retries, budgets and duplicate charges](../book/111%20Retries%20budgets%20and%20duplicate%20charges.md) · Can a retry charge twice?
- **073**　[147 Versioned handoffs between agents](../book/147%20Versioned%20handoffs%20between%20agents.md) · Which stale handoff is refused?
- **074**　[152 Checkpoints and failure recovery](../book/152%20Checkpoints%20and%20failure%20recovery.md) · Where does recovery resume?
- **075**　[154 Ordering web and desktop events](../book/154%20Ordering%20web%20and%20desktop%20events.md) · Can a stale reply replace a new one?
- **076**　[078 What happens to & in a search query?](../book/078%20What%20happens%20to%20in%20a%20search%20query.md) · How are reserved characters encoded?
- **077**　[080 Is HTTP 200 enough to trust an answer?](../book/080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md) · Does success guarantee a valid body?
- **078**　[081 Does an empty page end the search?](../book/081%20Does%20an%20empty%20page%20end%20the%20search.md) · Does an empty page end pagination?
- **079**　[082 Mapping a route to a handler](../book/082%20Mapping%20a%20route%20to%20a%20handler.md) · Which handler serves this path?
- **080**　[100 Where does a model call begin and end?](../book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · Where is the model boundary? · Adjustable
- **081**　[140 Model SDK response adapters](../book/140%20Model%20SDK%20response%20adapters.md) · How do two response shapes converge? · Adjustable
- **082**　[083 Who fills in SQL placeholders?](../book/083%20Who%20fills%20in%20SQL%20placeholders.md) · When are query values bound? · Adjustable
- **083**　[084 Using two reads to see transaction boundaries](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md) · What survives commit or rollback? · Adjustable
- **084**　[137 Unique constraints and duplicate writes](../book/137%20Unique%20constraints%20and%20duplicate%20writes.md) · What if a key is inserted twice? · Adjustable
- **085**　[143 Memory isolation and expiry](../book/143%20Memory%20isolation%20and%20expiry.md) · Who can see an expired record?
- **086**　[118 Finding repeated work with cache statistics](../book/118%20Finding%20repeated%20work%20with%20cache%20statistics.md) · Which computations did the cache save?
- **087**　[155 Deployment and tail latency](../book/155%20Deployment%20and%20tail%20latency.md) · Which observation determines tail latency?
- **088**　[092 How many tokens are in a sentence?](../book/092%20How%20many%20tokens%20are%20in%20a%20sentence.md) · How does segmentation change IDs? · Adjustable
- **089**　[093 Dividing up the context window](../book/093%20Dividing%20up%20the%20context%20window.md) · How much context fits? · Adjustable
- **090**　[094 Inspecting the prompt before sending it](../book/094%20Inspecting%20the%20prompt%20before%20sending%20it.md) · Which instructions survive formatting?
- **091**　[095 How attention combines clues](../book/095%20How%20attention%20combines%20clues.md) · Which positions contribute most? · Adjustable
- **092**　[096 From candidate scores to the next token](../book/096%20From%20candidate%20scores%20to%20the%20next%20token.md) · How does temperature change sampling? · Adjustable
- **093**　[097 How embedding directions capture similarity](../book/097%20How%20embedding%20directions%20capture%20similarity.md) · How do direction and length differ? · Adjustable
- **094**　[098 Checking structured output](../book/098%20Checking%20structured%20output.md) · Where is malformed output rejected?
- **095**　[138 Vector shapes and embedding lookup](../book/138%20Vector%20shapes%20and%20embedding%20lookup.md) · How does an ID select a vector? · Adjustable
- **096**　[139 Local inference and output projection](../book/139%20Local%20inference%20and%20output%20projection.md) · Which output score is largest? · Adjustable
- **097**　[142 Choosing prompt context](../book/142%20Choosing%20prompt%20context.md) · What is retained when space runs out?
- **098**　[101 Required fields in a tool description](../book/101%20Required%20fields%20in%20a%20tool%20description.md) · Can a required argument be omitted?
- **099**　[102 Resolving a tool name to a function](../book/102%20Resolving%20a%20tool%20name%20to%20a%20function.md) · Can an unknown tool run?
- **100**　[103 Why a tool result needs a call ID](../book/103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md) · Why attach a call ID?
- **101**　[104 Tracing MCP messages to a tool](../book/104%20Tracing%20MCP%20messages%20to%20a%20tool.md) · Where does the client send the name?
- **102**　[105 Memory, planning and stopping conditions](../book/105%20Memory%20planning%20and%20stopping%20conditions.md) · Which turn triggers the stop?
- **103**　[107 Why ranking can miss the answer](../book/107%20Why%20ranking%20can%20miss%20the%20answer.md) · Does first place guarantee relevance?
- **104**　[108 Tracing a citation to the original sentence](../book/108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md) · Can the citation be traced?
- **105**　[109 How a state machine prevents skipped steps](../book/109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md) · Is the shortcut permitted?
- **106**　[110 What agents pass to one another](../book/110%20What%20agents%20pass%20to%20one%20another.md) · What reaches the next agent?
- **107**　[141 Writing an agent observation loop](../book/141%20Writing%20an%20agent%20observation%20loop.md) · How does observation change the plan?
- **108**　[145 Skill manifests and capabilities](../book/145%20Skill%20manifests%20and%20capabilities.md) · Which tools were granted?
- **109**　[146 Vector retrieval with an evidence threshold](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md) · What if the evidence is too weak?
- **110**　[115 Finding the error in a traceback](../book/115%20Finding%20the%20error%20in%20a%20traceback.md) · Where did the exception originate?
- **111**　[116 Spotting behavior changes in a Git diff](../book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md) · Which symbol changes the behavior?
- **112**　[117 Turning a bug into a regression test](../book/117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · Which test reproduces the bug?
- **113**　[150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md) · Which node identifies the edit?
- **114**　[151 Binding approval to a specific edit](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md) · Can a prior approval authorize a new patch?
- **115**　[157 Reviewing an AI-generated change](../book/157%20Reviewing%20an%20AI%20generated%20change.md) · Which boundaries are under test?
