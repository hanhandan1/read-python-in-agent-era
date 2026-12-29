catalog = {"R1": "周末可自助还书", "R4": "周末暂停借书"}
terms = ("周末", "还书")
hits = [key for key, text in catalog.items() if all(t in text for t in terms)]
if not hits:
    print("暂无资料")
elif len(hits) == 1:
    print("可引用", hits[0])
else:
    print("请核对版本", hits)
