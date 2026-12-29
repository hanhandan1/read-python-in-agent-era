import json
chunks = [b'{"n":', b'1}\n{"n":2}\n']
buf = b""
for piece in chunks:
    buf += piece
    while b"\n" in buf:
        line, _, buf = buf.partition(b"\n")
        print(json.loads(line)["n"])
print(bool(buf))
