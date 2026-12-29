def clean_title(text):
    print("cleaning")
    return text.strip()
print("start")
title = clean_title(clean_title("  Q&A guide  "))
print(title)
