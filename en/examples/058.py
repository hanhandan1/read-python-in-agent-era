def wait_seconds(value: int | None = None) -> int:
    if value is None:
        return 30
    return value
print(wait_seconds(), wait_seconds(0), wait_seconds(5))
