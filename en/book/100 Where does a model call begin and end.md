[简体中文](../../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · [Contents](../SUMMARY.md) · [← 099](099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · [101 →](101%20Required%20fields%20in%20a%20tool%20description.md)

Part 15 · Tool calls and the agent loop · 100 / 158

# 100　Where does a model call begin and end?

Before you start · [048 Composition with a retriever and an assistant](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [099 Who chooses the agent’s next step?](099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

Trace a question to a transport and back. Can you test the client without contacting a provider? A model client is easier to test when the caller can supply the transport. Inspect exactly what leaves the application and which fields are trusted on the way back.

## Predict the output

[Source](../examples/100.py) · [Replay guide](../visualizations/README.md)

```python
def ask(send, question):
    packet = {"query": question, "limit": 40}
    reply = send(packet)
    return reply["text"].strip()
def fake_send(packet):
    answers = {"which page": " page nine ", "who wrote it": " editors "}
    return {"text": answers.get(packet["query"], "no record")}
print(ask(fake_send, "which page"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def ask(send, question):`|Accept a sender and question.|
|2|`packet = {"query": question, "limit": 40}`|Build the request.|
|3|`reply = send(packet)`|Cross the transport boundary.|
|4|`return reply["text"].strip()`|Extract and trim the text.|
|5|`def fake_send(packet):`|Define a local substitute.|
|6|`answers = {"which page": " page nine ", "who wrote it": " editors "}`|Prepare padded replies.|
|7|`return {"text": answers.get(packet["query"], "no record")}`|Select by query and wrap the response.|
|8|`print(ask(fake_send, "which page"))`|Run the client with the substitute.|

**Output**

```text
page nine
```

<details><summary>Main-thread line events</summary>

`1 → 5 → 8 → 2 → 3 → 6 → 7 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Passing send as a function separates packet construction from transport. A fake exercises the same response handling but says nothing about real latency or model accuracy.

## What changes in this version?

Why does the answer change without editing ask?　[Exercise](../exercises/100.py)

```python
def ask(send, question):
    packet = {"query": question, "limit": 40}
    reply = send(packet)
    return reply["text"].strip()
def fake_send(packet):
    answers = {"which page": " page nine ", "who wrote it": " editors "}
    return {"text": answers.get(packet["query"], "no record")}
print(ask(fake_send, "who wrote it"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -8 +8 @@
-print(ask(fake_send, "which page"))
+print(ask(fake_send, "who wrote it"))
```

```text
editors
```

The new query selects the editors entry. The same cleanup removes its padding.

`1 → 5 → 8 → 2 → 3 → 6 → 7 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`def ask(send, question):`|Accept a sender and question.|
|2|`packet = {"query": question, "limit": 40}`|Build the request.|
|3|`reply = send(packet)`|Cross the transport boundary.|
|4|`return reply["text"].strip()`|Extract and trim the text.|
|5|`def fake_send(packet):`|Define a local substitute.|
|6|`answers = {"which page": " page nine ", "who wrote it": " editors "}`|Prepare padded replies.|
|7|`return {"text": answers.get(packet["query"], "no record")}`|Select by query and wrap the response.|
|8|`print(ask(fake_send, "who wrote it"))`|The new query selects the editors entry. The same cleanup removes its padding.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Replace the fixture sender. Only the boundary adapter should know the wire format.

[Workshop](../appendix/studio.md) · 080 Where is the model boundary?

---

[简体中文](../../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · [Contents](../SUMMARY.md) · [← 099](099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · [101 →](101%20Required%20fields%20in%20a%20tool%20description.md)
