import tomllib
config = '[project.scripts]\nreader = "reader.cli:main"'
table = tomllib.loads(config)
entry = table["project"]["scripts"]["reader"]
module, attr = entry.split(":", 1)
print(module, attr)
