defaults = {"timeout": 30, "log": {"level": "INFO", "file": "a.log"}}
local = {"timeout": 15, "log": {"level": "DEBUG"}}
cli = {"timeout": 5}
config = defaults | local | cli
print(config["timeout"], config["log"])
