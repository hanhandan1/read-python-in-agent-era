def find_title(titles, target):
    for index, title in enumerate(titles):
        if title == target:
            return index
titles = ["home", "details", "home"]
result = find_title(titles, "appendix")
print(result, bool(result), result is not None)
