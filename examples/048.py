class Index:
    def __init__(self, pages):
        self.pages = pages
    def find(self, key):
        return self.pages.get(key, "未收录")
class Assistant:
    def __init__(self, index):
        self.index = index
    def answer(self, key):
        return "查到的记录：" + self.index.find(key)
bot = Assistant(Index({"循环": "第八页"}))
print(bot.answer("循环"))
