def parse_pages(value: object) -> int | None:
    if not isinstance(value, int):
        return None
    if 1 <= value <= 10:
        return value
    return None
print([parse_pages(x) for x in [True, "3", 3, 11]])
