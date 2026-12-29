class Task:
    def __init__(self, title):
        self.title = title
a = Task("Sea")
b = a
a.title = "Hill"
print(a.title, b.title)
