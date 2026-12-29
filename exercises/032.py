def find_title(titles, target):
    for index, title in enumerate(titles):
        if title == target:
            return index
titles = ["首页", "详情", "首页"]
result = find_title(titles, "附录")
print(result, bool(result), result is not None)
