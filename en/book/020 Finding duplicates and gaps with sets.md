[简体中文](../../book/020%20%E9%9B%86%E5%90%88%E5%8E%BB%E9%87%8D%E4%B8%8E%E5%B7%AE%E9%9B%86.md) · [Contents](../SUMMARY.md) · [← 019](019%20Missing%20fields%20in%20dictionaries.md) · [021 →](021%20Why%20did%20the%20backup%20change%20too.md)

Part 3 · Containers and shared references · 20 / 158

# 020　Finding duplicates and gaps with sets

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md)

Compare the reading plan with the pages already seen. Repeated visits should count only once. A set keeps distinct members. Two equal entries in the input represent one member in the result. Positions carry no meaning here, so use membership and set operations instead of indexing.

## Predict the output

[Source](../examples/020.py) · [Replay guide](../visualizations/README.md)

```python
planned = {"guide", "index", "example"}
seen = set(["index", "index", "appendix"])
missing = planned - seen
print(sorted(missing), sorted(planned & seen))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`planned = {"guide", "index", "example"}`|Describe intended pages.|
|2|`seen = set(["index", "index", "appendix"])`|Collapse duplicate visits.|
|3|`missing = planned - seen`|Remove seen pages from the plan.|
|4|`print(sorted(missing), sorted(planned & seen))`|Sort missing and shared items for display.|

**Output**

```text
['example', 'guide'] ['index']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `&`　Intersect sets or perform bitwise AND. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

## Why it works

Sets model membership. Difference is directional, intersection is symmetric. Sorting stabilizes the display without changing either set.

## What changes in this version?

What does the reversed difference mean?　[Exercise](../exercises/020.py)

```python
planned = {"guide", "index", "example"}
seen = set(["index", "index", "appendix"])
missing = seen - planned
print(sorted(missing), sorted(planned & seen))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-missing = planned - seen
+missing = seen - planned
```

```text
['appendix'] ['index']
```

Only the appendix was visited outside the plan. The shared index remains in the intersection.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`planned = {"guide", "index", "example"}`|Describe intended pages.|
|2|`seen = set(["index", "index", "appendix"])`|Collapse duplicate visits.|
|3|`missing = seen - planned`|Only the appendix was visited outside the plan. The shared index remains in the intersection.|
|4|`print(sorted(missing), sorted(planned & seen))`|Sort missing and shared items for display.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `&`　Intersect sets or perform bitwise AND. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

</details>

## Independent review

Check set subtraction in both directions. Missing permissions and unexpected grants require different actions.

[Workshop](../appendix/studio.md) · 039 Which set members are missing?

---

[简体中文](../../book/020%20%E9%9B%86%E5%90%88%E5%8E%BB%E9%87%8D%E4%B8%8E%E5%B7%AE%E9%9B%86.md) · [Contents](../SUMMARY.md) · [← 019](019%20Missing%20fields%20in%20dictionaries.md) · [021 →](021%20Why%20did%20the%20backup%20change%20too.md)
