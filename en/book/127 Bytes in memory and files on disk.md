[简体中文](../../book/127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · [Contents](../SUMMARY.md) · [← 126](126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md) · [128 →](128%20Linux%20paths%20and%20working%20directories.md)

Part 19 · Running scripts on a system · 127 / 158

# 127　Bytes in memory and files on disk

> Follow data from storage into memory and across a process boundary.

```mermaid
flowchart LR
    N0["Bytes"] --> N1["Paths"] --> N2["Processes"] --> N3["CLI"]
```

Before you start · [072 Where does the next read() begin?](072%20Where%20does%20the%20next%20read%20begin.md) · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md)

Where did the code come from? Storage holds the file, the operating system reads it, the interpreter decodes bytes in memory and the CPU executes instructions. Start with the in-memory step.

## Predict the output

[Source](../examples/127.py) · [Replay guide](../visualizations/README.md)

```python
raw = "AπB".encode("utf-8")
piece = raw[:4]
text = piece.decode("utf-8")
print(len(piece), text, len(text))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "AπB".encode("utf-8")`|Encode three characters as four bytes.|
|2|`piece = raw[:4]`|Slice from the start in bytes.|
|3|`text = piece.decode("utf-8")`|Decode with the same codec.|
|4|`print(len(piece), text, len(text))`|Compare transfer size with character count.|

**Output**

```text
4 AπB 3
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `bytes`　An immutable byte sequence. Indexing yields an integer from 0 to 255. Slicing yields bytes. [↗ 127](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `decode`　Interpret bytes as text with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

A byte contains eight bits. A real file also has a path and permissions. Here bytes represents an already loaded fragment. Follow bytes.decode to the UTF-8 decoder. Treating character positions as byte offsets can split a character and cause UnicodeDecodeError.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Will B survive if we keep only three bytes?　[Exercise](../exercises/127.py)

```python
raw = "AπB".encode("utf-8")
piece = raw[:3]
text = piece.decode("utf-8")
print(len(piece), text, len(text))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-piece = raw[:4]
+piece = raw[:3]
```

```text
3 Aπ 2
```

A occupies one byte and pi occupies two. The first three bytes form two whole characters and leave B out.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "AπB".encode("utf-8")`|Encode three characters as four bytes.|
|2|`piece = raw[:3]`|A occupies one byte and pi occupies two. The first three bytes form two whole characters and leave B out.|
|3|`text = piece.decode("utf-8")`|Decode with the same codec.|
|4|`print(len(piece), text, len(text))`|Compare transfer size with character count.|

- `bytes`　An immutable byte sequence. Indexing yields an integer from 0 to 255. Slicing yields bytes. [↗ 127](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `decode`　Interpret bytes as text with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

After truncation, distinguish a missing final character from an incomplete byte sequence.

[Workshop](../appendix/studio.md) · 058 Where are the bytes read from?

---

[简体中文](../../book/127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · [Contents](../SUMMARY.md) · [← 126](126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md) · [128 →](128%20Linux%20paths%20and%20working%20directories.md)
