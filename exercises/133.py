import inspect
def show(path, *, line=1):
    return path, line
args = {"lines": 3}
try:
    bound = inspect.signature(show).bind("demo.py", **args)
    bound.apply_defaults()
    print(bound.arguments)
except TypeError:
    print("invalid")
