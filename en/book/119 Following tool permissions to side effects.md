[简体中文](../../book/119%20%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90%E4%B8%8E%E5%89%AF%E4%BD%9C%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 118](118%20Finding%20repeated%20work%20with%20cache%20statistics.md) · [120 →](120%20Library%20assistant%201%20Acceptance%20criteria.md)

Part 17 · Reviewing changes and testing fixes · 119 / 158

# 119　Following tool permissions to side effects

Before you start · [102 Resolving a tool name to a function](102%20Resolving%20a%20tool%20name%20to%20a%20function.md) · [117 Turning a bug into a regression test](117%20Turning%20a%20bug%20into%20a%20regression%20test.md)

A user approved a preview of one draft. Does that include another draft with the same operation? A decision about permission must name the requested action and the exact resource. Approval for one draft should never silently transfer to another.

## Predict the output

[Source](../examples/119.py) · [Replay guide](../visualizations/README.md)

```python
approved = {("preview", "draft A")}
proposal = ("preview", "draft B")
effects = []
if proposal in approved:
    effects.append(proposal)
else:
    print("confirm again")
print("executed", effects)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`approved = {("preview", "draft A")}`|Authorize a specific pair.|
|2|`proposal = ("preview", "draft B")`|Propose a different target.|
|3|`effects = []`|Prepare an observable effect log.|
|4|`if proposal in approved:`|Check full membership.|
|5|`effects.append(proposal)`|Record an allowed action.|
|6|`else:`|Handle an unapproved request.|
|7|`print("confirm again")`|Ask for renewed confirmation.|
|8|`print("executed", effects)`|Inspect what actually happened.|

**Output**

```text
confirm again
executed []
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Check the operation and target together immediately before the effect. This example records a simulated action in a list. Real approval should also bind the content version.

## What changes in this version?

When does the effect list change?　[Exercise](../exercises/119.py)

```python
approved = {("preview", "draft A")}
proposal = ("preview", "draft A")
effects = []
if proposal in approved:
    effects.append(proposal)
else:
    print("confirm again")
print("executed", effects)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-proposal = ("preview", "draft B")
+proposal = ("preview", "draft A")
```

```text
executed [('preview', 'draft A')]
```

Only the exact approved pair passes. The revised proposal targets draft A and records one effect.

`1 → 2 → 3 → 4 → 5 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`approved = {("preview", "draft A")}`|Authorize a specific pair.|
|2|`proposal = ("preview", "draft A")`|Only the exact approved pair passes. The revised proposal targets draft A and records one effect.|
|3|`effects = []`|Prepare an observable effect log.|
|4|`if proposal in approved:`|Check full membership.|
|5|`effects.append(proposal)`|Record an allowed action.|
|6|`else:`|Handle an unapproved request.|
|7|`print("confirm again")`|Ask for renewed confirmation.|
|8|`print("executed", effects)`|Inspect what actually happened.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

Which input exposes a changed comparison?

<details><summary>Suggested approach</summary>

Try the limit itself and its nearest legal neighbors. Equality is the deciding case.

</details>

## Independent review

Approve draft A and switch to B. Check both target and operation.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/119%20%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90%E4%B8%8E%E5%89%AF%E4%BD%9C%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 118](118%20Finding%20repeated%20work%20with%20cache%20statistics.md) · [120 →](120%20Library%20assistant%201%20Acceptance%20criteria.md)
