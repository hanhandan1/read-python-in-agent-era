def ask(send, question):
    packet = {"query": question, "limit": 40}
    reply = send(packet)
    return reply["text"].strip()
def fake_send(packet):
    answers = {"哪一页": " 第九页 ", "谁写的": " 编辑组 "}
    return {"text": answers.get(packet["query"], "没有记录")}
print(ask(fake_send, "哪一页"))
