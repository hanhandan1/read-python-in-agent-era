raw_tags = [" sources ", " ", "example", "sources"]
tags = []
for raw in raw_tags:
    tag = raw.strip()
    if tag:
        tags.append(tag)
print(tags)
