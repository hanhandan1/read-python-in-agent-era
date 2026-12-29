def main():
    print("enter main")
    print(render("iterator"))
def render(topic):
    print("enter service")
    page = lookup(topic)
    return f"{topic} on page {page}"
def lookup(topic):
    print("enter index")
    return {"iterator": 19}[topic]
main()
