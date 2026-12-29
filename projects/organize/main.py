from pathlib import PurePosixPath
sources = ["a/海.txt", "b/海.txt", "c/图.png", "d/无后缀"]
occupied = {"txt/海.txt"}
for source in sources:
    path = PurePosixPath(source)
    group = path.suffix[1:].lower() or "其他"
    target = str(PurePosixPath(group) / path.name)
    if target in occupied:
        print("冲突", source, target)
        continue
    occupied.add(target)
    print("计划", source, target)
