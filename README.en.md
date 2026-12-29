[简体中文](README.md)　·　**English**

# Reading Python in the Age of Agents

[Workshop · 1.1](en/appendix/studio.md) · [Download v1.1](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip) · [All 115 labs](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#studio)

> [!TIP]
> **Release 1.1 → [Read in English](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en)**
>
> No installation needed. Step through a recorded run, watch variables change and compare the original example with a variant. Switch languages or themes in the top bar.
>
> [Try chapter 19](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19) · [Explore variables and memory](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab1) · [Download the offline edition](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip)

**158 chapters · 316 runnable examples and exercises · 115 interactive labs**

[![Reading Python in the Age of Agents](assets/cover-en.svg)](en/SUMMARY.md)

**Version 1.1** · Switch languages in any lesson, including code, traces and exercises. [Start the coding assistant](en/projects/assistant/README.md) or explore the [library guide](en/appendix/toolkit.md). To study offline, open [the local reader](visualizations/index.html).

[Start at chapter 1](en/book/001%20Who%20reads%20the%20first%20line%20of%20code.md) · [Full contents](en/SUMMARY.md) · [Six study paths](en/ROADMAP.md) · [Offline guide](en/visualizations/README.md)

An agent says a search finished. The terminal prints the same message. Can you find what the program searched for, how many times it tried and what it would say if the search failed?

Start by explaining one line of Python in your own words. Follow a value through functions, objects and files. By part 18 you can run a library assistant and test whether an agent’s edit changed its behavior.

## Try a ten-minute lesson

1. Open [chapter 19](en/book/019%20Missing%20fields%20in%20dictionaries.md). What will `record.get("score", 0)` return if the key is missing? What if the key exists with the value `None`?
2. Click **Next** until the highlight reaches `print`. Check the value of `score` before you reveal the output.
3. Switch to **Variant**. Predict what changes, then step through the example to check your answer.

New to Python? See [Opening a Python file](en/appendix/start.md). Ready for classes and objects? [Start at chapter 43](en/book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md). Each part ends with a review question.

## Inside the reader

[![Studio 1.1 shows two outer lists sharing the same inner list](assets/studio-11-en.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab4)

Open lab 004. Choose Shallow copy and step to the third event. Follow both outer lists to C, then switch to Deep copy and compare the printed values.

| [Step through chapter 19](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19) | [Explore shared references in dark mode](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab1) |
|:---:|:---:|
| [![The value of score just before print runs](assets/trace-31-en.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19) | [![Both names point to the same list after an append](assets/lab-31-en.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab1) |

## Choose a part

| Part | First lesson | What to look for |
|---:|---|---|
|01|[From a script to its first output](en/book/001%20Who%20reads%20the%20first%20line%20of%20code.md)|Look for the action first. A string can explain the code or supply input to a function.|
|02|[Values, types and truth](en/book/008%20Where%20did%20the%20last%20batch%20go.md)|Try putting the same character inside and outside quotes. How does that change the calculation?|
|03|[Containers and shared references](en/book/015%20Reading%20slices%20with%20two%20boundaries.md)|Identify the container. Does the code take one item, copy the outer layer or change the original object?|
|04|[Conditions, loops and exceptions](en/book/022%20Which%20matching%20rule%20wins.md)|Trace every early exit. Which inputs skip the next line?|
|05|[From arguments to return values](en/book/029%20When%20does%20a%20function%20run.md)|Treat a function as a contract. Find its inputs, its return value and any changes it makes outside the function.|
|06|[Unpacking compact expressions](en/book/036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)|Even a single line has an order of execution. Find the data source, the filter and the final expression.|
|07|[How objects share the work](en/book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)|At each dot, ask who owns the data and who implements the action.|
|08|[Iteration, wrappers and resources](en/book/050%20How%20for%20uses%20iter%20and%20next.md)|Some lines define work that another line triggers later.|
|09|[Type hints and data boundaries](en/book/057%20What%20do%20type%20annotations%20guarantee.md)|Type hints express intent. For external data, find the statements that actually check the values.|
|10|[Modules, entry points and configuration](en/book/064%20Which%20name%20does%20import%20introduce.md)|When reading across files, trace imports separately from the calls that run the application.|
|11|[Files, text and the standard library](en/book/071%20Reading%20path%20components%20with%20pathlib.md)|Follow a record from a file path to bytes and then to a Python object.|
|12|[Network requests and databases](en/book/078%20What%20happens%20to%20in%20a%20search%20query.md)|At each boundary, check both the format and the meaning of the data.|
|13|[Concurrency, async and timing](en/book/085%20Who%20is%20waiting%20for%20whom.md)|Draw two timelines. Look for waits that can overlap and identify who writes to shared data.|
|14|[What the model sees](en/book/092%20How%20many%20tokens%20are%20in%20a%20sentence.md)|Inspect the actual request. Separate the input and available context from what the model infers.|
|15|[Tool calls and the agent loop](en/book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md)|Track model proposals and program actions separately. The host produces side effects when it executes a tool.|
|16|[Retrieval, memory and workflows](en/book/106%20Chunking%20evidence%20for%20RAG.md)|Can you follow each citation in an answer back to its source?|
|17|[Reviewing changes and testing fixes](en/book/113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)|Turn a vague requirement into a claim you can test with a small counterexample.|
|18|[From snippets to a working project](en/book/120%20Library%20assistant%201%20Acceptance%20criteria.md)|Trace a successful run through the repository. Then ask where you would see evidence of a failure.|
|19|[Running scripts on a system](en/book/127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)|Follow data from storage into memory and across a process boundary.|
|20|[From data structures to replaceable components](en/book/131%20A%20queue%20for%20shortest%20dependency%20paths.md)|Trace how a tool is found, loaded and invoked.|
|21|[Moving data across interfaces](en/book/136%20Streaming%20APIs%20and%20message%20boundaries.md)|Identify when a message or a write is complete.|
|22|[From vectors to agent decisions](en/book/138%20Vector%20shapes%20and%20embedding%20lookup.md)|Distinguish model scores, external replies and host actions.|
|23|[Connecting memory and collaborators](en/book/143%20Memory%20isolation%20and%20expiry.md)|Keep a verifiable source, ID or version at each handoff.|
|24|[Making automation recoverable](en/book/149%20Previewing%20browser%20and%20file%20actions.md)|Narrow actions until a reader can verify them independently.|
|25|[From an interface to a tested coding assistant](en/book/154%20Ordering%20web%20and%20desktop%20events.md)|Follow a proposed change through every check that can stop it.|

## Read offline

[Download the ZIP](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip), extract it and open [visualizations/index.html](visualizations/index.html) in a browser. Choose **English** in the top bar. You can search in either language and replay examples without a network connection. The reader displays recorded runs. Edited code uses a limited local simulator. No model is contacted.

To run the examples yourself, use CPython 3.13. Open a terminal in the repository root and run any of these commands.

```powershell
python en/examples/019.py
python en/exercises/019.py
python en/projects/library/main.py "Sunday return"
python tests/check.py
```

The first two commands run the original example and the exercise. The third follows a question about Sunday returns through three files. The last checks links, examples and test cases. Review the code before running it.

## More resources

[Quick reference](en/cheatsheets/README.md) · [Exercises](en/exercises/README.md) · [Solutions](en/solutions/README.md) · [Deeper explanations](en/appendix/deeper.md) · [Five frameworks](en/appendix/frameworks.md) · [Six projects](en/projects/README.md) · [Review checklist](en/appendix/review.md) · [References](en/appendix/sources.md)

Core lessons on models, networking and permissions use local data, rules or simulated responses to show control flow and data changes. These simulations cannot measure model quality. Framework examples have [separate setup instructions](en/frameworks/README.md).

[Contributing](en/CONTRIBUTING.md) · [Changelog](en/CHANGELOG.md)
