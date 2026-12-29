def remember(text, history=[]):
    history.append(text)
    return history
first = remember("question A")
second = remember("question B", history=[])
print(first, second, first is second)
