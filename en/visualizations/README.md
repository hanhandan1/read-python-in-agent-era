[简体中文](../../visualizations/README.md) · [Contents](../SUMMARY.md)

# Offline replay and labs

[Workshop · 1.2](../appendix/studio.md)

Version 1.2 accepts 1.1 backups. If any merged chapter note exceeds 8,000 characters, the entire import stops and existing records stay intact. Older mistakes identify the activity. New records can restore the specific fault or replay step.

Open Studio and Paths. Select a token to inspect it, a line number to toggle a breakpoint or use arrow keys to step. Predict the outcome before switching examples. In My study, export notes, missed tasks and mastery. Import merges learning data and retains prior notes.

The 115 labs use 115 chapters of recorded Python main-thread events. Of these, 29 also offer adjustable simulations. The original 16 walkthroughs remain in their labs. The editor simulates a small syntax subset. Save a .py file for full local Python. Models, services and approvals use fixtures. Export before moving the reader, since storage may depend on the path.

Open [the standalone file](../../visualizations/index.html) in a browser. Choose English. The reader embeds the lessons, examples, output, references and projects. The GitHub link opens the repository in a new tab. Local storage remembers theme, progress and language where available. A different browser, path or private session can have separate state.

Switch between Original and Variant. A highlighted line is about to execute. Advance to see its effect. Drag the slider to revisit an event. Recordings cover main-thread events from the example. Long values may be shortened. Switching scopes can hide outer bindings. Replay itself uses pre-recorded events.

Every chapter has a two-choice prediction exercise. Read the variant, select an output, then open the reasoning. Your choice stays visible across language changes. The 16 labs below illustrate related ideas.

## Static lab companion

These illustrations explain a possible sequence. Their numbers are independent of the recorded examples.

<a id="lab1"></a>

## 1 · Variables and memory

