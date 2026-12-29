raw_tags = [" 资料 ", " ", "示例", "资料"]
tags = []
for raw in raw_tags:
    tag = raw.strip()
    if tag and tag not in tags:
        tags.append(tag)
print(tags)
