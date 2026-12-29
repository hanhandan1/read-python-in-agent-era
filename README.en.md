[简体中文](README.md)　·　**English**

# Reading Python in the Age of Agents

> [!TIP]
> **We recommend the online reader → [Open the English interface](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en)**
>
> No installation needed. Step through a recorded run, watch variables change and compare the original example with a variant. Switch languages or themes in the top bar.
>
> [Try chapter 19](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19) · [Explore variables and memory](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab1) · [Download the offline edition](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/heads/main.zip)

**126 chapters · 252 runnable examples and exercises · 11 interactive labs**

The reader includes English navigation, chapter titles, part introductions and interactive labs. The lesson text, detailed notes, quizzes and linked study materials are in Simplified Chinese. The code and recorded output match the original lessons.

[Start at chapter 1](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#1) · [Full contents](SUMMARY.md) · [Five study paths](ROADMAP.md) · [Offline guide](visualizations/README.md)

An agent says a search finished. The terminal prints the same message. Can you find what the program searched for, how many times it tried and what it would say if the search failed?

Start by explaining one line of Python in your own words. Follow a value through functions, objects and files. By the final part, you can run a library assistant and test whether an agent’s edit changed its behavior.

## Try a ten-minute lesson

1. Open [chapter 19](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19). What will `record.get("score", 0)` return if the key is missing? What if the key exists with the value `None`?
2. Click **Next** until the highlight reaches `print`. Check the value of `score` before you reveal the output.
3. Switch to **Variant**. Predict what changes, then step through the example to check your answer.

New to Python? See [Opening a Python file](appendix/start.md). Ready for classes and objects? [Start at chapter 43](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#43). Each part contains seven chapters and ends with a review question.

## Inside the reader

| [Step through chapter 19](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19) | [Explore shared references in dark mode](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab1) |
|:---:|:---:|
| [![The value of score just before print runs](assets/trace-en.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#19) | [![Both names point to the same list after an append](assets/lab-en.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#lab1) |

## Choose a part

| Part | Open in the reader | What to look for |
|---:|---|---|
| 01 | [From a script to its first output](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#1) | Look for the action first. A string can explain the code or supply input to a function. |
| 02 | [Values, types and truth](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#8) | Try putting the same character inside and outside quotes. How does that change the calculation? |
| 03 | [Containers and shared references](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#15) | Identify the container. Does the code take one item, copy the outer layer or change the original object? |
| 04 | [Conditions, loops and exceptions](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#22) | Trace every early exit. Which inputs skip the next line? |
| 05 | [From arguments to return values](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#29) | Treat a function as a contract. Find its inputs, its return value and any changes it makes outside the function. |
| 06 | [Unpacking compact expressions](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#36) | Even a single line has an order of execution. Find the data source, the filter and the final expression. |
| 07 | [How objects share the work](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#43) | At each dot, ask who owns the data and who implements the action. |
| 08 | [Iteration, wrappers and resources](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#50) | Some lines define work that another line triggers later. |
| 09 | [Type hints and data boundaries](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#57) | Type hints express intent. For external data, find the statements that actually check the values. |
| 10 | [Modules, entry points and configuration](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#64) | When reading across files, trace imports separately from the calls that run the application. |
| 11 | [Files, text and the standard library](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#71) | Follow a record from a file path to bytes and then to a Python object. |
| 12 | [Network requests and databases](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#78) | At each boundary, check both the format and the meaning of the data. |
| 13 | [Concurrency, async and timing](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#85) | Draw two timelines. Look for waits that can overlap and identify who writes to shared data. |
| 14 | [What the model sees](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#92) | Inspect the actual request. Separate the input and available context from what the model infers. |
| 15 | [Tool calls and the agent loop](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#99) | Track model proposals and program actions separately. The host produces side effects when it executes a tool. |
| 16 | [Retrieval, memory and workflows](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#106) | Can you follow each citation in an answer back to its source? |
| 17 | [Reviewing changes and testing fixes](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#113) | Turn a vague requirement into a claim you can test with a small counterexample. |
| 18 | [From snippets to a working project](https://hanhandan1.github.io/read-python-in-agent-era/?lang=en#120) | Trace a successful run through the repository. Then ask where you would see evidence of a failure. |

## Read offline

[Download the ZIP](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/heads/main.zip), extract it and open [visualizations/index.html](visualizations/index.html) in a browser. Choose **English** in the top bar. You can search in either language and replay examples without a network connection. The reader displays recorded runs. It does not execute code or contact a model.

To run the examples yourself, use CPython 3.13. Open a terminal in the repository root and run any of these commands.

```powershell
python examples/019.py
python exercises/019.py
python projects/library/main.py "周日还书"
python tests/check.py
```

The first two commands run the original example and the exercise. The third follows a question about Sunday returns through three files. The last checks links, examples and test cases. Review the code before running it.

## More resources

[Quick reference](cheatsheets/README.md) · [Exercises](exercises/README.md) · [Solutions](solutions/README.md) · [Deeper explanations](appendix/deeper.md) · [Five frameworks](appendix/frameworks.md) · [Five projects](projects/README.md) · [Review checklist](appendix/review.md) · [References](appendix/sources.md)

Lessons on models, networking and permissions use local data, rules or simulated responses to show control flow and data changes. These simulations cannot measure model quality. Framework examples have [separate setup instructions](frameworks/README.md).

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
