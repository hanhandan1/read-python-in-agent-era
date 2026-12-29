[简体中文](../../book/088%20%E5%8D%8F%E7%A8%8B%E4%B8%8E%20await.md) · [Contents](../SUMMARY.md) · [← 087](087%20Process%20boundaries%20and%20the%20GIL.md) · [089 →](089%20Waiting%20for%20tasks%20with%20gather.md)

Part 13 · Concurrency, async and timing · 88 / 158

# 088　When does a coroutine start running?

Before you start · [051 Where does execution resume after yield?](051%20Where%20does%20execution%20resume%20after%20yield.md) · [085 Who is waiting for whom?](085%20Who%20is%20waiting%20for%20whom.md)

Calling an async function gives you something before its first print. Identify that object. A coroutine is a resumable computation. Creating one does not by itself run its body. An event loop coordinates when runnable work gets a turn.

## Predict the output

[Source](../examples/088.py) · [Replay guide](../visualizations/README.md)

```python
import asyncio
async def read():
    print("enter function")
    await asyncio.sleep(0)
    return "contents"
job = read()
print("object created")
print(asyncio.run(job))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import asyncio`|Import the event loop tools.|
|2|`async def read():`|Define a coroutine function.|
|3|`print("enter function")`|Announce actual entry.|
|4|`await asyncio.sleep(0)`|Yield control briefly.|
|5|`return "contents"`|Return a title.|
|6|`job = read()`|Obtain the coroutine object.|
|7|`print("object created")`|Log before execution.|
|8|`print(asyncio.run(job))`|Drive the coroutine and print its result.|

**Output**

```text
object created
enter function
contents
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 6 → 7 → 8 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `async`　Declare an asynchronous operation. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `await`　Suspend as needed until an awaitable delivers its result. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `sleep`　Pause execution. asyncio.sleep lets other tasks run when awaited. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

## Why it works

The call creates a coroutine. asyncio.run drives it in an event loop. Awaiting sleep with zero gives other ready work a chance to run.

## What changes in this version?

Does changing the return value alter message order?　[Exercise](../exercises/088.py)

```python
import asyncio
async def read():
    print("enter function")
    await asyncio.sleep(0)
    return "body"
job = read()
print("object created")
print(asyncio.run(job))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-    return "contents"
+    return "body"
```

```text
object created
enter function
body
```

Object creation still precedes entry. Only the final returned text changes to body.

`1 → 2 → 6 → 7 → 8 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import asyncio`|Import the event loop tools.|
|2|`async def read():`|Define a coroutine function.|
|3|`print("enter function")`|Announce actual entry.|
|4|`await asyncio.sleep(0)`|Yield control briefly.|
|5|`return "body"`|Object creation still precedes entry. Only the final returned text changes to body.|
|6|`job = read()`|Obtain the coroutine object.|
|7|`print("object created")`|Log before execution.|
|8|`print(asyncio.run(job))`|Drive the coroutine and print its result.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `async`　Declare an asynchronous operation. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `await`　Suspend as needed until an awaitable delivers its result. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `sleep`　Pause execution. asyncio.sleep lets other tasks run when awaited. [↗ 088](088%20When%20does%20a%20coroutine%20start%20running.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

</details>

## Independent review

Log at the start of a coroutine body. Compare creation with awaiting.

[Workshop](../appendix/studio.md) · 070 Does creating a coroutine run it?

---

[简体中文](../../book/088%20%E5%8D%8F%E7%A8%8B%E4%B8%8E%20await.md) · [Contents](../SUMMARY.md) · [← 087](087%20Process%20boundaries%20and%20the%20GIL.md) · [089 →](089%20Waiting%20for%20tasks%20with%20gather.md)