[003 What happens to the old value when a name changes?](../book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

```mermaid
flowchart LR
    N0["Bind a to a list"] --> N1["Bind b to A"] --> N2["Append via b"] --> N3["Rebind b"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Bind a to a list|a → A|A = [1]|Draw a box for the list and an arrow for the name.|
|Bind b to A|a, b → A|A = [1]|Assignment adds a second arrow to the same list.|
|Append via b|a, b → A|A = [1, 2]|The list itself changes, so a sees 2 too.|
|Rebind b|a → A, b → B|A = [1, 2], B = []|Pointing b elsewhere leaves A intact.|

<a id="lab2"></a>

## 2 · Filtering in a loop

[023 Tracking a growing list of results](../book/023%20Tracking%20a%20growing%20list%20of%20results.md)

```mermaid
flowchart LR
    N0["Start"] --> N1["Read 1"] --> N2["Read 4"] --> N3["Read 3"] --> N4["Finish"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Start|[1, 4, 3]|Result []|Collect only values greater than 2.|
|Read 1|1 > 2 is false|Result []|Skip the append and continue the loop.|
|Read 4|4 > 2 is true|Result [4]|Append to the existing result list.|
|Read 3|3 > 2 is true|Result [4, 3]|The results keep their input order.|
|Finish|No more items|[4, 3]|The loop ends when it runs out of items.|

<a id="lab3"></a>

## 3 · The call stack

[035 Following recursion through the call stack](../book/035%20Following%20recursion%20through%20the%20call%20stack.md)

```mermaid
flowchart LR
    N0["Start"] --> N1["First call"] --> N2["Second call"] --> N3["Base case"] --> N4["Resume f(1)"] --> N5["Resume f(2)"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Start|Main|Waiting for f(2)|Add the numbers from 2 down to 0.|
|First call|Main → f(2)|2 + f(1)|The addition waits for the next call.|
|Second call|f(2) → f(1)|1 + f(0)|Each call has its own parameter in a separate frame.|
|Base case|f(1) → f(0)|Return 0|Returning zero here stops the recursion.|
|Resume f(1)|f(1)|1 + 0 = 1|The caller can now resume.|
|Resume f(2)|f(2)|2 + 1 = 3|The main program receives 3.|

<a id="lab4"></a>

## 4 · Shallow and deep copies

[021 Why did the backup change too?](../book/021%20Why%20did%20the%20backup%20change%20too.md)

```mermaid
flowchart LR
    N0["Original"] --> N1["Shallow copy"] --> N2["Deep copy"] --> N3["Change L"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Original|Outer A|Inner L = [1]|A holds a reference to L.|
|Shallow copy|Outer A, B|Shared L|The new container B copies the reference.|
|Deep copy|Outer C|New list M = [1]|The nested list gets a separate copy too.|
|Change L|A, B → L|L = [1, 2], M = [1]|A and B both see 2. C still sees only 1.|

<a id="lab5"></a>

## 5 · Attribute lookup

[045 Why do two sessions share a history?](../book/045%20Why%20do%20two%20sessions%20share%20a%20history.md)

```mermaid
flowchart LR
    N0["Define class"] --> N1["Create instances"] --> N2["Set instance value"] --> N3["Set class value"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Define class|Class Task|limit = 3|This example uses ordinary data attributes without descriptors.|
|Create instances|a, b|No instance attributes yet|Both read the class value of 3.|
|Set instance value|a.limit = 1|a reads 1, b reads 3|Only a gets its own limit.|
|Set class value|Task.limit = 5|a reads 1, b reads 5|The instance attribute on a shadows the class attribute.|

<a id="lab6"></a>

## 6 · Decorators

[053 Where does a decorated name point?](../book/053%20Where%20does%20a%20decorated%20name%20point.md)

```mermaid
flowchart LR
    N0["Define"] --> N1["Decorate"] --> N2["Call"] --> N3["Run original"] --> N4["Return"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Define|Original read|File still unopened|The definition creates a function object.|
|Decorate|Pass to decorator|Return wrapper|The name read now points to the wrapper.|
|Call|Enter wrapper|Log the start|The caller still uses the name read.|
|Run original|Pass arguments|Read data|The wrapper holds a reference to the original function.|
|Return|Log the end|Send data to caller|If the wrapper omits return, the caller gets None.|

<a id="lab7"></a>

## 7 · The event loop

[089 Waiting for tasks with gather()](../book/089%20Waiting%20for%20tasks%20with%20gather.md)

```mermaid
flowchart LR
    N0["Ready"] --> N1["A waits"] --> N2["B finishes"] --> N3["A resumes"] --> N4["Collect"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Ready|Tasks A and B|Both pending|Both tasks have been submitted.|
|A waits|Request pending|B gets a turn|Suspending A lets the loop schedule other work.|
|B finishes|B has a result|Waiting for A|This is one possible schedule.|
|A resumes|A has a result|Both ready|A continues from its suspension point.|
|Collect|gather(A, B)|[A result, B result]|Results follow the argument order even when B finishes first.|

<a id="lab8"></a>

## 8 · An HTTP round trip

[079 When is an HTTP request actually sent?](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

```mermaid
flowchart LR
    N0["Build request"] --> N1["Match route"] --> N2["Look up"] --> N3["Respond"] --> N4["Parse"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Build request|GET /books/7|Client|The method describes the action and the path identifies the resource.|
|Match route|/books/{id}|id = 7|The server extracts the ID from the path.|
|Look up|ID 7|Title “Tide”|The handler reads the record.|
|Respond|200 OK|JSON body|The status and body each tell part of the story.|
|Parse|Body → dictionary|Display “Tide”|A real application also checks types and missing fields.|

<a id="lab9"></a>

## 9 · Agent tool calls

[099 Who chooses the agent’s next step?](../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

```mermaid
flowchart LR
    N0["Task"] --> N1["Proposal"] --> N2["Approval"] --> N3["Execution"] --> N4["Finish"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Task|Find a book price|No evidence yet|The model receives the question and the tool description.|
|Proposal|lookup, ID 7|Awaiting execution|The model supplies arguments that still need validation.|
|Approval|Read-only catalog|Valid ID|The host checks permissions and types.|
|Execution|Query catalog|Return ¥32|The program links the result to this request.|
|Finish|Generate with result|Price ¥32|Return when the task is complete and stop if the limit is reached.|

<a id="lab10"></a>

## 10 · Retrieval in RAG

[106 Chunking evidence for RAG](../book/106%20Chunking%20evidence%20for%20RAG.md)

```mermaid
flowchart LR
    N0["Split"] --> N1["Ask"] --> N2["Rank"] --> N3["Answer"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|Split|Library guide|Loans, opening hours|Keep the source and section with each chunk.|
|Ask|When does it open on Saturday?|Index finds candidates|Represent the query and chunks in a comparable form.|
|Rank|Opening hours first|Saturday at 9 am|Only relevant passages enter the current context.|
|Answer|9 am|Cite opening hours|Check the original sentence before applying this to a holiday.|

<a id="lab11"></a>

## 11 · Tracing across files

[126 Library assistant 7 · Rerunning tests after a merge](../book/126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md)

```mermaid
flowchart LR
    N0["main.py"] --> N1["agent.py"] --> N2["tools.py"] --> N3["agent.py"] --> N4["main.py"]
```

|Stage|Watch|State|Interpretation|
|---|---|---|---|
|main.py|Receive question|Call answer|Check the arguments at the call site.|
|agent.py|Choose query|Call search|Follow the import to find the function definition.|
|tools.py|Read catalog|Fetch record|This step accesses the actual data.|
|agent.py|Build answer|Attach record ID|Check how the code handles an empty result.|
|main.py|Print|Reader sees answer|Compare the displayed answer with the return value.|

<a id="lab12"></a>

## 12 · Two results from a process

[129 Linux pipes and exit codes](../book/129%20Linux%20pipes%20and%20exit%20codes.md)

```mermaid
flowchart LR
    N0["Launch"] --> N1["Write"] --> N2["Exit"] --> N3["Decide"]
```

|Stage|Watch|Result|Interpretation|
|---|---|---|---|
|Launch|Parent|Child|An argument list selects the interpreter and a fixed script.|
|Write|print|stdout|Text is available before the process ends.|
|Exit|exit(2)|returncode = 2|Status returns through a separate channel.|
|Decide|ready|Reject partial data|The host checks both payload and status.|

<a id="lab13"></a>

## 13 · Shortest paths in a queue

[131 A queue for shortest dependency paths](../book/131%20A%20queue%20for%20shortest%20dependency%20paths.md)

```mermaid
flowchart LR
    N0["Enqueue"] --> N1["Expand"] --> N2["Revisit"] --> N3["Cycle"]
```

|Stage|Watch|Result|Interpretation|
|---|---|---|---|
|Enqueue|app|Distance 0|Mark the start.|
|Expand|Edges from app|index, db|Both neighbors are one hop away.|
|Revisit|index → db|Already seen|The two-hop route cannot improve the distance.|
|Cycle|db → app|Queue empty|The marked start is never scheduled again.|

<a id="lab14"></a>

## 14 · Framing a streamed reply

[136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

```mermaid
flowchart LR
    N0["Receive"] --> N1["Append"] --> N2["Split"] --> N3["Drain"]
```

|Stage|Watch|Result|Interpretation|
|---|---|---|---|
|Receive|First chunk|Partial JSON|Buffer until a newline arrives.|
|Append|Next chunk|Two records|One chunk can supply several delimiters.|
|Split|First newline|n = 1|Emit one record and retain the tail.|
|Drain|Second newline|n = 2|Check for remaining bytes after delivery.|

<a id="lab15"></a>

## 15 · Matching MCP results

[144 MCP client and server roles](../book/144%20MCP%20client%20and%20server%20roles.md)

```mermaid
flowchart LR
    N0["Discover"] --> N1["Propose"] --> N2["Respond"] --> N3["Reject"]
```

|Stage|Watch|Result|Interpretation|
|---|---|---|---|
|Discover|Client|Tool list|After initialization inspect available input schemas.|
|Propose|Tool entry|ID 7|The ID identifies this request.|
|Respond|Server|main.py|The host must still check correlation.|
|Reject|Reply ID 8|Keep request 7|Never attach a mismatched value to this call.|

<a id="lab16"></a>

## 16 · Verifying a boundary repair

[158 Closing the repair loop](../book/158%20Closing%20the%20repair%20loop.md)

```mermaid
flowchart LR
    N0["Reproduce"] --> N1["Propose"] --> N2["Retry"] --> N3["Review"]
```

|Stage|Watch|Result|Interpretation|
|---|---|---|---|
|Reproduce|n < 3|Input 3 fails|Lock tests on both sides of the boundary.|
|Propose|n ≤ 4|Input 4 fails|The proposed fix admits an extra value.|
|Retry|n ≤ 3|Five checks pass|The candidate cannot change the protected tests.|
|Review|Diff and original|Await approval|Only the temporary copy passed. The reader's project is untouched.|
