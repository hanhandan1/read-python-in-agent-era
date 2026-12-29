def make_counter():
    count = 0
    def tick():
        nonlocal count
        count += 1
        return count
    return tick
a = make_counter()
b = a
print(a(), a(), b())
