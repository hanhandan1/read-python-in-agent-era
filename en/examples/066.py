def main():
    print("run task")
def load(module_name):
    print("prepare", module_name)
    if module_name == "__main__":
        main()
load("book.worker")
load("__main__")
