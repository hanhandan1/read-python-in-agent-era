def preview(text, /, width=4, *, suffix="…"):
    if len(text) <= width:
        return text
    return text[:width] + suffix
print(preview("Manual", width=6, suffix="~"))
print(preview("Manual", 2))
