raw = "稍等"
try:
    seconds = int(raw)
except ValueError:
    print("请填写整数秒数")
else:
    print("已读取", seconds)
