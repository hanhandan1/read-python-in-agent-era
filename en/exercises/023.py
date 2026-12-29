raw_tags = [" sources ", " ", "example", "sources"]
tags = []
for raw in raw_tags:
    tag = raw.strip()
    if tag and tag not in tags:
        tags.append(tag)
print(tags)
