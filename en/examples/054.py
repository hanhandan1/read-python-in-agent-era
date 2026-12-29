registry = {}
def tool(name):
    def register(fn):
        registry[name] = fn
        return fn
    return register
@tool("length")
def size(text):
    return len(text)
print(registry["length"]("π€"))
