def ask(fetch):
    return fetch().strip()
def first():
    return {"text": " A "}["text"]
def second():
    return {"message": {"text": " B "}}["message"]["text"]
print(ask(second))
