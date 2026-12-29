grant = ("edit", "demo.py", 3, "P1")
revision = 4
left = 1
for attempt in range(2):
    allowed = left > 0 and grant == ("edit", "demo.py", revision, "P1")
    if allowed:
        left -= 1
    print(attempt, allowed, left)
