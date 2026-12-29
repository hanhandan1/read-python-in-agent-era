import json
params = {"name": "lookup", "arguments": {"page": 15}}
message = {"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": params}
print(json.dumps(message, ensure_ascii=False))
