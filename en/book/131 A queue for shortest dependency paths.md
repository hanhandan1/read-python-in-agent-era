[简体中文](../../book/131%20%E9%98%9F%E5%88%97%E4%B8%8E%E6%9C%80%E7%9F%AD%E4%BE%9D%E8%B5%96%E8%B7%AF%E5%BE%84.md) · [Contents](../SUMMARY.md) · [← 130](130%20From%20a%20script%20to%20a%20command%20line%20question.md) · [132 →](132%20Closure%20cells%20in%20bytecode.md)

Part 20 · From data structures to replaceable components · 131 / 158

# 131　A queue for shortest dependency paths

> Trace how a tool is found, loaded and invoked.

```mermaid
flowchart LR
    N0["Search"] --> N1["Scope"] --> N2["Signature"] --> N3["Dependencies"] --> N4["Adapters"]
```

Before you start · [090 Who takes a task from the queue?](090%20Who%20takes%20a%20task%20from%20the%20queue.md) · [020 Finding duplicates and gaps with sets](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

An entry point calls an index and a cache. How do we find the path with the fewest calls?

## Predict the output

[Source](../examples/131.py) · [Replay guide](../visualizations/README.md)

```python
from collections import deque
edges = {"app": ["index", "db"], "index": ["db"], "db": ["app"]}
todo = deque(["app"])
dist = {"app": 0}
while todo:
    here = todo.popleft()
    for child in edges[here]:
        if child not in dist:
            dist[child] = dist[here] + 1
            todo.append(child)
print(dist["db"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from collections import deque`|Import a double-ended queue.|
|2|`edges = {"app": ["index", "db"], "index": ["db"], "db": ["app"]}`|List direct callees for each node.|
|3|`todo = deque(["app"])`|Queue the starting node.|
|4|`dist = {"app": 0}`|Use distances as a visited set.|
|5|`while todo:`|Continue while work remains.|
|6|`here = todo.popleft()`|Take the oldest node.|
|7|`for child in edges[here]:`|Visit its outgoing edges.|
|8|`if child not in dist:`|Record only first discovery.|
|9|`dist[child] = dist[here] + 1`|Count one extra call.|
|10|`todo.append(child)`|Schedule the new node at the back.|
|11|`print(dist["db"])`|Report the shortest distance.|

**Output**

```text
1
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 7 → 8 → 9 → 10 → 7 → 5 → 6 → 7 → 8 → 7 → 5 → 6 → 7 → 8 → 7 → 5 → 11`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `deque.popleft`　Remove and return the leftmost element. An empty deque raises IndexError. [↗ 131](131%20A%20queue%20for%20shortest%20dependency%20paths.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

## Why it works

A FIFO queue visits nearby nodes first. Marking on enqueue prevents cycles and repeated expansion. Follow deque.popleft. With adjacency lists we visit each reachable vertex and outgoing edge once. A stack may discover a longer path first.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

[Lab 13 · Shortest paths in a queue](../visualizations/README.md#lab13)

## What changes in this version?

Can we still reach the database without the shortcut?　[Exercise](../exercises/131.py)

```python
from collections import deque
edges = {"app": ["index"], "index": ["db"], "db": ["app"]}
todo = deque(["app"])
dist = {"app": 0}
while todo:
    here = todo.popleft()
    for child in edges[here]:
        if child not in dist:
            dist[child] = dist[here] + 1
            todo.append(child)
print(dist["db"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-edges = {"app": ["index", "db"], "index": ["db"], "db": ["app"]}
+edges = {"app": ["index"], "index": ["db"], "db": ["app"]}
```

```text
2
```

The index still leads to the database in two hops instead of one. The back edge cannot enqueue the entry again.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 7 → 5 → 6 → 7 → 8 → 9 → 10 → 7 → 5 → 6 → 7 → 8 → 7 → 5 → 11`

|Line|Source|What happens|
|---:|---|---|
|1|`from collections import deque`|Import a double-ended queue.|
|2|`edges = {"app": ["index"], "index": ["db"], "db": ["app"]}`|The index still leads to the database in two hops instead of one. The back edge cannot enqueue the entry again.|
|3|`todo = deque(["app"])`|Queue the starting node.|
|4|`dist = {"app": 0}`|Use distances as a visited set.|
|5|`while todo:`|Continue while work remains.|
|6|`here = todo.popleft()`|Take the oldest node.|
|7|`for child in edges[here]:`|Visit its outgoing edges.|
|8|`if child not in dist:`|Record only first discovery.|
|9|`dist[child] = dist[here] + 1`|Count one extra call.|
|10|`todo.append(child)`|Schedule the new node at the back.|
|11|`print(dist["db"])`|Report the shortest distance.|

- `deque.popleft`　Remove and return the leftmost element. An empty deque raises IndexError. [↗ 131](131%20A%20queue%20for%20shortest%20dependency%20paths.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

</details>

## Independent review

Remove the direct edge and trace the remaining path via another node.

[Workshop](../appendix/studio.md) · 013 Which nodes are reached first?

---

[简体中文](../../book/131%20%E9%98%9F%E5%88%97%E4%B8%8E%E6%9C%80%E7%9F%AD%E4%BE%9D%E8%B5%96%E8%B7%AF%E5%BE%84.md) · [Contents](../SUMMARY.md) · [← 130](130%20From%20a%20script%20to%20a%20command%20line%20question.md) · [132 →](132%20Closure%20cells%20in%20bytecode.md)
