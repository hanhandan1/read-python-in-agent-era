[简体中文](../../book/148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md) · [Contents](../SUMMARY.md) · [← 147](147%20Versioned%20handoffs%20between%20agents.md) · [149 →](149%20Previewing%20browser%20and%20file%20actions.md)

Part 23 · Connecting memory and collaborators · 148 / 158

# 148　Reading framework scheduling through state graphs

Before you start · [109 How a state machine prevents skipped steps](109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md) · [147 Versioned handoffs between agents](147%20Versioned%20handoffs%20between%20agents.md)

When reading LangGraph, LangChain or the OpenAI Agents SDK, hide the library name first. Who stores state, chooses the next action and decides when to finish?

## Predict the output

[Source](../examples/148.py) · [Replay guide](../visualizations/README.md)

```python
def reduce_steps(prior, delta):
    return prior + delta
state = {"steps": ["read"]}
update = {"steps": ["test"]}
state["steps"] = reduce_steps(state["steps"], update["steps"])
print(state["steps"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def reduce_steps(prior, delta):`|Declare a reducer contract.|
|2|`return prior + delta`|Build a new list retaining history.|
|3|`state = {"steps": ["read"]}`|Start from a checkpoint.|
|4|`update = {"steps": ["test"]}`|Emit just the new event.|
|5|`state["steps"] = reduce_steps(state["steps"], update["steps"])`|Apply the field reducer.|
|6|`print(state["steps"])`|Inspect event retention.|

**Output**

```text
['read', 'test']
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 4 → 5 → 2 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Reducer`　A function combining prior state with a delta. Different fields may use different rules. [↗ 148](148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

## Why it works

Trace a public entry through node execution, state merging and routing. Compare this small reducer to StateGraph, compile and invoke in LangGraph. Mutating a shared list and also returning its full contents can duplicate entries under an append reducer.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Does replacement preserve history?　[Exercise](../exercises/148.py)

```python
def reduce_steps(prior, delta):
    return delta
state = {"steps": ["read"]}
update = {"steps": ["test"]}
state["steps"] = reduce_steps(state["steps"], update["steps"])
print(state["steps"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-    return prior + delta
+    return delta
```

```text
['test']
```

The node emits only a delta. Replacement loses read. Inspect the reducer selected for that field.

`1 → 3 → 4 → 5 → 2 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`def reduce_steps(prior, delta):`|Declare a reducer contract.|
|2|`return delta`|The node emits only a delta. Replacement loses read. Inspect the reducer selected for that field.|
|3|`state = {"steps": ["read"]}`|Start from a checkpoint.|
|4|`update = {"steps": ["test"]}`|Emit just the new event.|
|5|`state["steps"] = reduce_steps(state["steps"], update["steps"])`|Apply the field reducer.|
|6|`print(state["steps"])`|Inspect event retention.|

- `Reducer`　A function combining prior state with a delta. Different fields may use different rules. [↗ 148](148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

</details>

## Part review

When should a stored result be rejected?

<details><summary>Suggested approach</summary>

Check scope, expiry, correlation and the active revision.

</details>

## Independent review

Write twice into the same state and inspect whether the reducer appends or replaces.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md) · [Contents](../SUMMARY.md) · [← 147](147%20Versioned%20handoffs%20between%20agents.md) · [149 →](149%20Previewing%20browser%20and%20file%20actions.md)
