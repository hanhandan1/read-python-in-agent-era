[简体中文](../../book/141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md) · [Contents](../SUMMARY.md) · [← 140](140%20Model%20SDK%20response%20adapters.md) · [142 →](142%20Choosing%20prompt%20context.md)

Part 22 · From vectors to agent decisions · 141 / 158

# 141　Writing an agent observation loop

Before you start · [140 Model SDK response adapters](140%20Model%20SDK%20response%20adapters.md) · [099 Who chooses the agent’s next step?](099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

Let the CLI assistant look up a symbol before answering. How does it know a lookup already ran?

## Predict the output

[Source](../examples/141.py) · [Replay guide](../visualizations/README.md)

```python
tools = {"lookup": lambda: "main.py"}
seen = []
for turn in range(2):
    action = "answer" if seen else "lookup"
    if action == "answer":
        print(seen[-1])
        break
    seen.append(tools[action]())
else:
    print("incomplete")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`tools = {"lookup": lambda: "main.py"}`|Register a read-only function.|
|2|`seen = []`|Collect observations.|
|3|`for turn in range(2):`|Bound decisions to two turns.|
|4|`action = "answer" if seen else "lookup"`|Use a deterministic policy.|
|5|`if action == "answer":`|Recognize the final action.|
|6|`print(seen[-1])`|Deliver the latest observation.|
|7|`break`|Skip the exhaustion branch.|
|8|`seen.append(tools[action]())`|Resolve, call and save the result.|
|9|`else:`|Run only on natural exhaustion.|
|10|`print("incomplete")`|Report an unfinished task.|

**Output**

```text
main.py
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 8 → 1 → 3 → 4 → 5 → 6 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `for…else`　Run the else suite after natural exhaustion. A break skips it. [↗ 141](141%20Writing%20an%20agent%20observation%20loop.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)

## Why it works

Separate policy, tools and observations. The policy sees prior results, the host dispatches a registered function and the next turn sees its output. Follow the loop else on exhaustion. Publishing the last raw tool result would bypass review.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Why is one turn insufficient even when the lookup succeeds?　[Exercise](../exercises/141.py)

```python
tools = {"lookup": lambda: "main.py"}
seen = []
for turn in range(1):
    action = "answer" if seen else "lookup"
    if action == "answer":
        print(seen[-1])
        break
    seen.append(tools[action]())
else:
    print("incomplete")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-for turn in range(2):
+for turn in range(1):
```

```text
incomplete
```

Turn one only records an observation. Without another turn to answer, the loop exhausts and runs else.

`1 → 2 → 3 → 4 → 5 → 8 → 1 → 3 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`tools = {"lookup": lambda: "main.py"}`|Register a read-only function.|
|2|`seen = []`|Collect observations.|
|3|`for turn in range(1):`|Turn one only records an observation. Without another turn to answer, the loop exhausts and runs else.|
|4|`action = "answer" if seen else "lookup"`|Use a deterministic policy.|
|5|`if action == "answer":`|Recognize the final action.|
|6|`print(seen[-1])`|Deliver the latest observation.|
|7|`break`|Skip the exhaustion branch.|
|8|`seen.append(tools[action]())`|Resolve, call and save the result.|
|9|`else:`|Run only on natural exhaustion.|
|10|`print("incomplete")`|Report an unfinished task.|

- `for…else`　Run the else suite after natural exhaustion. A break skips it. [↗ 141](141%20Writing%20an%20agent%20observation%20loop.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)

</details>

## Independent review

A tool observation is present without a final answer. Test turn exhaustion.

[Workshop](../appendix/studio.md) · 107 How does observation change the plan?

---

[简体中文](../../book/141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md) · [Contents](../SUMMARY.md) · [← 140](140%20Model%20SDK%20response%20adapters.md) · [142 →](142%20Choosing%20prompt%20context.md)
