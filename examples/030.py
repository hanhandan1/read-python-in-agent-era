def preview(text, /, width=4, *, suffix="…"):
    if len(text) <= width:
        return text
    return text[:width] + suffix
print(preview("工具调用说明", suffix="~"))
print(preview("工具调用说明", 2))
