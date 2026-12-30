[简体中文](../SUMMARY.md) · [Home](../README.en.md)

# Reading Python in the Age of Agents · 1.2

[Workshop · 1.2](appendix/studio.md)

[Six study paths](ROADMAP.md) · [First run](appendix/start.md) · [Quick reference](cheatsheets/README.md) · [Examples](examples/README.md) · [Exercises](exercises/README.md) · [Solutions](solutions/README.md) · [Inside CPython](appendix/deeper.md) · [Five framework labs](appendix/frameworks.md) · [Lab setup](frameworks/README.md) · [Library guide](appendix/toolkit.md) · [Projects](projects/README.md) · [Coding assistant](projects/assistant/README.md) · [Review checklist](appendix/review.md) · [References](appendix/sources.md) · [Offline guide](visualizations/README.md)

## Part 01 · From a script to its first output

Look for the action first. A string can explain the code or supply input to a function.

- [001 Who reads the first line of code?](book/001%20Who%20reads%20the%20first%20line%20of%20code.md)
- [002 Reading a call from its parentheses](book/002%20Reading%20a%20call%20from%20its%20parentheses.md)
- [003 What happens to the old value when a name changes?](book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- [004 Why does typing 3 give us 33?](book/004%20Why%20does%20typing%203%20give%20us%2033.md)
- [005 Tracing a tool back to its import](book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- [006 Where does a script start?](book/006%20Where%20does%20a%20script%20start.md)
- [007 From source code to bytecode](book/007%20From%20source%20code%20to%20bytecode.md)

## Part 02 · Values, types and truth

Try putting the same character inside and outside quotes. How does that change the calculation?

- [008 Where did the last batch go?](book/008%20Where%20did%20the%20last%20batch%20go.md)
- [009 Why does the total cost look slightly off?](book/009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)
- [010 How many lines are in the log?](book/010%20How%20many%20lines%20are%20in%20the%20log.md)
- [011 Putting a variable in a progress message](book/011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- [012 Will a request at the limit pass?](book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- [013 How a default turns zero retries into three](book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- [014 Telling None, zero and the empty string apart](book/014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

## Part 03 · Containers and shared references

Identify the container. Does the code take one item, copy the outer layer or change the original object?

- [015 Reading slices with two boundaries](book/015%20Reading%20slices%20with%20two%20boundaries.md)
- [016 Splitting and rejoining a configuration line](book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- [017 When does a list change in place?](book/017%20When%20does%20a%20list%20change%20in%20place.md)
- [018 Why does a one-item tuple need a comma?](book/018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)
- [019 Missing fields in dictionaries](book/019%20Missing%20fields%20in%20dictionaries.md)
- [020 Finding duplicates and gaps with sets](book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- [021 Why did the backup change too?](book/021%20Why%20did%20the%20backup%20change%20too.md)

## Part 04 · Conditions, loops and exceptions

Trace every early exit. Which inputs skip the next line?

- [022 Which matching rule wins?](book/022%20Which%20matching%20rule%20wins.md)
- [023 Tracking a growing list of results](book/023%20Tracking%20a%20growing%20list%20of%20results.md)
- [024 Page numbers start at one, indexes at zero](book/024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- [025 Finding the exit from a while loop](book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- [026 Skip one item or stop the search?](book/026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- [027 How exceptions change control flow](book/027%20How%20exceptions%20change%20control%20flow.md)
- [028 Who releases resources when a read fails?](book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

## Part 05 · From arguments to return values

Treat a function as a contract. Find its inputs, its return value and any changes it makes outside the function.

- [029 When does a function run?](book/029%20When%20does%20a%20function%20run.md)
- [030 Matching positional and keyword arguments](book/030%20Matching%20positional%20and%20keyword%20arguments.md)
- [031 How a default list remembers the previous user](book/031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md)
- [032 Checking every return path](book/032%20Checking%20every%20return%20path.md)
- [033 What does a name mean inside a function?](book/033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)
- [034 How a closure remembers the last call](book/034%20How%20a%20closure%20remembers%20the%20last%20call.md)
- [035 Following recursion through the call stack](book/035%20Following%20recursion%20through%20the%20call%20stack.md)

## Part 06 · Unpacking compact expressions

Even a single line has an order of execution. Find the data source, the filter and the final expression.

- [036 Expanding a list comprehension into a loop](book/036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)
- [037 Which records disappear in a dictionary?](book/037%20Which%20records%20disappear%20in%20a%20dictionary.md)
- [038 Capturing the middle items with a star](book/038%20Capturing%20the%20middle%20items%20with%20a%20star.md)
- [039 Reading * and ** in tool calls](book/039%20Reading%20and%20in%20tool%20calls.md)
- [040 The key function behind a sort](book/040%20The%20key%20function%20behind%20a%20sort.md)
- [041 What does the walrus operator save?](book/041%20What%20does%20the%20walrus%20operator%20save.md)
- [042 Matching the shape of a message](book/042%20Matching%20the%20shape%20of%20a%20message.md)

## Part 07 · How objects share the work

At each dot, ask who owns the data and who implements the action.

- [043 Why create two instances of the same class?](book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- [044 Who supplies self in a method call?](book/044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- [045 Why do two sessions share a history?](book/045%20Why%20do%20two%20sessions%20share%20a%20history.md)
- [046 Finding the next implementation with super()](book/046%20Finding%20the%20next%20implementation%20with%20super.md)
- [047 One call, different objects and behaviors](book/047%20One%20call%20different%20objects%20and%20behaviors.md)
- [048 Composition with a retriever and an assistant](book/048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md)
- [049 What can an abstract class enforce?](book/049%20What%20can%20an%20abstract%20class%20enforce.md)

## Part 08 · Iteration, wrappers and resources

Some lines define work that another line triggers later.

- [050 How for uses iter() and next()](book/050%20How%20for%20uses%20iter%20and%20next.md)
- [051 Where does execution resume after yield?](book/051%20Where%20does%20execution%20resume%20after%20yield.md)
- [052 Does a lazy pipeline remember an old condition?](book/052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md)
- [053 Where does a decorated name point?](book/053%20Where%20does%20a%20decorated%20name%20point.md)
- [054 How a decorator with arguments is built](book/054%20How%20a%20decorator%20with%20arguments%20is%20built.md)
- [055 What happens when a with block ends?](book/055%20What%20happens%20when%20a%20with%20block%20ends.md)
- [056 The special methods behind len() and if](book/056%20The%20special%20methods%20behind%20len%20and%20if.md)

## Part 09 · Type hints and data boundaries

Type hints express intent. For external data, find the statements that actually check the values.

- [057 What do type annotations guarantee?](book/057%20What%20do%20type%20annotations%20guarantee.md)
- [058 Optional arguments and nullable values](book/058%20Optional%20arguments%20and%20nullable%20values.md)
- [059 Describing a dictionary with TypedDict](book/059%20Describing%20a%20dictionary%20with%20TypedDict.md)
- [060 Linking input and output with a type variable](book/060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)
- [061 Expressing caller requirements with Protocol](book/061%20Expressing%20caller%20requirements%20with%20Protocol.md)
- [062 Where do dataclass methods come from?](book/062%20Where%20do%20dataclass%20methods%20come%20from.md)
- [063 Validating an unknown page count](book/063%20Validating%20an%20unknown%20page%20count.md)

## Part 10 · Modules, entry points and configuration

When reading across files, trace imports separately from the calls that run the application.

- [064 Which name does import introduce?](book/064%20Which%20name%20does%20import%20introduce.md)
- [065 Following a package path to a submodule](book/065%20Following%20a%20package%20path%20to%20a%20submodule.md)
- [066 What does the main guard prevent?](book/066%20What%20does%20the%20main%20guard%20prevent.md)
- [067 Why does the project fail on another machine?](book/067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md)
- [068 Why is the string "false" truthy?](book/068%20Why%20is%20the%20string%20false%20truthy.md)
- [069 Which configuration takes precedence?](book/069%20Which%20configuration%20takes%20precedence.md)
- [070 Why a second import reuses the module](book/070%20Why%20a%20second%20import%20reuses%20the%20module.md)

## Part 11 · Files, text and the standard library

Follow a record from a file path to bytes and then to a Python object.

- [071 Reading path components with pathlib](book/071%20Reading%20path%20components%20with%20pathlib.md)
- [072 Where does the next read() begin?](book/072%20Where%20does%20the%20next%20read%20begin.md)
- [073 What do the quotes in JSON contain?](book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- [074 Extracting an ID from a log with a regex](book/074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)
- [075 Why is the log message missing?](book/075%20Why%20is%20the%20log%20message%20missing.md)
- [076 One instant, two calendar dates](book/076%20One%20instant%20two%20calendar%20dates.md)
- [077 The most frequent tool and the first tool](book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)

## Part 12 · Network requests and databases

At each boundary, check both the format and the meaning of the data.

- [078 What happens to & in a search query?](book/078%20What%20happens%20to%20in%20a%20search%20query.md)
- [079 When is an HTTP request actually sent?](book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- [080 Is HTTP 200 enough to trust an answer?](book/080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md)
- [081 Does an empty page end the search?](book/081%20Does%20an%20empty%20page%20end%20the%20search.md)
- [082 Mapping a route to a handler](book/082%20Mapping%20a%20route%20to%20a%20handler.md)
- [083 Who fills in SQL placeholders?](book/083%20Who%20fills%20in%20SQL%20placeholders.md)
- [084 Using two reads to see transaction boundaries](book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

## Part 13 · Concurrency, async and timing

Draw two timelines. Look for waits that can overlap and identify who writes to shared data.

- [085 Who is waiting for whom?](book/085%20Who%20is%20waiting%20for%20whom.md)
- [086 Collecting results from a thread pool](book/086%20Collecting%20results%20from%20a%20thread%20pool.md)
- [087 Process boundaries and the GIL](book/087%20Process%20boundaries%20and%20the%20GIL.md)
- [088 When does a coroutine start running?](book/088%20When%20does%20a%20coroutine%20start%20running.md)
- [089 Waiting for tasks with gather()](book/089%20Waiting%20for%20tasks%20with%20gather.md)
- [090 Who takes a task from the queue?](book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- [091 How an update gets lost](book/091%20How%20an%20update%20gets%20lost.md)

## Part 14 · What the model sees

Inspect the actual request. Separate the input and available context from what the model infers.

- [092 How many tokens are in a sentence?](book/092%20How%20many%20tokens%20are%20in%20a%20sentence.md)
- [093 Dividing up the context window](book/093%20Dividing%20up%20the%20context%20window.md)
- [094 Inspecting the prompt before sending it](book/094%20Inspecting%20the%20prompt%20before%20sending%20it.md)
- [095 How attention combines clues](book/095%20How%20attention%20combines%20clues.md)
- [096 From candidate scores to the next token](book/096%20From%20candidate%20scores%20to%20the%20next%20token.md)
- [097 How embedding directions capture similarity](book/097%20How%20embedding%20directions%20capture%20similarity.md)
- [098 Checking structured output](book/098%20Checking%20structured%20output.md)

## Part 15 · Tool calls and the agent loop

Track model proposals and program actions separately. The host produces side effects when it executes a tool.

- [099 Who chooses the agent’s next step?](book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md)
- [100 Where does a model call begin and end?](book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md)
- [101 Required fields in a tool description](book/101%20Required%20fields%20in%20a%20tool%20description.md)
- [102 Resolving a tool name to a function](book/102%20Resolving%20a%20tool%20name%20to%20a%20function.md)
- [103 Why a tool result needs a call ID](book/103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md)
- [104 Tracing MCP messages to a tool](book/104%20Tracing%20MCP%20messages%20to%20a%20tool.md)
- [105 Memory, planning and stopping conditions](book/105%20Memory%20planning%20and%20stopping%20conditions.md)

## Part 16 · Retrieval, memory and workflows

Can you follow each citation in an answer back to its source?

- [106 Chunking evidence for RAG](book/106%20Chunking%20evidence%20for%20RAG.md)
- [107 Why ranking can miss the answer](book/107%20Why%20ranking%20can%20miss%20the%20answer.md)
- [108 Tracing a citation to the original sentence](book/108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)
- [109 How a state machine prevents skipped steps](book/109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md)
- [110 What agents pass to one another](book/110%20What%20agents%20pass%20to%20one%20another.md)
- [111 Retries, budgets and duplicate charges](book/111%20Retries%20budgets%20and%20duplicate%20charges.md)
- [112 Evaluating changes with a fixed set of questions](book/112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md)

## Part 17 · Reviewing changes and testing fixes

Turn a vague requirement into a claim you can test with a small counterexample.

- [113 Following calls from entry point to data source](book/113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)
- [114 Why did the same function take a different branch?](book/114%20Why%20did%20the%20same%20function%20take%20a%20different%20branch.md)
- [115 Finding the error in a traceback](book/115%20Finding%20the%20error%20in%20a%20traceback.md)
- [116 Spotting behavior changes in a Git diff](book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)
- [117 Turning a bug into a regression test](book/117%20Turning%20a%20bug%20into%20a%20regression%20test.md)
- [118 Finding repeated work with cache statistics](book/118%20Finding%20repeated%20work%20with%20cache%20statistics.md)
- [119 Following tool permissions to side effects](book/119%20Following%20tool%20permissions%20to%20side%20effects.md)

## Part 18 · From snippets to a working project

Trace a successful run through the repository. Then ask where you would see evidence of a failure.

- [120 Library assistant 1 · Acceptance criteria](book/120%20Library%20assistant%201%20Acceptance%20criteria.md)
- [121 Library assistant 2 · Filtering by access rights](book/121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md)
- [122 Library assistant 3 · Matching everyday language to rules](book/122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md)
- [123 Library assistant 4 · Stopping on conflicting evidence](book/123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md)
- [124 Library assistant 5 · Calling a restricted search tool](book/124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md)
- [125 Library assistant 6 · Citing the exact sentence](book/125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md)
- [126 Library assistant 7 · Rerunning tests after a merge](book/126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md)

## Part 19 · Running scripts on a system

Follow data from storage into memory and across a process boundary.

- [127 Bytes in memory and files on disk](book/127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)
- [128 Linux paths and working directories](book/128%20Linux%20paths%20and%20working%20directories.md)
- [129 Linux pipes and exit codes](book/129%20Linux%20pipes%20and%20exit%20codes.md)
- [130 From a script to a command-line question](book/130%20From%20a%20script%20to%20a%20command%20line%20question.md)

## Part 20 · From data structures to replaceable components

Trace how a tool is found, loaded and invoked.

- [131 A queue for shortest dependency paths](book/131%20A%20queue%20for%20shortest%20dependency%20paths.md)
- [132 Closure cells in bytecode](book/132%20Closure%20cells%20in%20bytecode.md)
- [133 Binding tool arguments with inspect](book/133%20Binding%20tool%20arguments%20with%20inspect.md)
- [134 Environments and dependency constraints](book/134%20Environments%20and%20dependency%20constraints.md)
- [135 Adapters and dependency injection](book/135%20Adapters%20and%20dependency%20injection.md)

## Part 21 · Moving data across interfaces

Identify when a message or a write is complete.

- [136 Streaming APIs and message boundaries](book/136%20Streaming%20APIs%20and%20message%20boundaries.md)
- [137 Unique constraints and duplicate writes](book/137%20Unique%20constraints%20and%20duplicate%20writes.md)

## Part 22 · From vectors to agent decisions

Distinguish model scores, external replies and host actions.

- [138 Vector shapes and embedding lookup](book/138%20Vector%20shapes%20and%20embedding%20lookup.md)
- [139 Local inference and output projection](book/139%20Local%20inference%20and%20output%20projection.md)
- [140 Model SDK response adapters](book/140%20Model%20SDK%20response%20adapters.md)
- [141 Writing an agent observation loop](book/141%20Writing%20an%20agent%20observation%20loop.md)
- [142 Choosing prompt context](book/142%20Choosing%20prompt%20context.md)

## Part 23 · Connecting memory and collaborators

Keep a verifiable source, ID or version at each handoff.

- [143 Memory isolation and expiry](book/143%20Memory%20isolation%20and%20expiry.md)
- [144 MCP client and server roles](book/144%20MCP%20client%20and%20server%20roles.md)
- [145 Skill manifests and capabilities](book/145%20Skill%20manifests%20and%20capabilities.md)
- [146 Vector retrieval with an evidence threshold](book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)
- [147 Versioned handoffs between agents](book/147%20Versioned%20handoffs%20between%20agents.md)
- [148 Reading framework scheduling through state graphs](book/148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)

## Part 24 · Making automation recoverable

Narrow actions until a reader can verify them independently.

- [149 Previewing browser and file actions](book/149%20Previewing%20browser%20and%20file%20actions.md)
- [150 Locating edits with the AST](book/150%20Locating%20edits%20with%20the%20AST.md)
- [151 Binding approval to a specific edit](book/151%20Binding%20approval%20to%20a%20specific%20edit.md)
- [152 Checkpoints and failure recovery](book/152%20Checkpoints%20and%20failure%20recovery.md)
- [153 Evaluation sets and false approvals](book/153%20Evaluation%20sets%20and%20false%20approvals.md)

## Part 25 · From an interface to a tested coding assistant

Follow a proposed change through every check that can stop it.

- [154 Ordering web and desktop events](book/154%20Ordering%20web%20and%20desktop%20events.md)
- [155 Deployment and tail latency](book/155%20Deployment%20and%20tail%20latency.md)
- [156 Following entry points in an open-source package](book/156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)
- [157 Reviewing an AI-generated change](book/157%20Reviewing%20an%20AI%20generated%20change.md)
- [158 Closing the repair loop](book/158%20Closing%20the%20repair%20loop.md)
