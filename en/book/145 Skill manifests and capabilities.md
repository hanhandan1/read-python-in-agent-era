[简体中文](../../book/145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md) · [Contents](../SUMMARY.md) · [← 144](144%20MCP%20client%20and%20server%20roles.md) · [146 →](146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)

Part 23 · Connecting memory and collaborators · 145 / 158

# 145　Skill manifests and capabilities

Before you start · [133 Binding tool arguments with inspect](133%20Binding%20tool%20arguments%20with%20inspect.md) · [144 MCP client and server roles](144%20MCP%20client%20and%20server%20roles.md)

A review skill declares read and write requirements. Who can grant write access?

## Predict the output

[Source](../examples/145.py) · [Replay guide](../visualizations/README.md)

```python
manifest = {"name": "review", "needs": {"read", "write"}}
granted = {"read"}
missing = manifest["needs"] - granted
print(sorted(missing) if missing else "ready")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`manifest = {"name": "review", "needs": {"read", "write"}}`|Declare required capabilities.|
|2|`granted = {"read"}`|Read grants from host policy.|
|3|`missing = manifest["needs"] - granted`|Find ungranted requirements.|
|4|`print(sorted(missing) if missing else "ready")`|Explain what blocks startup.|

**Output**

```text
['write']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Set difference`　Remove granted rights from requirements to reveal missing permissions. [↗ 145](145%20Skill%20manifests%20and%20capabilities.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

A skill describes steps, a plugin implements tools and the host decides what may run. Trace set difference to find missing grants. Unioning requested rights into policy would let a document authorize itself.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Can a read-only version start?　[Exercise](../exercises/145.py)

```python
manifest = {"name": "review", "needs": {"read"}}
granted = {"read"}
missing = manifest["needs"] - granted
print(sorted(missing) if missing else "ready")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-manifest = {"name": "review", "needs": {"read", "write"}}
+manifest = {"name": "review", "needs": {"read"}}
```

```text
ready
```

All requirements are covered. The empty difference permits startup. Each call still needs argument and path checks.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`manifest = {"name": "review", "needs": {"read"}}`|All requirements are covered. The empty difference permits startup. Each call still needs argument and path checks.|
|2|`granted = {"read"}`|Read grants from host policy.|
|3|`missing = manifest["needs"] - granted`|Find ungranted requirements.|
|4|`print(sorted(missing) if missing else "ready")`|Explain what blocks startup.|

- `Set difference`　Remove granted rights from requirements to reveal missing permissions. [↗ 145](145%20Skill%20manifests%20and%20capabilities.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

Deny startup when required grants are absent. Remove unnecessary requests and retest.

[Workshop](../appendix/studio.md) · 108 Which tools were granted?

---

[简体中文](../../book/145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md) · [Contents](../SUMMARY.md) · [← 144](144%20MCP%20client%20and%20server%20roles.md) · [146 →](146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)
