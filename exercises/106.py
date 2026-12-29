sentences = ["入口在东门", "周末正常开放", "可自助还书", "人工服务暂停"]
width = 2
stride = 2
for start in range(0, len(sentences), stride):
    chunk = sentences[start:start + width]
    print(start, "。".join(chunk))
    if start + width >= len(sentences):
        break
