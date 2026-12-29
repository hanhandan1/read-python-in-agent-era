[简体中文](../../book/049%20%E6%8A%BD%E8%B1%A1%E5%9F%BA%E7%B1%BB%E4%B8%8E%E6%8A%BD%E8%B1%A1%E6%96%B9%E6%B3%95.md) · [Contents](../SUMMARY.md) · [← 048](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [050 →](050%20How%20for%20uses%20iter%20and%20next.md)

Part 7 · How objects share the work · 49 / 158

# 049　What can an abstract class enforce?

Before you start · [046 Finding the next implementation with super()](046%20Finding%20the%20next%20implementation%20with%20super.md) · [047 One call, different objects and behaviors](047%20One%20call%20different%20objects%20and%20behaviors.md)

A registry must distinguish a usable tool from an unfinished subclass. Look for the abstract method name. An abstract base class can declare operations that subclasses must complete. Distinguish the existence of a method from evidence that it implements the desired rule.

## Predict the output

[Source](../examples/049.py) · [Replay guide](../visualizations/README.md)

```python
from abc import ABC, abstractmethod
from inspect import isabstract
class Tool(ABC):
    @abstractmethod
    def run(self):
        raise NotImplementedError
class Search(Tool):
    def run(self):
        return "index checked"
print("missing implementation" if isabstract(Search) else Search().run())
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from abc import ABC, abstractmethod`|Load the abstract class helpers.|
|2|`from inspect import isabstract`|Import a runtime inspection function.|
|3|`class Tool(ABC):`|Declare the tool contract.|
|4|`@abstractmethod`|Mark the next method as required.|
|5|`def run(self):`|Name that method run.|
|6|`raise NotImplementedError`|Fail if this body is reached.|
|7|`class Search(Tool):`|Declare a concrete candidate.|
|8|`def run(self):`|Override the required name.|
|9|`return "index checked"`|Supply a result.|
|10|`print("missing implementation" if isabstract(Search) else Search().run())`|Check abstract status before calling.|

**Output**

```text
index checked
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 4 → 5 → 4 → 5 → 7 → 7 → 8 → 10 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `ABC`　Base class for abstract interfaces. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `abstractmethod`　Require a concrete override before ordinary instantiation. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `isabstract`　Check whether abstract methods remain unresolved. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `raise`　Signal an error or propagate one again. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `NotImplementedError`　Signal that a required operation has no implementation yet. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## Why it works

ABC machinery tracks abstract methods still unresolved. Implementing the name permits construction here but cannot guarantee that the behavior is correct.

## What changes in this version?

Will a method called search satisfy run?　[Exercise](../exercises/049.py)

```python
from abc import ABC, abstractmethod
from inspect import isabstract
class Tool(ABC):
    @abstractmethod
    def run(self):
        raise NotImplementedError
class Search(Tool):
    def search(self):
        return "index checked"
print("missing implementation" if isabstract(Search) else Search().run())
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -8 +8 @@
-    def run(self):
+    def search(self):
```

```text
missing implementation
```

No. The inherited run remains abstract. The conditional reports the missing implementation without constructing Search.

`1 → 2 → 3 → 3 → 4 → 5 → 4 → 5 → 7 → 7 → 8 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`from abc import ABC, abstractmethod`|Load the abstract class helpers.|
|2|`from inspect import isabstract`|Import a runtime inspection function.|
|3|`class Tool(ABC):`|Declare the tool contract.|
|4|`@abstractmethod`|Mark the next method as required.|
|5|`def run(self):`|Name that method run.|
|6|`raise NotImplementedError`|Fail if this body is reached.|
|7|`class Search(Tool):`|Declare a concrete candidate.|
|8|`def search(self):`|No. The inherited run remains abstract. The conditional reports the missing implementation without constructing Search.|
|9|`return "index checked"`|Supply a result.|
|10|`print("missing implementation" if isabstract(Search) else Search().run())`|Check abstract status before calling.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `ABC`　Base class for abstract interfaces. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `abstractmethod`　Require a concrete override before ordinary instantiation. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `isabstract`　Check whether abstract methods remain unresolved. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `raise`　Signal an error or propagate one again. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `NotImplementedError`　Signal that a required operation has no implementation yet. [↗ 049](049%20What%20can%20an%20abstract%20class%20enforce.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Part review

Where should you investigate mixed user histories?

<details><summary>Suggested approach</summary>

Locate list creation. A class attribute may be shared. Initialize separate lists on the instances.

</details>

## Independent review

A differently named method cannot fulfill an abstract name. Instantiation alone still does not test behavior.

[Workshop](../appendix/studio.md) · 065 Which class cannot be instantiated?

---

[简体中文](../../book/049%20%E6%8A%BD%E8%B1%A1%E5%9F%BA%E7%B1%BB%E4%B8%8E%E6%8A%BD%E8%B1%A1%E6%96%B9%E6%B3%95.md) · [Contents](../SUMMARY.md) · [← 048](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [050 →](050%20How%20for%20uses%20iter%20and%20next.md)
