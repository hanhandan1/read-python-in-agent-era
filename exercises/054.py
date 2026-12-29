registry = {}
def tool(name):
    def register(fn):
        registry[name] = fn
        return fn
    return register
@tool("数长度")
def size(text):
    return len(text.encode("utf-8"))
print(registry["数长度"]("云端"))
