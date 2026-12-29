from functools import wraps
def traced(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("calling", fn.__name__)
        return fn(*args, **kwargs)
    return wrapper
@traced
def search(term):
    return term.upper()
print(search(term="ai"))
