sentences = ["Use the east entrance", "Open as usual on weekends", "self-service returns", "staff service unavailable"]
width = 2
stride = 1
for start in range(0, len(sentences), stride):
    chunk = sentences[start:start + width]
    print(start, ". ".join(chunk))
    if start + width >= len(sentences):
        break
