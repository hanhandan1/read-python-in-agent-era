event = {"kind": "工具", "name": "检索", "count": 0, "id": 7}
match event:
    case {"kind": "工具", "name": name, "count": n} if n > 0:
        print(name, "命中", n)
    case {"kind": "工具", "count": 0}:
        print("没有命中")
    case _:
        print("需要检查消息")
