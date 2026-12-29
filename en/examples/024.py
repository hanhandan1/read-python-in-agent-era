pages = ["preface", "contents", "body"]
indices = range(len(pages))
print(list(indices))
for number, title in enumerate(pages, start=1):
    print(number, title)
