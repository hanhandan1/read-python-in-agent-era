[简体中文](../../book/078%20URL%20%E6%9F%A5%E8%AF%A2%E5%8F%82%E6%95%B0%E7%BC%96%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 077](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md) · [079 →](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

Part 12 · Network requests and databases · 78 / 158

# 078　What happens to & in a search query?

Before you start · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [073 What do the quotes in JSON contain?](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

> At each boundary, check both the format and the meaning of the data.

```mermaid
flowchart LR
    N0["Request"] --> N1["Route"] --> N2["Check parameters"] --> N3["Query"] --> N4["Respond"]
```

A reader searches for A&B. The same ampersand also separates query parameters. A URL separates the path from the query with a question mark. Within the query, reserved characters need encoding when they belong to the data.

## Predict the output

[Source](../examples/078.py) · [Replay guide](../visualizations/README.md)

```python
from urllib.parse import urlencode, urlsplit, parse_qs
params = {"q": "A&B", "page": 2}
query = urlencode(params)
url = "https://example.invalid/books?" + query
print(url)
print(parse_qs(urlsplit(url).query))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from urllib.parse import urlencode, urlsplit, parse_qs`|Load URL helpers.|
|2|`params = {"q": "A&B", "page": 2}`|Keep values separate.|
|3|`query = urlencode(params)`|Encode the fields.|
|4|`url = "https://example.invalid/books?" + query`|Attach the query to an inert address.|
|5|`print(url)`|Inspect the escaped form.|
|6|`print(parse_qs(urlsplit(url).query))`|Extract and parse the query.|

**Output**

```text
https://example.invalid/books?q=A%26B&page=2
{'q': ['A&B'], 'page': ['2']}
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `urlencode`　Encode query fields into a URL-safe string. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `urlsplit`　Separate a URL into components. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `parse_qs`　Parse query parameters into lists of values. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Encode fields before assembling the URL. Percent encoding protects the literal ampersand. Parsing returns lists because fields can repeat.

## What changes in this version?

What is lost in the hand-built query?　[Exercise](../exercises/078.py)

```python
from urllib.parse import urlencode, urlsplit, parse_qs
params = {"q": "A&B", "page": 2}
query = "q=A&B&page=2"
url = "https://example.invalid/books?" + query
print(url)
print(parse_qs(urlsplit(url).query))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-query = urlencode(params)
+query = "q=A&B&page=2"
```

```text
https://example.invalid/books?q=A&B&page=2
{'q': ['A'], 'page': ['2']}
```

The raw ampersand starts another field. The parsed search term becomes A and the bare B is ignored here.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from urllib.parse import urlencode, urlsplit, parse_qs`|Load URL helpers.|
|2|`params = {"q": "A&B", "page": 2}`|Keep values separate.|
|3|`query = "q=A&B&page=2"`|The raw ampersand starts another field. The parsed search term becomes A and the bare B is ignored here.|
|4|`url = "https://example.invalid/books?" + query`|Attach the query to an inert address.|
|5|`print(url)`|Inspect the escaped form.|
|6|`print(parse_qs(urlsplit(url).query))`|Extract and parse the query.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `urlencode`　Encode query fields into a URL-safe string. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `urlsplit`　Separate a URL into components. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `parse_qs`　Parse query parameters into lists of values. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Include & and = in a query. Round-trip it and verify every parameter.

[Workshop](../appendix/studio.md) · 076 How are reserved characters encoded?

---

[简体中文](../../book/078%20URL%20%E6%9F%A5%E8%AF%A2%E5%8F%82%E6%95%B0%E7%BC%96%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 077](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md) · [079 →](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
