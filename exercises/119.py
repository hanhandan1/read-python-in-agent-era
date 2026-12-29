approved = {("生成预览", "稿件甲")}
proposal = ("生成预览", "稿件甲")
effects = []
if proposal in approved:
    effects.append(proposal)
else:
    print("需要重新确认")
print("已执行", effects)
