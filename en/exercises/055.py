from contextlib import contextmanager
@contextmanager
def session():
    print("open")
    try:
        yield "sources"
    finally:
        print("close")
def read():
    with session() as data:
        print(data)
print(read())
