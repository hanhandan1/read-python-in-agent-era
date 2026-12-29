pages = {"装饰器": 42}
topic = "推导式"
observations = []
for step in range(2):
    action = "查目录" if not observations else "回答"
    if action == "回答":
        print(observations[-1])
        break
    observations.append(pages.get(topic, "未收录"))
