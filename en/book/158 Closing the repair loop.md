[简体中文](../../book/158%20%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%E4%B8%8E%E4%BF%AE%E5%A4%8D%E9%97%AD%E7%8E%AF.md) · [Contents](../SUMMARY.md) · [← 157](157%20Reviewing%20an%20AI%20generated%20change.md)

Part 25 · From an interface to a tested coding assistant · 158 / 158

# 158　Closing the repair loop

Before you start · [157 Reviewing an AI-generated change](157%20Reviewing%20an%20AI%20generated%20change.md) · [151 Binding approval to a specific edit](151%20Binding%20approval%20to%20a%20specific%20edit.md)

Isolate the upper bound first. Both candidates check only whether a value exceeds the limit. Use 2, 3 and 4 to reject a faulty fix, then check the lower bound and approval in the coding assistant project.

## Predict the output

[Source](../examples/158.py) · [Replay guide](../visualizations/README.md)

```python
cases = [(2, True), (3, True), (4, False)]
options = [lambda n: n <= 4, lambda n: n <= 3]
for index, rule in enumerate(options):
    if all(rule(n) == want for n, want in cases):
        print(index, rule(4))
        break
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`cases = [(2, True), (3, True), (4, False)]`|Freeze tests around the boundary.|
|2|`options = [lambda n: n <= 4, lambda n: n <= 3]`|Both functions check only the upper bound. The first accepts 4 and the second rejects it. Both accept 0.|
|3|`for index, rule in enumerate(options):`|Review in proposal order.|
|4|`if all(rule(n) == want for n, want in cases):`|all compares results with expectations and stops at the first mismatch. Input 4 rules out the first candidate.|
|5|`print(index, rule(4))`|Print the selected index and the result for 4. Indexing starts at zero, so 1 identifies the second candidate.|
|6|`break`|Stop at the first passing proposal.|

**Output**

```text
1 False
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 2 → 4 → 2 → 4 → 2 → 3 → 4 → 4 → 2 → 4 → 2 → 4 → 2 → 4 → 5 → 2 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

## Why it works

Select a candidate only after fixed cases pass. Follow the short circuit in all, then open the project to inspect a source diff, approval and a temporary copy. The first runnable fix may only move the boundary defect.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

[Lab 16 · Verifying a boundary repair](../visualizations/README.md#lab16)

## What changes in this version?

Which faulty patch slips through if the outside case is removed?　[Exercise](../exercises/158.py)

```python
cases = [(2, True), (3, True)]
options = [lambda n: n <= 4, lambda n: n <= 3]
for index, rule in enumerate(options):
    if all(rule(n) == want for n, want in cases):
        print(index, rule(4))
        break
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-cases = [(2, True), (3, True), (4, False)]
+cases = [(2, True), (3, True)]
```

```text
0 True
```

Allowing four passes both remaining checks and ends the search early. The outside counterexample rules it out.

`1 → 2 → 3 → 4 → 4 → 2 → 4 → 2 → 4 → 5 → 2 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`cases = [(2, True), (3, True)]`|Allowing four passes both remaining checks and ends the search early. The outside counterexample rules it out.|
|2|`options = [lambda n: n <= 4, lambda n: n <= 3]`|Both functions check only the upper bound. The first accepts 4 and the second rejects it. Both accept 0.|
|3|`for index, rule in enumerate(options):`|Review in proposal order.|
|4|`if all(rule(n) == want for n, want in cases):`|Only 2 and 3 remain. Both return True for the first candidate, so all succeeds.|
|5|`print(index, rule(4))`|Index 0 selects the first candidate. Only now does rule(4) run. Its True result reveals the missing test.|
|6|`break`|Stop at the first passing proposal.|

- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

</details>

## Part review

How can you check that a fix stayed in scope?

<details><summary>Suggested approach</summary>

Review the diff, protected tests, boundary cases and rollback plan.

</details>

## Independent review

Remove input 4 and explain why the first candidate passes. Now add input 0 with expected False to the original. Neither candidate checks the lower bound. Will anything print? Compare the five cases for 1 <= n <= 3 in the coding assistant.

[Workshop](../appendix/studio.md) · 016 Why test 4 after fixing 3?

---

[简体中文](../../book/158%20%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%E4%B8%8E%E4%BF%AE%E5%A4%8D%E9%97%AD%E7%8E%AF.md) · [Contents](../SUMMARY.md) · [← 157](157%20Reviewing%20an%20AI%20generated%20change.md)
