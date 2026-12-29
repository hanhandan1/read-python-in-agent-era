[简体中文](../../book/066%20%E6%A8%A1%E5%9D%97%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%85%A5%E5%8F%A3%E4%BF%9D%E6%8A%A4.md) · [Contents](../SUMMARY.md) · [← 065](065%20Following%20a%20package%20path%20to%20a%20submodule.md) · [067 →](067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md)

Part 10 · Modules, entry points and configuration · 66 / 158

# 066　What does the main guard prevent?

Before you start · [006 Where does a script start?](006%20Where%20does%20a%20script%20start.md) · [065 Following a package path to a submodule](065%20Following%20a%20package%20path%20to%20a%20submodule.md)

A worker prepares on import but should run its task only as an entry point. This example simulates the names. An entry guard is especially useful when tests import a program. Import-time configuration may still happen even if the task itself waits for direct execution.

## Predict the output

[Source](../examples/066.py) · [Replay guide](../visualizations/README.md)

```python
def main():
    print("run task")
def load(module_name):
    print("prepare", module_name)
    if module_name == "__main__":
        main()
load("book.worker")
load("__main__")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def main():`|Define the business operation.|
|2|`print("run task")`|Log its execution.|
|3|`def load(module_name):`|Simulate module setup.|
|4|`print("prepare", module_name)`|Report every load.|
|5|`if module_name == "__main__":`|Recognize direct execution.|
|6|`main()`|Call the operation conditionally.|
|7|`load("book.worker")`|Simulate an import.|
|8|`load("__main__")`|Simulate an entry point.|

**Output**

```text
prepare book.worker
prepare __main__
run task
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 7 → 4 → 5 → 8 → 4 → 5 → 6 → 2`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

The preparation message lies outside the condition. The task call lies inside. Real imports also use a module cache, which this simulation omits.

## What changes in this version?

Why does the task run twice now?　[Exercise](../exercises/066.py)

```python
def main():
    print("run task")
def load(module_name):
    print("prepare", module_name)
    if module_name == "__main__":
        main()
load("__main__")
load("__main__")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -7 +6,0 @@
-load("book.worker")
@@ -8,0 +8 @@
+load("__main__")
```

```text
prepare __main__
run task
prepare __main__
run task
```

Both simulated loads supply the entry marker, so each enters the branch.

`1 → 3 → 7 → 4 → 5 → 6 → 2 → 8 → 4 → 5 → 6 → 2`

|Line|Source|What happens|
|---:|---|---|
|1|`def main():`|Define the business operation.|
|2|`print("run task")`|Log its execution.|
|3|`def load(module_name):`|Simulate module setup.|
|4|`print("prepare", module_name)`|Report every load.|
|5|`if module_name == "__main__":`|Recognize direct execution.|
|6|`main()`|Call the operation conditionally.|
|7|`load("__main__")`|Both simulated loads supply the entry marker, so each enters the branch.|
|8|`load("__main__")`|Simulate an entry point.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Simulate an imported worker. Separate initialization from running its main job.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/066%20%E6%A8%A1%E5%9D%97%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%85%A5%E5%8F%A3%E4%BF%9D%E6%8A%A4.md) · [Contents](../SUMMARY.md) · [← 065](065%20Following%20a%20package%20path%20to%20a%20submodule.md) · [067 →](067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md)
