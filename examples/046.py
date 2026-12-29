class Writer:
    def render(self, text):
        return text.strip()
class Tagged(Writer):
    def render(self, text):
        clean = super().render(text)
        return "来源=" + clean
print(repr(Tagged().render("  索引  ")))
