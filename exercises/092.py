vocab = {"读懂": 7, "代码": 9, "读": 2, "懂": 3}
pieces = ["读", "懂", "代码"]
ids = [vocab[p] for p in pieces]
text = "".join(pieces)
print(text, len(text), len(ids), ids)
