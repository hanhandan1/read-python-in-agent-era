import dis
def build(limit):
    return lambda: 4
read = build(4)
ops = [i.opname for i in dis.get_instructions(read)]
print(read(), read.__code__.co_freevars, "LOAD_DEREF" in ops)
