from contextlib import contextmanager
@contextmanager
def session():
    print("打开")
    try:
        yield "资料"
    finally:
        print("关闭")
def read():
    with session() as data:
        return data
print(read())
