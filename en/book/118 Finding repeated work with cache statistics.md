[简体中文](../../book/118%20%E7%BC%93%E5%AD%98%E5%91%BD%E4%B8%AD%E4%B8%8E%E6%80%A7%E8%83%BD%E5%88%86%E6%9E%90.md) · [Contents](../SUMMARY.md) · [← 117](117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · [119 →](119%20Following%20tool%20permissions%20to%20side%20effects.md)

Part 17 · Reviewing changes and testing fixes · 118 / 158

# 118　Finding repeated work with cache statistics

Before you start · [053 Where does a decorated name point?](053%20Where%20does%20a%20decorated%20name%20point.md) · [117 Turning a bug into a regression test](117%20Turning%20a%20bug%20into%20a%20regression%20test.md)

An identical result may come from computation or a cache. Look for measurements that distinguish them. Before optimizing, measure how much work repeats. A cache hit supplies a prior result without running the function body again.

## Predict the output

[Source](../examples/118.py) · [Replay guide](../visualizations/README.md)

```python
from functools import lru_cache
@lru_cache(maxsize=2)
def build(topic):
    return topic.upper()
for query in ["ai", "db", "ai"]:
    print(build(query))
info = build.cache_info()
print("hits", info.hits, "misses", info.misses)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from functools import lru_cache`|Load memoization.|
|2|`@lru_cache(maxsize=2)`|Keep two recent argument combinations.|
|3|`def build(topic):`|Define the cached operation.|
|4|`return topic.upper()`|Compute on misses.|
|5|`for query in ["ai", "db", "ai"]:`|Repeat the first query after another key.|
|6|`print(build(query))`|Show each result.|
|7|`info = build.cache_info()`|Read cache statistics.|
|8|`print("hits", info.hits, "misses", info.misses)`|Compare reuse and recomputation.|

**Output**

```text
AI
DB
AI
hits 1 misses 2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 2 → 3 → 5 → 6 → 4 → 5 → 6 → 4 → 5 → 6 → 5 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `lru_cache`　Memoize recent calls using a bounded least-recently-used cache when configured. [↗ 118](118%20Finding%20repeated%20work%20with%20cache%20statistics.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `upper`　Return uppercase text. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `info`　Submit a routine event. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `cache_info`　Read hit, miss and size statistics. [↗ 118](118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

## Why it works

An LRU cache evicts the least recently used entry when full. Size it for the working set and include relevant context in cache keys.

## What changes in this version?

Why does the final AI still print after eviction?　[Exercise](../exercises/118.py)

```python
from functools import lru_cache
@lru_cache(maxsize=1)
def build(topic):
    return topic.upper()
for query in ["ai", "db", "ai"]:
    print(build(query))
info = build.cache_info()
print("hits", info.hits, "misses", info.misses)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-@lru_cache(maxsize=2)
+@lru_cache(maxsize=1)
```

```text
AI
DB
AI
hits 0 misses 3
```

With one slot, db displaces ai. The last ai is recomputed. Outputs agree but misses rise to three.

`1 → 2 → 3 → 2 → 3 → 5 → 6 → 4 → 5 → 6 → 4 → 5 → 6 → 4 → 5 → 7 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`from functools import lru_cache`|Load memoization.|
|2|`@lru_cache(maxsize=1)`|With one slot, db displaces ai. The last ai is recomputed. Outputs agree but misses rise to three.|
|3|`def build(topic):`|Define the cached operation.|
|4|`return topic.upper()`|Compute on misses.|
|5|`for query in ["ai", "db", "ai"]:`|Repeat the first query after another key.|
|6|`print(build(query))`|Show each result.|
|7|`info = build.cache_info()`|Read cache statistics.|
|8|`print("hits", info.hits, "misses", info.misses)`|Compare reuse and recomputation.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `lru_cache`　Memoize recent calls using a bounded least-recently-used cache when configured. [↗ 118](118%20Finding%20repeated%20work%20with%20cache%20statistics.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `upper`　Return uppercase text. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `info`　Submit a routine event. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `cache_info`　Read hit, miss and size statistics. [↗ 118](118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

</details>

## Independent review

Alternate two requests. Does a small cache keep evicting the next needed item?

[Workshop](../appendix/studio.md) · 086 Which computations did the cache save?

---

[简体中文](../../book/118%20%E7%BC%93%E5%AD%98%E5%91%BD%E4%B8%AD%E4%B8%8E%E6%80%A7%E8%83%BD%E5%88%86%E6%9E%90.md) · [Contents](../SUMMARY.md) · [← 117](117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · [119 →](119%20Following%20tool%20permissions%20to%20side%20effects.md)
