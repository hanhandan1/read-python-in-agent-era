from io import BytesIO, TextIOWrapper
raw = "π€AI".encode("utf-8")
print(len(raw))
with TextIOWrapper(BytesIO(raw), encoding="utf-8") as file:
    print(file.read(2))
    print(file.read())
