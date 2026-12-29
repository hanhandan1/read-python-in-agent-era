import re
line = "id=007 id=x id=42b id=8"
pattern = r"\bid=([0-9]+)\b"
ids = re.findall(pattern, line)
print(ids)
