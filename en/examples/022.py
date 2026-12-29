text = "   "
limit = 2
if not text.strip():
    reason = "Enter some text"
elif len(text) > limit:
    reason = "Shorten the text"
else:
    reason = "ready to submit"
print(reason)
