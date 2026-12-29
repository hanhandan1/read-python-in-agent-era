pages = {"decorators": 42}
topic = "comprehensions"
observations = []
for step in range(2):
    action = "TOC" if not observations else "answer"
    if action == "answer":
        print(observations[-1])
        break
    observations.append(pages.get(topic, "unlisted"))
