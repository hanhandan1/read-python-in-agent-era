class Task:
    def __init__(self, title):
        self.title = title
a = Task("海")
b = a
a.title = "山"
print(a.title, b.title)
