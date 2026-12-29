[简体中文](../../book/105%20%E8%AE%B0%E5%BF%86%E3%80%81%E8%AE%A1%E5%88%92%E4%B8%8E%E5%81%9C%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · [Contents](../SUMMARY.md) · [← 104](104%20Tracing%20MCP%20messages%20to%20a%20tool.md) · [106 →](106%20Chunking%20evidence%20for%20RAG.md)

Part 15 · Tool calls and the agent loop · 105 / 158

# 105　Memory, planning and stopping conditions

Before you start · [020 Finding duplicates and gaps with sets](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [099 Who chooses the agent’s next step?](099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

A plan contains three actions, one already complete. How much work may the next turn perform? A plan states what remains to be done. Memory records what has happened. A limit determines whether this turn can continue.

## Predict the output

[Source](../examples/105.py) · [Replay guide](../visualizations/README.md)

```python
plan = ["organize", "proofread", "format"]
done = {"organize"}
limit = 1
pending = [name for name in plan if name not in done]
for name in pending[:limit]:
    done.add(name)
left = [name for name in plan if name not in done]
print("more work" if left else "done", left)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`plan = ["organize", "proofread", "format"]`|Order the plan.|
|2|`done = {"organize"}`|Record prior completion.|
|3|`limit = 1`|Limit this turn.|
|4|`pending = [name for name in plan if name not in done]`|Select unfinished actions.|
|5|`for name in pending[:limit]:`|Take a bounded prefix.|
|6|`done.add(name)`|Record each completion.|
|7|`left = [name for name in plan if name not in done]`|Recompute the remainder.|
|8|`print("more work" if left else "done", left)`|Distinguish continuation from completion.|

**Output**

```text
more work ['format']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5 → 6 → 5 → 7 → 7 → 7 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

Keep ordered work separate from membership in the completion set. Recompute remaining work after execution so a budget stop cannot masquerade as completion.

## What changes in this version?

What changes at a two-action limit?　[Exercise](../exercises/105.py)

```python
plan = ["organize", "proofread", "format"]
done = {"organize"}
limit = 2
pending = [name for name in plan if name not in done]
for name in pending[:limit]:
    done.add(name)
left = [name for name in plan if name not in done]
print("more work" if left else "done", left)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-limit = 1
+limit = 2
```

```text
done []
```

Both outstanding steps run. The remaining list becomes empty and the report says done.

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5 → 6 → 5 → 6 → 5 → 7 → 7 → 7 → 7 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`plan = ["organize", "proofread", "format"]`|Order the plan.|
|2|`done = {"organize"}`|Record prior completion.|
|3|`limit = 2`|Both outstanding steps run. The remaining list becomes empty and the report says done.|
|4|`pending = [name for name in plan if name not in done]`|Select unfinished actions.|
|5|`for name in pending[:limit]:`|Take a bounded prefix.|
|6|`done.add(name)`|Record each completion.|
|7|`left = [name for name in plan if name not in done]`|Recompute the remainder.|
|8|`print("more work" if left else "done", left)`|Distinguish continuation from completion.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Part review

Is a claim that an email was sent sufficient?

<details><summary>Suggested approach</summary>

Verify permission, actual tool execution and a valid receipt.

</details>

## Independent review

What status represents a tool call with no budget left to summarize?

[Workshop](../appendix/studio.md) · 102 Which turn triggers the stop?

---

[简体中文](../../book/105%20%E8%AE%B0%E5%BF%86%E3%80%81%E8%AE%A1%E5%88%92%E4%B8%8E%E5%81%9C%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · [Contents](../SUMMARY.md) · [← 104](104%20Tracing%20MCP%20messages%20to%20a%20tool.md) · [106 →](106%20Chunking%20evidence%20for%20RAG.md)
