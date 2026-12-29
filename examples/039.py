def describe(tool, *args, **kwargs):
    print(tool, args)
    print(kwargs, kwargs.get("limit", 5))
terms = ["函数", "参数"]
options = {"limit": 2}
describe("查找", *terms, **options)
