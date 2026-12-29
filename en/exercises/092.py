vocab = {"Read": 7, "Code": 9, "Re": 2, "ad": 3}
pieces = ["Re", "ad", "Code"]
ids = [vocab[p] for p in pieces]
text = "".join(pieces)
print(text, len(text), len(ids), ids)
