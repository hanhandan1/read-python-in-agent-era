import posixpath
cwd = "/repo/tests"
name = "./notes/index.txt"
path = posixpath.join(cwd, name)
print(posixpath.normpath(path))
