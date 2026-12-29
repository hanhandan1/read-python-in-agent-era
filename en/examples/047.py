class Compact:
    def render(self, row):
        return row["title"]
class Detailed:
    def render(self, row):
        return f"{row['title']} p.{row['page']}"
def report(renderer, row):
    return renderer.render(row)
print(report(Detailed(), {"title": "preface", "page": 2}))
