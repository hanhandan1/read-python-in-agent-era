[简体中文](../../book/091%20%E7%AB%9E%E6%80%81%E6%9D%A1%E4%BB%B6%E4%B8%8E%E4%B8%A2%E5%A4%B1%E6%9B%B4%E6%96%B0.md) · [Contents](../SUMMARY.md) · [← 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md) · [092 →](092%20How%20many%20tokens%20are%20in%20a%20sentence.md)

Part 13 · Concurrency, async and timing · 91 / 158

# 091　How an update gets lost

Before you start · [021 Why did the backup change too?](021%20Why%20did%20the%20backup%20change%20too.md) · [088 When does a coroutine start running?](088%20When%20does%20a%20coroutine%20start%20running.md)

Two workers increment the same counter. Reproduce a lost update without relying on a scheduler. An update that appears to be one business operation may contain a read, a calculation and a write. Other work can intervene between those steps.

## Predict the output

[Source](../examples/091.py) · [Replay guide](../visualizations/README.md)

```python
stats = {"done": 0}
first = stats["done"]
second = stats["done"]
stats["done"] = first + 1
stats["done"] = second + 1
print(stats["done"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`stats = {"done": 0}`|Initialize the shared record.|
|2|`first = stats["done"]`|Take the first snapshot.|
|3|`second = stats["done"]`|Take another before any write.|
|4|`stats["done"] = first + 1`|Apply the first increment.|
|5|`stats["done"] = second + 1`|Overwrite from stale data.|
|6|`print(stats["done"])`|Inspect the final count.|

**Output**

```text
1
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Both readers observe zero. Each writes one. In concurrent code protect the whole read-modify-write operation or serialize updates through one owner.

## What changes in this version?

Does a fresh read solve every race?　[Exercise](../exercises/091.py)

```python
stats = {"done": 0}
first = stats["done"]
second = stats["done"]
stats["done"] = first + 1
stats["done"] = stats["done"] + 1
print(stats["done"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-stats["done"] = second + 1
+stats["done"] = stats["done"] + 1
```

```text
2
```

It gives two for this deliberately ordered trace. Another interleaving could still interfere without synchronization.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`stats = {"done": 0}`|Initialize the shared record.|
|2|`first = stats["done"]`|Take the first snapshot.|
|3|`second = stats["done"]`|Take another before any write.|
|4|`stats["done"] = first + 1`|Apply the first increment.|
|5|`stats["done"] = stats["done"] + 1`|It gives two for this deliberately ordered trace. Another interleaving could still interfere without synchronization.|
|6|`print(stats["done"])`|Inspect the final count.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

How can two increments add only one?

<details><summary>Suggested approach</summary>

Both readers may see the same old value. Locate suspension points before the write.

</details>

## Independent review

Two writers can read the same stale value. Treat read and update as one critical section.

[Workshop](../appendix/studio.md) · 071 Why is one update lost?

---

[简体中文](../../book/091%20%E7%AB%9E%E6%80%81%E6%9D%A1%E4%BB%B6%E4%B8%8E%E4%B8%A2%E5%A4%B1%E6%9B%B4%E6%96%B0.md) · [Contents](../SUMMARY.md) · [← 090](090%20Who%20takes%20a%20task%20from%20the%20queue.md) · [092 →](092%20How%20many%20tokens%20are%20in%20a%20sentence.md)
