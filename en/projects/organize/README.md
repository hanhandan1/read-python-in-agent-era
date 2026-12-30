[简体中文](../../../projects/organize/README.md) · [Contents](../../SUMMARY.md)

# Planning a file move

Inspect occupied before the loop. Both text files collide. If the set started empty, could the second file still be scheduled after the first target was added?

Plan targets in memory before touching a filesystem. Two inputs already collide with an occupied name.

[Program](main.py)

```powershell
python en/projects/organize/main.py
```

```python
from pathlib import PurePosixPath
sources = ["a/Sea.txt", "b/Sea.txt", "c/image.png", "d/untitled"]
occupied = {"txt/Sea.txt"}
for source in sources:
    path = PurePosixPath(source)
    group = path.suffix[1:].lower() or "other"
    target = str(PurePosixPath(group) / path.name)
    if target in occupied:
        print("collision", source, target)
        continue
    occupied.add(target)
    print("plan", source, target)
```

## Line by line

|Line|Code|Reason|
|---:|---|---|
|1|`from pathlib import PurePosixPath`|Use pure paths for a simulation.|
|2|`sources = ["a/Sea.txt", "b/Sea.txt", "c/image.png", "d/untitled"]`|Prepare four fictional files.|
|3|`occupied = {"txt/Sea.txt"}`|Reserve an existing target.|
|4|`for source in sources:`|Visit each source.|
|5|`path = PurePosixPath(source)`|Parse its components.|
|6|`group = path.suffix[1:].lower() or "other"`|Normalize the extension or use a fallback.|
|7|`target = str(PurePosixPath(group) / path.name)`|Build a destination without writing.|
|8|`if target in occupied:`|Look for collisions.|
|9|`print("collision", source, target)`|Show both paths.|
|10|`continue`|Skip the unsafe target.|
|11|`occupied.add(target)`|Reserve the proposed path immediately.|
|12|`print("plan", source, target)`|Display the plan.|

## Output

```text
collision a/Sea.txt txt/Sea.txt
collision b/Sea.txt txt/Sea.txt
plan c/image.png png/image.png
plan d/untitled other/untitled
```

## Review

[016 Splitting and rejoining a configuration line](../../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · strip removes surrounding whitespace. An explicit separator in split preserves empty fields. Validate those fields before using them as tool names.

[020 Finding duplicates and gaps with sets](../../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · Sets model membership. Difference is directional, intersection is symmetric. Sorting stabilizes the display without changing either set.

[026 Skip one item or stop the search?](../../book/026%20Skip%20one%20item%20or%20stop%20the%20search.md) · continue skips the rest of this iteration. break leaves the innermost loop. Put a valid title after a blank to expose the difference.

[071 Reading path components with pathlib](../../book/071%20Reading%20path%20components%20with%20pathlib.md) · PurePosixPath manipulates path components without accessing files. The stem drops only the final suffix. Each with_suffix returns a new path.

## Why reserve a path before a real move?

<details><summary>Check the reasoning</summary>

Two later proposals could otherwise choose the same empty destination. This simulation neither reads nor modifies real files.

</details>
