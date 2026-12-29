[简体中文](../../book/048%20%E5%AF%B9%E8%B1%A1%E7%BB%84%E5%90%88%E4%B8%8E%E5%A7%94%E6%89%98.md) · [Contents](../SUMMARY.md) · [← 047](047%20One%20call%20different%20objects%20and%20behaviors.md) · [049 →](049%20What%20can%20an%20abstract%20class%20enforce.md)

Part 7 · How objects share the work · 48 / 158

# 048　Composition with a retriever and an assistant

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [047 One call, different objects and behaviors](047%20One%20call%20different%20objects%20and%20behaviors.md)

An assistant owns an index. Trace a request across the two objects. When a class receives another object in its initializer, follow the stored attribute to discover the collaborator. The collaborator may own data the outer object never reads directly.

## Predict the output

[Source](../examples/048.py) · [Replay guide](../visualizations/README.md)

```python
class Index:
    def __init__(self, pages):
        self.pages = pages
    def find(self, key):
        return self.pages.get(key, "unlisted")
class Assistant:
    def __init__(self, index):
        self.index = index
    def answer(self, key):
        return "found: " + self.index.find(key)
bot = Assistant(Index({"loops": "page eight"}))
print(bot.answer("loops"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Index:`|Define the lookup component.|
|2|`def __init__(self, pages):`|Accept the data source.|
|3|`self.pages = pages`|Store the mapping.|
|4|`def find(self, key):`|Take a search key.|
|5|`return self.pages.get(key, "unlisted")`|Read with a fallback.|
|6|`class Assistant:`|Define the user-facing component.|
|7|`def __init__(self, index):`|Accept an index.|
|8|`self.index = index`|Retain the collaborator.|
|9|`def answer(self, key):`|Receive a question key.|
|10|`return "found: " + self.index.find(key)`|Format the delegated result.|
|11|`bot = Assistant(Index({"loops": "page eight"}))`|Wire both objects together.|
|12|`print(bot.answer("loops"))`|Query the known topic.|

**Output**

```text
found: page eight
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 4 → 6 → 6 → 7 → 9 → 11 → 3 → 8 → 12 → 10 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `__init__`　Initialize a newly created instance. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `find`　Find a substring's position or return negative one. [↗ 108](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `index`　Locate the first equal item or raise ValueError. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Composition stores a collaborator and delegates a specific job. Replacing the index can change lookup behavior without changing the response formatter.

## What changes in this version?

Who supplies the missing-topic message?　[Exercise](../exercises/048.py)

```python
class Index:
    def __init__(self, pages):
        self.pages = pages
    def find(self, key):
        return self.pages.get(key, "unlisted")
class Assistant:
    def __init__(self, index):
        self.index = index
    def answer(self, key):
        return "found: " + self.index.find(key)
bot = Assistant(Index({"loops": "page eight"}))
print(bot.answer("conditions"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -12 +12 @@
-print(bot.answer("loops"))
+print(bot.answer("conditions"))
```

```text
found: unlisted
```

The index supplies its fallback. The assistant still adds its usual prefix.

`1 → 1 → 2 → 4 → 6 → 6 → 7 → 9 → 11 → 3 → 8 → 12 → 10 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`class Index:`|Define the lookup component.|
|2|`def __init__(self, pages):`|Accept the data source.|
|3|`self.pages = pages`|Store the mapping.|
|4|`def find(self, key):`|Take a search key.|
|5|`return self.pages.get(key, "unlisted")`|Read with a fallback.|
|6|`class Assistant:`|Define the user-facing component.|
|7|`def __init__(self, index):`|Accept an index.|
|8|`self.index = index`|Retain the collaborator.|
|9|`def answer(self, key):`|Receive a question key.|
|10|`return "found: " + self.index.find(key)`|Format the delegated result.|
|11|`bot = Assistant(Index({"loops": "page eight"}))`|Wire both objects together.|
|12|`print(bot.answer("conditions"))`|The index supplies its fallback. The assistant still adds its usual prefix.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `__init__`　Initialize a newly created instance. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `find`　Find a substring's position or return negative one. [↗ 108](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `index`　Locate the first equal item or raise ValueError. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Inject a retriever that returns no hits. Can the assistant report insufficient evidence?

[Workshop](../appendix/studio.md) · 064 Where does the retriever enter?

---

[简体中文](../../book/048%20%E5%AF%B9%E8%B1%A1%E7%BB%84%E5%90%88%E4%B8%8E%E5%A7%94%E6%89%98.md) · [Contents](../SUMMARY.md) · [← 047](047%20One%20call%20different%20objects%20and%20behaviors.md) · [049 →](049%20What%20can%20an%20abstract%20class%20enforce.md)
