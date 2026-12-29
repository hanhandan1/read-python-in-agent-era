text = "   "
limit = 2
if not text.strip():
    reason = "请填写正文"
elif len(text) > limit:
    reason = "请缩短正文"
else:
    reason = "可以提交"
print(reason)
