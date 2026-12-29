event = {"kind": "tool", "name": "retrieve", "count": 2, "id": 7}
match event:
    case {"kind": "tool", "name": name, "count": n} if n > 0:
        print(name, "hits", n)
    case {"kind": "tool", "count": 0}:
        print("no hits")
    case _:
        print("check message")
