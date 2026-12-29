defaults = {"timeout": 30, "log": {"level": "INFO", "file": "a.log"}}
local = {"timeout": 15, "log": {"level": "DEBUG"}}
cli = {"timeout": 5}
config = defaults | cli | local
print(config["timeout"], config["log"])
