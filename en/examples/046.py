class Writer:
    def render(self, text):
        return text.strip()
class Tagged(Writer):
    def render(self, text):
        clean = super().render(text)
        return "source=" + clean
print(repr(Tagged().render("  index  ")))
