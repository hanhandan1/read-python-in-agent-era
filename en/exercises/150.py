import ast
source = "def run():\n    def check(): pass\n    return check()"
tree = ast.parse(source)
nodes = ast.walk(tree)
print([(n.name, n.lineno) for n in nodes if isinstance(n, ast.FunctionDef)])
