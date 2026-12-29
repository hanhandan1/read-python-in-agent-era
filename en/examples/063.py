def parse_pages(value: object) -> int | None:
    if type(value) is not int:
        return None
    if 1 <= value <= 10:
        return value
    return None
print([parse_pages(x) for x in [True, "3", 3, 11]])
