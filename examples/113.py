def main():
    print("进入入口")
    print(render("迭代器"))
def render(topic):
    print("进入服务")
    page = lookup(topic)
    return f"{topic}见第{page}页"
def lookup(topic):
    print("进入目录")
    return {"迭代器": 19}[topic]
main()
