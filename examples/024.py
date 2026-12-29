pages = ["前言", "目录", "正文"]
indices = range(len(pages))
print(list(indices))
for number, title in enumerate(pages, start=1):
    print(number, title)
