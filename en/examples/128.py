import posixpath
cwd = "/repo"
name = "./notes/index.txt"
path = posixpath.join(cwd, name)
print(posixpath.normpath(path))
