[简体中文](../../book/090%20%E4%BB%BB%E5%8A%A1%E9%98%9F%E5%88%97%E4%B8%8E%E6%B6%88%E8%B4%B9%E8%80%85.md) · [Contents](../SUMMARY.md) · [← 089](089%20Waiting%20for%20tasks%20with%20gather.md) · [091 →](091%20How%20an%20update%20gets%20lost.md)

Part 13 · Concurrency, async and timing · 90 / 158

# 090　Who takes a task from the queue?

Before you start · [017 When does a list change in place?](017%20When%20does%20a%20list%20change%20in%20place.md) · [086 Collecting results from a thread pool](086%20Collecting%20results%20from%20a%20thread%20pool.md)

A queue holds page numbers. Does a smaller page get priority? A queue gives producers and consumers a shared handoff point. Acknowledging work is separate from taking it out of the queue.

## Predict the output

[Source](../examples/090.py) · [Replay guide](../visualizations/README.md)

```python
from queue import Queue
inbox = Queue(maxsize=3)
for page in [8, 2, 5]:
    inbox.put_nowait(page)
current = inbox.get_nowait()
print(current, inbox.qsize())
inbox.task_done()
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from queue import Queue`|Import the synchronized queue.|
|2|`inbox = Queue(maxsize=3)`|Set its maximum size.|
|3|`for page in [8, 2, 5]:`|Visit pages in submission order.|
|4|`inbox.put_nowait(page)`|Enqueue without waiting.|
|5|`current = inbox.get_nowait()`|Take the oldest item.|
|6|`print(current, inbox.qsize())`|Inspect the item and queue size.|
|7|`inbox.task_done()`|Acknowledge the finished item.|

**Output**

```text
8 2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 3 → 4 → 3 → 4 → 3 → 5 → 6 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Queue`　Coordinate producers and consumers through a FIFO queue. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `put_nowait`　Insert without waiting or raise Full. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `get_nowait`　Remove without waiting or raise Empty. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `qsize`　Inspect queue size. It may change immediately under concurrency. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `task_done`　Acknowledge one unit of finished work. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)

## Why it works

This queue is first in, first out. Removing an item changes its size. task_done records completion separately. Nonblocking operations can raise when full or empty.

## What changes in this version?

Which item leaves first with two submissions?　[Exercise](../exercises/090.py)

```python
from queue import Queue
inbox = Queue(maxsize=3)
for page in [2, 8]:
    inbox.put_nowait(page)
current = inbox.get_nowait()
print(current, inbox.qsize())
inbox.task_done()
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-for page in [8, 2, 5]:
+for page in [2, 8]:
```

```text
2 1
```

Page two arrives first and one item remains. Capacity is still three.

`1 → 2 → 3 → 4 → 3 → 4 → 3 → 5 → 6 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`from queue import Queue`|Import the synchronized queue.|
|2|`inbox = Queue(maxsize=3)`|Set its maximum size.|
|3|`for page in [2, 8]:`|Page two arrives first and one item remains. Capacity is still three.|
|4|`inbox.put_nowait(page)`|Enqueue without waiting.|
|5|`current = inbox.get_nowait()`|Take the oldest item.|
|6|`print(current, inbox.qsize())`|Inspect the item and queue size.|
|7|`inbox.task_done()`|Acknowledge the finished item.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Queue`　Coordinate producers and consumers through a FIFO queue. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `put_nowait`　Insert without waiting or raise Full. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `get_nowait`　Remove without waiting or raise Empty. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `qsize`　Inspect queue size. It may change immediately under concurrency. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)
- `task_done`　Acknowledge one unit of finished work. [↗ 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md)

</details>

## Independent review

A dequeued job may still be running. Distinguish retrieval from acknowledgement.

[Workshop](../appendix/studio.md) · 044 Which end supplies the next job?

---

[简体中文](../../book/090%20%E4%BB%BB%E5%8A%A1%E9%98%9F%E5%88%97%E4%B8%8E%E6%B6%88%E8%B4%B9%E8%80%85.md) · [Contents](../SUMMARY.md) · [← 089](089%20Waiting%20for%20tasks%20with%20gather.md) · [091 →](091%20How%20an%20update%20gets%20lost.md)
