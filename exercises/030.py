def preview(text, /, width=4, *, suffix="…"):
    if len(text) <= width:
        return text
    return text[:width] + suffix
print(preview("工具调用说明", width=6, suffix="~"))
print(preview("工具调用说明", 2))
