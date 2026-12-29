delta = 1
def server(req):
    name = req["params"]["name"]
    text = {"entry": "main.py"}[name]
    block = {"type": "text", "text": text}
    return {"jsonrpc": "2.0", "id": req["id"] + delta, "result": {"content": [block]}}
call = {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "entry", "arguments": {}}}
reply = server(call)
print(reply["result"]["content"][0]["text"] if reply["id"] == call["id"] else "mismatch")
