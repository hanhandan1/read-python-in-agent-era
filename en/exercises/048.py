class Index:
    def __init__(self, pages):
        self.pages = pages
    def find(self, key):
        return self.pages.get(key, "unlisted")
class Assistant:
    def __init__(self, index):
        self.index = index
    def answer(self, key):
        return "found: " + self.index.find(key)
bot = Assistant(Index({"loops": "page eight"}))
print(bot.answer("conditions"))
