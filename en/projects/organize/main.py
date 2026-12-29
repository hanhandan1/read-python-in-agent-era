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
