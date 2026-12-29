def fragments():
    print("打开")
    yield "上"
    print("继续")
    yield "下"
stream = fragments()
print("就绪")
print(next(stream))
print(next(stream))
