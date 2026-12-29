[简体中文](../../book/089%20gather%20%E5%B9%B6%E5%8F%91%E7%AD%89%E5%BE%85.md) · [Contents](../SUMMARY.md) · [← 088](088%20When%20does%20a%20coroutine%20start%20running.md) · [090 →](090%20Who%20takes%20a%20task%20from%20the%20queue.md)

Part 13 · Concurrency, async and timing · 89 / 158

# 089　Waiting for tasks with gather()

Before you start · [088 When does a coroutine start running?](088%20When%20does%20a%20coroutine%20start%20running.md)

Two chapter loads are submitted together. Can result position tell us which finished first? Concurrent waiting is useful when jobs can proceed independently. Check where they are scheduled and how their results are collected.

## Predict the output

[Source](../examples/089.py) · [Replay guide](../visualizations/README.md)

```python
import asyncio
async def load(chapter):
    await asyncio.sleep(0)
    return f"Chapter {chapter}"
async def main():
    return await asyncio.gather(load(3), load(1))
print(asyncio.run(main()))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import asyncio`|Load asyncio.|
|2|`async def load(chapter):`|Define one chapter load.|
|3|`await asyncio.sleep(0)`|Include a suspension point.|
|4|`return f"Chapter {chapter}"`|Build a chapter label.|
|5|`async def main():`|Define the coordinator.|
|6|`return await asyncio.gather(load(3), load(1))`|Wait for both in argument order.|
|7|`print(asyncio.run(main()))`|Run the coordinator.|

**Output**

```text
['Chapter 3', 'Chapter 1']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 5 → 7 → 6 → 3 → 3 → 4 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `async`　Declare an asynchronous operation. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `await`　Suspend as needed until an awaitable delivers its result. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `sleep`　Pause execution. asyncio.sleep lets other tasks run when awaited. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `gather`　Wait for multiple awaitables and collect results in argument order. [↗ 089](089%20Waiting%20for%20tasks%20with%20gather.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

gather schedules coroutine arguments and returns their results in argument order. Completion order is a separate observation.

## What changes in this version?

What does swapping the two calls change?　[Exercise](../exercises/089.py)

```python
import asyncio
async def load(chapter):
    await asyncio.sleep(0)
    return f"Chapter {chapter}"
async def main():
    return await asyncio.gather(load(1), load(3))
print(asyncio.run(main()))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-    return await asyncio.gather(load(3), load(1))
+    return await asyncio.gather(load(1), load(3))
```

```text
['Chapter 1', 'Chapter 3']
```

The result list now starts with chapter one. The output alone still cannot establish timing.

`1 → 2 → 5 → 7 → 6 → 3 → 3 → 4 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`import asyncio`|Load asyncio.|
|2|`async def load(chapter):`|Define one chapter load.|
|3|`await asyncio.sleep(0)`|Include a suspension point.|
|4|`return f"Chapter {chapter}"`|Build a chapter label.|
|5|`async def main():`|Define the coordinator.|
|6|`return await asyncio.gather(load(1), load(3))`|The result list now starts with chapter one. The output alone still cannot establish timing.|
|7|`print(asyncio.run(main()))`|Run the coordinator.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `async`　Declare an asynchronous operation. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `await`　Suspend as needed until an awaitable delivers its result. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `sleep`　Pause execution. asyncio.sleep lets other tasks run when awaited. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `gather`　Wait for multiple awaitables and collect results in argument order. [↗ 089](089%20Waiting%20for%20tasks%20with%20gather.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Make the second task finish first. Compare gather results with argument order.

[Workshop](../appendix/studio.md) · 007 How much waiting can overlap?

---

[简体中文](../../book/089%20gather%20%E5%B9%B6%E5%8F%91%E7%AD%89%E5%BE%85.md) · [Contents](../SUMMARY.md) · [← 088](088%20When%20does%20a%20coroutine%20start%20running.md) · [090 →](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
