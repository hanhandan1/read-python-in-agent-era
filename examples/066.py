def main():
    print("执行任务")
def load(module_name):
    print("准备", module_name)
    if module_name == "__main__":
        main()
load("book.worker")
load("__main__")
