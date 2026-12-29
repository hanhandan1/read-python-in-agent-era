def describe(tool, *args, **kwargs):
    print(tool, args)
    print(kwargs, kwargs.get("limit", 5))
terms = ["function", "argument"]
options = {"limit": 2}
describe("find", *terms, **options)
