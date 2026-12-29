def fragments():
    print("open")
    yield "top"
    print("resume")
    yield "bottom"
stream = fragments()
print("ready")
print(list(stream))
