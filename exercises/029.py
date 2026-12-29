def clean_title(text):
    print("正在整理")
    return text.strip()
print("开始")
title = clean_title(clean_title("  问答手册  "))
print(title)
