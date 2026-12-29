from types import SimpleNamespace
tool = SimpleNamespace(type="tool_use")
text = SimpleNamespace(type="text", text="ready")
reply = SimpleNamespace(content=[tool, text])
parts = [b.text for b in reply.content if b.type == "text"]
print("".join(parts) or "needs_action")
