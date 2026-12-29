def remember(text, history=[]):
    history.append(text)
    return history
first = remember("甲的问题")
second = remember("乙的问题", history=[])
print(first, second, first is second)
