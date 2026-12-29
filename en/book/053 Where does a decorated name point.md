[简体中文](../../book/053%20%E8%A3%85%E9%A5%B0%E5%99%A8%E4%B8%8E%E5%87%BD%E6%95%B0%E5%8C%85%E8%A3%85.md) · [Contents](../SUMMARY.md) · [← 052](052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md) · [054 →](054%20How%20a%20decorator%20with%20arguments%20is%20built.md)

Part 8 · Iteration, wrappers and resources · 53 / 158

# 053　Where does a decorated name point?

Before you start · [034 How a closure remembers the last call](034%20How%20a%20closure%20remembers%20the%20last%20call.md) · [039 Reading * and ** in tool calls](039%20Reading%20and%20in%20tool%20calls.md)

A decorator adds a log without editing the search body. Trace the function name after decoration. A decorator receives a callable and returns the object to bind to the original name. The wrapper runs at call time and may do work on either side of the original function.

## Predict the output

[Source](../examples/053.py) · [Replay guide](../visualizations/README.md)

```python
from functools import wraps
def traced(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("calling", fn.__name__)
        return fn(*args, **kwargs)
    return wrapper
@traced
def search(term):
    return term.upper()
print(search(term="ai"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from functools import wraps`|Import the metadata helper.|
|2|`def traced(fn):`|Receive the original function.|
|3|`@wraps(fn)`|Copy metadata onto the wrapper.|
|4|`def wrapper(*args, **kwargs):`|Accept arbitrary arguments.|
|5|`print("calling", fn.__name__)`|Log the original name.|
|6|`return fn(*args, **kwargs)`|Forward arguments and return its result.|
|7|`return wrapper`|Give back the wrapper.|
|8|`@traced`|Apply the decorator.|
|9|`def search(term):`|Define the underlying search.|
|10|`return term.upper()`|Uppercase its argument.|
|11|`print(search(term="ai"))`|Enter through the decorated name.|

**Output**

```text
calling search
AI
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 8 → 9 → 8 → 3 → 4 → 3 → 4 → 7 → 9 → 11 → 5 → 6 → 10`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `wraps`　Preserve metadata on a wrapper. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `**`　Raise to a power or unpack keyword arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `upper`　Return uppercase text. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

## Why it works

Decoration replaces search with the wrapper returned by traced. wraps preserves metadata. Forward both arguments and the return value to preserve the calling contract.

## What changes in this version?

What if the wrapper forgets return?　[Exercise](../exercises/053.py)

```python
from functools import wraps
def traced(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("calling", fn.__name__)
        fn(*args, **kwargs)
    return wrapper
@traced
def search(term):
    return term.upper()
print(search(term="ai"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-        return fn(*args, **kwargs)
+        fn(*args, **kwargs)
```

```text
calling search
None
```

The search still runs and the log appears, but the wrapper falls through and returns None.

`1 → 2 → 8 → 9 → 8 → 3 → 4 → 3 → 4 → 7 → 9 → 11 → 5 → 6 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`from functools import wraps`|Import the metadata helper.|
|2|`def traced(fn):`|Receive the original function.|
|3|`@wraps(fn)`|Copy metadata onto the wrapper.|
|4|`def wrapper(*args, **kwargs):`|Accept arbitrary arguments.|
|5|`print("calling", fn.__name__)`|Log the original name.|
|6|`fn(*args, **kwargs)`|The search still runs and the log appears, but the wrapper falls through and returns None.|
|7|`return wrapper`|Give back the wrapper.|
|8|`@traced`|Apply the decorator.|
|9|`def search(term):`|Define the underlying search.|
|10|`return term.upper()`|Uppercase its argument.|
|11|`print(search(term="ai"))`|Enter through the decorated name.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `wraps`　Preserve metadata on a wrapper. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `**`　Raise to a power or unpack keyword arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `upper`　Return uppercase text. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

</details>

## Independent review

Logging can succeed with a missing wrapper return. Assert what the caller receives.

[Workshop](../appendix/studio.md) · 006 Who receives the decorated call?

---

[简体中文](../../book/053%20%E8%A3%85%E9%A5%B0%E5%99%A8%E4%B8%8E%E5%87%BD%E6%95%B0%E5%8C%85%E8%A3%85.md) · [Contents](../SUMMARY.md) · [← 052](052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md) · [054 →](054%20How%20a%20decorator%20with%20arguments%20is%20built.md)
