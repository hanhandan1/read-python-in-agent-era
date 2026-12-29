raw = "AπB".encode("utf-8")
piece = raw[:4]
text = piece.decode("utf-8")
print(len(piece), text, len(text))
